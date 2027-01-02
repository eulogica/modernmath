"""Local-only installation of generated vaults. Never traverse a reader's private notes."""
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import tempfile


MANIFEST = ".modernmath-statements.json"
LOCK = ".modernmath-writing"
OWNED = re.compile(r"(?:Generated/MM-[A-Z0-9]{4}\.md|Maps/MM-[A-Z0-9]{4}\.canvas"
                   r"|Start here\.md|Statements\.base)")


def refuse_link(path):
    """Also reject broken links and Windows junctions."""
    try:
        mode = path.lstat()
    except FileNotFoundError:
        return
    if stat.S_ISLNK(mode.st_mode) or (getattr(mode, "st_file_attributes", 0)
                                      & stat.FILE_ATTRIBUTE_REPARSE_POINT):
        raise ValueError(f"Refusing link or reparse point at {path}")


def check_root(path):
    for part in [*reversed(path.absolute().parents), path.absolute()]:
        refuse_link(part)
        if part.exists() and not part.is_dir():
            raise ValueError(f"Expected a directory at {part}")


def current(path):
    """Return a digest, or None for a missing file. Never follow links."""
    refuse_link(path)
    if not path.exists():
        return None
    if not path.is_file() or path.stat().st_nlink != 1:
        raise ValueError(f"Refusing non-regular or shared file at {path}")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def refresh(root, output, revision, dry_run=False):
    """Incremental statement vault. Refuse conflicts before writing, install manifest last."""
    root = Path(root)
    check_root(root)
    for folder in ("Generated", "Maps"):
        check_root(root / folder)
    lock = root / LOCK
    refuse_link(lock)
    if lock.exists():
        raise ValueError(f"Another or interrupted refresh. Inspect {lock} before retrying.")
    index = root / MANIFEST
    previous = current(index)
    owned = {}
    if previous is not None:
        record = json.loads(index.read_bytes(), object_pairs_hook=unique)
        if record["format"] != "ModernMath statements 1" or not isinstance(record["files"], dict):
            raise ValueError("Unrecognised statement vault manifest")
        owned = record["files"]
        if not all(isinstance(x, str) and re.fullmatch("[0-9a-f]{64}", x) for x in owned.values()):
            raise ValueError("Invalid digest in statement vault manifest")
    elif root.exists() and any(root.iterdir()):
        raise ValueError(f"Unmanaged vault at {root}. Use a new or empty directory.")
    desired = {name: hashlib.sha256(data).hexdigest() for name, data in output.items()}
    actions, conflicts = [], []
    for name in sorted(set(owned) | set(desired)):
        if not OWNED.fullmatch(name):
            raise ValueError(f"Unexpected managed path {name!r}")
        before, after = owned.get(name), desired.get(name)
        actual = current(root / name)
        if actual != before:
            conflicts.append(name)
        elif before != after:
            actions.append((name, before, after))
    if conflicts:
        raise ValueError(f"{len(conflicts)} edited, missing or unowned file(s). No changes made. "
                         + ", ".join(conflicts[:12]))
    updated = {"format": "ModernMath statements 1", "commit": revision, "files": desired}
    metadata = (json.dumps(updated, indent=2, sort_keys=True) + "\n").encode()
    index_digest = hashlib.sha256(metadata).hexdigest()
    if previous != index_digest:
        actions.append((MANIFEST, previous, index_digest))
    if dry_run:
        for name, before, after in actions:
            label = "add" if before is None else "retire" if after is None else "update"
            print(label, name)
    print("Planned changes" if dry_run else "Files to change", len(actions))
    if dry_run or not actions:
        return
    root.mkdir(parents=True, exist_ok=True)
    # Do not touch .obsidian, personal notes or any unlisted file. Work on the same
    # volume and leave a visible recovery directory if an interrupted rollback fails.
    lock.mkdir()
    completed = []
    try:
        if current(index) != previous:
            raise ValueError("The vault changed during the refresh")
        for name, before, after in actions:
            target = root / name
            stage = lock / "new" / name
            backup = lock / "previous" / name
            check_root(target.parent)
            if after is not None:
                stage.parent.mkdir(parents=True, exist_ok=True)
                stage.write_bytes(metadata if name == MANIFEST else output[name])
                target.parent.mkdir(exist_ok=True)
            if current(target) != before:
                raise ValueError(f"{name} changed during the refresh")
            if before is not None:
                backup.parent.mkdir(parents=True, exist_ok=True)
                os.replace(target, backup)
            completed.append((target, backup, after))
            if after is not None:
                os.replace(stage, target)
    except BaseException:
        # Keep the recovery folder if an editor has written to a path meanwhile.
        for target, backup, after in reversed(completed):
            check_root(target.parent)
            if current(target) not in (None, after):
                raise ValueError(f"Concurrent edit. Recover original files from {lock}")
            if backup.exists():
                os.replace(backup, target)
            else:
                target.unlink(missing_ok=True)
        cleanup(lock, actions)
        raise
    cleanup(lock, actions)


def cleanup(lock, actions):
    """Delete only files inside the transaction we created, never the vault."""
    for part in ("previous", "new"):
        folder = lock / part
        check_root(folder)
        for child in ("Generated", "Maps"):
            refuse_link(folder / child)
        for name, _, _ in actions:
            (folder / name).unlink(missing_ok=True)
        for child in ("Generated", "Maps"):
            if (folder / child).exists():
                (folder / child).rmdir()
        if folder.exists():
            folder.rmdir()
    lock.rmdir()


def tree_hash(root):
    """A page export is disposable only while its entire tree still matches."""
    digest = hashlib.sha256()
    folders = [root]
    while folders:
        for path in sorted(folders.pop().iterdir()):
            refuse_link(path)
            if path.is_dir():
                folders.append(path)
                value = "directory"
            else:
                value = current(path)
            digest.update(json.dumps([path.relative_to(root).as_posix(), value]).encode())
    return digest.hexdigest()


def install_pages(folder, stage, names):
    """Swap validated page vaults only if all destinations are pristine build outputs.

    Markers live outside the individual vaults, hence outside the published ZIPs.
    """
    check_root(folder)
    changes = []
    for name in names:
        if Path(name).name != name or name in ("", ".", ".."):
            raise ValueError(f"Unexpected output directory {name}")
        destination = folder / name
        check_root(destination)
        marker = folder / ("." + name + ".generated")
        marker_hash = current(marker)
        prior = None
        if destination.exists():
            if marker_hash is None:
                raise ValueError(f"Unmanaged vault {destination}. Use a fresh output directory.")
            prior = tree_hash(destination)
            if marker.read_text(encoding="ascii").strip() != prior:
                raise ValueError(f"Existing or modified vault {destination}. Use a fresh output directory.")
        elif marker_hash is not None:
            raise ValueError(f"Missing vault for {marker}. Use a fresh output directory.")
        digest = tree_hash(stage / name)
        if digest != prior:
            changes.append((name, marker, prior, digest))
    for name, marker, prior, digest in changes:
        destination = folder / name
        check_root(destination)
        # Backups stay outside the disposable stage until the verified copy is installed.
        saved = Path(tempfile.mkdtemp(prefix=".prior-", dir=folder))
        previous = saved / name
        try:
            if prior is not None:
                destination.rename(previous)
                if tree_hash(previous) != prior:
                    raise ValueError(f"{name} changed during page export")
            (stage / name).rename(destination)
            stamp = saved / "marker"
            stamp.write_text(digest + "\n", encoding="ascii")
            os.replace(stamp, marker)
        except BaseException:
            if not (stage / name).exists() and destination.exists():
                destination.rename(stage / name)
            if previous.exists():
                previous.rename(destination)
            (saved / "marker").unlink(missing_ok=True)
            saved.rmdir()
            raise
        if previous.exists():
            previous.rename(stage / name)
        saved.rmdir()
