#!/usr/bin/env python3
"""Offline experiment for issue #635; NOT a build step or a deployable plugin.

Given snapshots of multiple lightened MyST pages, find their longest *identical*
contiguous run at the same indices of the serialized hydration array. Write
isolated HTML fixtures that load the exact shared substring once as a same-origin,
content-addressed script, then reconstruct the original string before enqueue.
The rest of the HTML stays unchanged. Report modeled gzip sizes (not browser
performance or live HTTP bytes). Does not contact a server or modify inputs.
"""
import argparse
import ast
import gzip
import hashlib
import itertools
import json
from pathlib import Path
import re

MARKER = 'window.__reactRouterContext.streamController.enqueue('


def js_string(value):
    # Match the escaping convention in light_pages.py; never embed literal script ends.
    escaped = json.dumps(value, ensure_ascii=False)[1:-1].replace('\\"', '"').replace("'", "\\'")
    escaped = escaped.replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    return "'" + re.sub(r'<(?=!--|/?script)', r'\\u003c', escaped, flags=re.I) + "'"


def array_elements(stream):
    """Return exact source ranges for values in the one top-level JSON array."""
    decoder = json.JSONDecoder()
    if not stream.startswith('['):
        raise ValueError('not an array')
    i = 1
    spans = []
    while True:
        while i < len(stream) and stream[i].isspace():
            i += 1
        if stream[i] == ']':
            return spans
        _, end = decoder.raw_decode(stream, i)
        spans.append((i, end))
        i = end
        while i < len(stream) and stream[i].isspace():
            i += 1
        if stream[i] == ']':
            return spans
        if stream[i] != ',':
            raise ValueError('not an array element delimiter')
        i += 1


def parse_page(path):
    page = path.read_bytes().decode('utf-8')
    if page.count(MARKER) != 1 or '<!-- light_pages.py -->' not in page:
        raise ValueError(f'{path}: expected one lightened enqueue')
    start = page.index(MARKER)
    if page[start-len('<script>'):start] != '<script>':
        raise ValueError(f'{path}: unexpected script start')
    end = page.index('</script>', start)
    call = page[start+len(MARKER):end]
    if not call.endswith(');'):
        raise ValueError(f'{path}: unexpected call ending')
    literal = call[:-2]
    # Parse a literal only, no execution of code copied from a website.
    stream = ast.literal_eval(literal)
    if not isinstance(stream, str) or not isinstance(json.loads(stream), list):
        raise ValueError(f'{path}: stream not a JSON array')
    # On a snapshot emitted by light_pages, encoder must round-trip exactly.
    if js_string(stream) != literal:
        raise ValueError(f'{path}: unsupported string encoding')
    spans = array_elements(stream)
    return {'path': path, 'html': page, 'start': start-len('<script>'),
            'end': end+len('</script>'), 'stream': stream, 'spans': spans}


def longest_exact_run(pages):
    min_len = min(len(p['spans']) for p in pages)
    def equal(i):
        a, b = pages[0]['spans'][i]
        ref = pages[0]['stream'][a:b]
        return all(p['stream'][p['spans'][i][0]:p['spans'][i][1]] == ref for p in pages[1:])
    runs = []
    start = 0
    for same, group in itertools.groupby(range(min_len), key=equal):
        n = len(list(group))
        if same:
            runs.append((n, start, start+n))
        start += n
    if not runs:
        raise ValueError('no common span')
    _, lo, hi = max(runs)
    def extract(p):
        return p['stream'][p['spans'][lo][0]:p['spans'][hi-1][1]]
    shared = extract(pages[0])
    if not all(extract(p) == shared for p in pages):
        raise ValueError('element separators differ; refusing to rewrite')
    return lo, hi, shared


def size(s):
    b = s.encode('utf-8')
    return len(b), len(gzip.compress(b, compresslevel=6, mtime=0))


def experiment(paths, out):
    pages = [parse_page(p) for p in paths]
    lo, hi, shared = longest_exact_run(pages)
    sha = hashlib.sha256(shared.encode('utf-8')).hexdigest()
    name = 'shared-'+sha+'.js'
    asset_url = '/__mm_experiment__/'+name
    key = '__mm_experimental_hydration_'+sha[:16]
    asset = 'window.'+key+'='+js_string(shared)+';\n'
    out.mkdir(parents=True, exist_ok=False)
    (out / '__mm_experiment__').mkdir()
    (out / '__mm_experiment__' / name).write_text(asset, encoding='utf-8', newline='')
    rows = []
    for p in pages:
        a = p['spans'][lo][0]
        b = p['spans'][hi-1][1]
        prefix, suffix = p['stream'][:a], p['stream'][b:]
        assert prefix + shared + suffix == p['stream']
        # Synchronous script deliberately leaves the original enqueue ordering unchanged.
        # Local same-origin asset required; do not use on a production page.
        script = ('<script src="'+asset_url+'"></script><script>'+MARKER+
                  js_string(prefix)+'+window.'+key+'+'+js_string(suffix)+');</script>')
        transformed = p['html'][:p['start']] + script + p['html'][p['end']:]
        # Header and body outside the enqueue stay byte-identical.
        assert transformed[:p['start']] == p['html'][:p['start']]
        assert transformed[p['start']+len(script):] == p['html'][p['end']:]
        (out/p['path'].name).write_text(transformed, encoding='utf-8', newline='')
        original_raw, original_gzip = size(p['html'])
        modified_raw, modified_gzip = size(transformed)
        rows.append(dict(file=p['path'].name, original_raw=original_raw,
                         experimental_raw=modified_raw, original_gzip=original_gzip,
                         experimental_gzip=modified_gzip,
                         stream_sha256=hashlib.sha256(p['stream'].encode('utf-8')).hexdigest()))
    raw, compressed = size(asset)
    result = dict(span=[lo,hi], elements=hi-lo, shared_stream_bytes=size(shared)[0],
                  asset="__mm_experiment__/"+name, asset_url=asset_url, asset_raw=raw, asset_gzip=compressed, rows=rows,
                  original_gzip_total=sum(r['original_gzip'] for r in rows),
                  experiment_gzip_total_one_asset=compressed+sum(r['experimental_gzip'] for r in rows),
                  warning='Offline modeled transfer only; no browser timing, cache or rendering validation.')
    (out/'measurements.json').write_text(json.dumps(result, indent=2)+'\n')
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('pages', type=Path, nargs='+')
    args=p.parse_args()
    if len(args.pages) < 2 or len({p.name for p in args.pages}) != len(args.pages):
        p.error('supply at least two snapshots with unique basenames')
    print(json.dumps(experiment(args.pages, args.out), indent=2))

if __name__ == '__main__':
    main()
