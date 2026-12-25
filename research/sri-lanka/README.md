# Sri Lankan market research

The evidence behind the [Sri Lankan skill](../../sri-lanka-product-films/SKILL.md). Checked 24 to 26 December 2026.

| Folder | What is inside | Size |
|---|---|---|
| [brands-and-buyers](brands-and-buyers/README.md) | What local brand films look like, campaigns, Asian comparisons, buyers and payment, and a [log of every film](brands-and-buyers/film-log.csv) | 1,434 Sri Lankan and 155 other Asian films seen as stills |
| [culture-and-rules](culture-and-rules/README.md) | Seasons with 2027 dates, objects, crafts, offence, advertising rules, fonts and text tests | About 90 links, read as summaries |
| [social-reports](social-reports/README.md) | Another researcher's reports on social adverts, what we took and what we left out | 25 adverts, read and not viewed |

## Still missing

| Missing | How it will be added |
|---|---|
| Food, craft and festival films on social platforms, comments, shop pages, and any TikTok film | A separate researcher is collecting these. Each report goes in `social-reports/sources`, then its lessons go into the guides |
| Sound in local adverts | Same researcher, by playing the films |
| Tests in Nano Banana and Google Flow | Run the seven films in the examples guide first, then correct the "ask for" lines |
| A native Sinhala reader and a native Tamil reader | Check the names, the cultural notes and any line before use |

## Adding a new report

1. Put it in `social-reports/sources`, add a row to that folder's page, and say for each fact whether it was played, seen as stills, or read.
2. Change the guide it affects. Raise the counts only for films that were really seen.
3. Run `python3 tools/build.py`, then `python3 tools/check.py`, and add a line to the [changelog](../../CHANGELOG.md).
