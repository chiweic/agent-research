# 全集 reference sampling

Reproduces `docs/findings/quanji-references-2026-12-09.md`.

1. **Chapter list.** The 2020 reader's TOC is `https://ddc.shengyen.org/js/init_list.js`.
   The codes are the `NN-NN-NNN.html` keys.
2. **Sample.** 5% per 輯, minimum 4, series 00 excluded, `random.Random(20261209)`.
   The resulting codes are in `sample-2026-12-09.txt`.
3. **Fetch.** One request per second: `https://ddc.shengyen.org/html/<code>.html` into a
   scratch directory.
4. **Analyse.** Run:
   - `python3 -I analyze.py <rawdir> result.json`
   - `python3 -I classify.py` (expects `qj/result.json` and `qj/raw` relative to cwd).

**Never commit the fetched chapters.** 全集 text is personal-use only without 法鼓山's
written authorisation (`docs/wiki/faguquanji-2020.md`). Only codes, counts and titles live
in this repo.
