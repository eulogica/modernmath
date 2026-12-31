# Shared hydration experiment (#635)

**Research only.** This folder is not referenced by any workflow. Do not deploy the fixtures or merge this as an implementation. The experiment is tied to the observed `light_pages.py` output format and uses an explicit synchronous asset to preserve enqueue order. It does not claim a supported MyST configuration toggle.

## Reproduction

Download fresh UTF-8 HTML snapshots of at least two lightened pages, then run:

```sh
python3 myst/tools/experiments/shared_hydration/shared_hydration.py --out /tmp/modernmath-hydration-fixtures snapshot1.html snapshot2.html
(cd myst/tools/experiments/shared_hydration && python3 -m unittest -v)
```

The input pages stay unchanged. The output folder must not already exist. Only feed snapshots from the same build. The experiment refuses unfamiliar stream encodings, multiple enqueue calls and non-lightened pages. It matches actual serialized values at identical indices and checks exact substring identity, rather than assuming a hard-coded index offset. The fixtures need their original theme resources and a same-origin server for a full visual test; they are not a complete site. The newly generated script is content-addressed. The explicit synchronous load introduces a new request on a cold visit and no production missing-asset recovery is implemented.

## Observations: 31 December 2026

Seven public MyST pages returned HTTP 200 on identity-encoded GET requests. Their first hydration call has a common run of 18,180 serialized array elements (indices 13 through 18192); the observed exact shared string is 797,157 UTF-8 bytes. The theme's data include common project configuration, table of contents and pages. The candidate asset is 797,270 raw bytes and 168,121 modeled gzip bytes (Python gzip level 6, no HTTP overhead).

| Page | Original raw HTML | Experimental raw HTML | Original modeled gzip | Experimental modeled gzip (HTML only) |
| --- | ---: | ---: | ---: | ---: |
| Profinite groups | 3,641,524 | 2,844,463 | 655,912 | 486,600 |
| Matrix unitary groups | 3,266,583 | 2,469,522 | 587,508 | 418,200 |
| Baire category | 2,650,498 | 1,853,437 | 479,818 | 310,809 |
| Polish spaces | 2,106,967 | 1,309,906 | 398,044 | 229,225 |
| Classical sequence spaces | 2,032,601 | 1,235,540 | 382,883 | 214,040 |
| Unitary representations | 1,956,865 | 1,159,804 | 375,117 | 205,708 |
| Automorphism groups | 1,932,241 | 1,135,180 | 367,121 | 198,525 |

Across seven distinct document loads, original modeled gzip totals 3,246,403 bytes. The experiment totals 2,231,228 bytes if the asset is downloaded once and retained: 31.27% less. On a cold profinite visit, the modified HTML plus asset totals 654,721 modeled bytes, versus 655,912 original (only 1,191 bytes difference; a new request could make this worse). A subsequent full-page navigation with the asset cached saves about 169 KB. Client-side MyST navigation may already reuse shared state; savings on those transitions are not established. These are size estimates, not measured browser transfer/LCP/SEO improvements. Two large sample pages still have raw HTML above 2 MB; their visible content already appears before the hydration data.

Validation: exact prefix + shared + suffix equality; all content outside the enqueue script byte-identical on the snapshots; original decoded stream SHA-256 matched the reconstructed input to a JavaScript enqueue stub in Node on all seven fixtures. Synthetic unittest coverage includes quotes, script terminators, Unicode, escaped backslashes and refusal of an unrecognised source. No full theme/DOM interaction test was performed.

## Next gate

MyST's official performance guide describes existing client-side navigation/prefetch and shared assets (https://mystmd.org/guide/accessibility-and-performance). Its static build developer guide describes a supported custom-theme development route (https://mystmd.org/guide/developer). No documented configuration switch for this particular serialized-data deduplication was confirmed. Prefer upstream-supported theme changes if available; avoid relying on undocumented serialized offsets or changing the theme's contract.

Before any production proposal, run the exact original and experimental site from isolated same-origin test deployments. Measure cold first load, repeat full-document loads and ordinary in-app navigations separately. Compare transfer, request timings, LCP and long tasks over repeated runs; confirm metadata, links, direct anchors, mathematical text with scripting disabled, KaTeX, folded proofs, previews and search. Test asset failure, cache invalidation between builds and consistency across page variants. Retain the current content-size budget and standard editorial and CI protections. If there is no repeatable user benefit or the cold visit regresses, don't ship it.

## R2 correction and local browser gate
The first prototype used a relative shared-asset URL. On different chapter URLs that would resolve to different cache keys (or fail with a single common asset). R2 now emits a single root-relative URL, `/__mm_experiment__/shared-<sha256>.js`, and stores it under the corresponding output subdirectory. Serve that path on the same isolated origin with an immutable cache policy; the URL changes with content. All seven reconstructed enqueue strings again matched the original SHA-256 in Node, and the synthetic tests passed, including common URL assertions. Modeled aggregate gzip is now 2,231,292 bytes versus 3,246,403, still approximately 31.27% lower *conditional on one cached asset*. The cold-load size result remains effectively neutral.

A local headless Chromium comparison was attempted with two distinct local origins mapping the original and experimental pages to their original chapter paths. The runtime failed before opening either page: `/usr/bin/chromium` points to a missing executable (`/usr/lib/chromium/chromium`). No actual browser cache hit, LCP, render or interaction measurements were taken. The next gate remains unchanged; no deployment or production implementation is recommended on these results.
