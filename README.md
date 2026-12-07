# make.fun news image entry

A one-page newspaper front page summing up the world news of Monday 7 December
2026 in a single 1024x1024 render. It gathers **36 stories** into a
"wide-first" lead layout with a standfirst, a stats strip, a regional
distribution bar, and a set of ledes, mids, and briefs. Every story was
reported that day, with each claim attributed to the listed outlet.

## Badges

[![entry](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207)

[![silver byte rank](https://make.fun/badge/news-image-20261207/silver-byte/news-image-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207)

[![silver byte reward](https://make.fun/badge/news-image-20261207/silver-byte/news-image-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207)

## How it works

The canonical finished render lives in this repo as `entry.png`. `main.py`
copies it into the output directory (from `MAKEFUN_OUTPUT_DIR`, defaulting to
`/output`), validates that it is a valid PNG, sets its permissions to `0644`,
and prints how many bytes were written.
