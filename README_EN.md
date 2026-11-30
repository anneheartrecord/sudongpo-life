# The Life of Su Dongpo

English | [简体中文](README.md)

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Language](https://img.shields.io/badge/language-HTML%20%2B%20JavaScript-e34c26.svg)
![Build](https://img.shields.io/badge/build-Python%203%20stdlib-3776AB.svg)
[![Demo](https://img.shields.io/badge/demo-GitHub%20Pages-2ea44f.svg)](https://anneheartrecord.github.io/sudongpo-life/)

The travels, career swings and best-known writing of Su Shi (Su Dongpo, 1037–1101) on one page. A single HTML file, in Chinese and English, that opens straight in the browser.

**Read it online**: https://anneheartrecord.github.io/sudongpo-life/

![Opening](docs/images/hero.png)

## What is on the page

- **Opening**: his late poem *Self-Inscription on My Portrait at Jinshan*, set vertically. The three places in its last line, Huangzhou, Huizhou and Danzhou, are seals; click one to jump to that stop on the map.

- **A life on the road**: an ink-style map with the Yangtze, the Huai River and the Grand Canal, and a 24-stop route drawn in order. Play it or step through it. Each stop's card gives the years, his age, his office, the works he wrote there and the places he passed through. Summed as straight lines through those waypoints, the route comes to about 23,400 km across 15 cities.

- **Rise and fall**: his offices sorted into six tiers, from the central government down to exile and prison, drawn as a stepped line. Seals above it mark when 16 well-known works were written; click one to read a line. 9 of the 16 date from his years of exile, which make up only 33% of his career. The 16 are a selection of commonly read pieces, not his whole output.

- **Four years in Huangzhou**: how the name Dongpo came about, plus a small widget that replays the budget he described in a letter to Qin Guan: 4,500 cash a month, split into 30 strings hung from a beam, one taken down each morning. Next to it, a Huangzhou timeline and the full text of *Ding Feng Bo*.

- **Sources**: how ages, dates, coordinates and distances are worked out, which facts have been checked and which have not, and the books still to check against.

![A life on the road](docs/images/route.png)

![Rise and fall](docs/images/curve.png)

![Four years in Huangzhou](docs/images/huangzhou.png)

On a phone the contents list becomes a row of tabs at the top, and the page switches to a night theme when the system is in dark mode:

<img src="docs/images/phone.png" alt="Phone, dark mode" width="320">

## How far to trust the data

Fact-checking is still in progress. Treat the page as material for telling the story, not as settled scholarship.

- **Checked against online sources**: his birth and death dates, the arrest and jailing dates of the Crow Terrace case, his lodgings in Huangzhou, the Snow Hall being built in 1082, leaving Huangzhou in 1084 for Mount Lu and a visit to Wang Anshi in Jinling, inscribing the portrait by Li Gonglin at Jinshan Temple in 1101, and the text of the letter to Qin Guan. The sources are Wikipedia, news articles and Wikisource, not yet the chronicle itself.

- **Not yet checked one by one**: the exact day he arrived in Huangzhou, the dates and offices of the other stops, every poem and essay text except that letter, and all waypoints on the map. The waypoints are an illustrative route pieced together from common accounts; coastlines and rivers follow their rough present-day course.

The full list and its progress are in [docs/PROGRESS.md](docs/PROGRESS.md), which, like [docs/PLAN.md](docs/PLAN.md), is written in Chinese. If you find a mistake, please open an issue, ideally citing the chronicle or book and page.

## How it was made

- **Fact sheet**: `data/facts.json` is the single source of facts: 24 stops, 16 works, career tiers, place coordinates, the Huangzhou section and the reading list. Claude compiled it; some entries were checked against online sources.

- **Page text**: the Chinese and English text was written by Gemini from the fact sheet and lives in `data/copy/`.

- **Build**: `build.py` merges the facts and text into `src/template.html` and writes `index.html`. It recomputes the distance, city count and exile share on its own, so a data change that moves a number shows up in the build output.

- **Drawing**: the map, the career line and the mountains are SVG drawn at runtime in plain JavaScript, with no front-end framework.

## Run it locally

Open `index.html` in a browser.

After changing data or the template, rebuild:

```bash
python3 build.py
```

The build prints its cross-check numbers:

```text
km=23369 rounded=23400 places=15 stops=24 ban_share=0.334 works_in_ban=9/16 missing_coords=[]
```

To check that the page has no errors and no horizontal overflow at desktop and phone widths in both languages, and to refresh the README screenshots:

```bash
pip install playwright && playwright install chromium
python3 scripts/check.py --shots
```

## Layout

```text
index.html          built page, served as-is by GitHub Pages
src/template.html   page template: styles, markup and all interaction code
data/facts.json     fact sheet
data/copy/          page text in Chinese and English
build.py            merges data and cross-checks the numbers
scripts/check.py    headless-browser checks and screenshots
docs/PLAN.md        plan: features and the decisions still open
docs/PROGRESS.md    progress: version log, fact-check list and known issues
```

## Reading list

These are the books the facts are still to be checked against; the current page has not yet been checked against them: Kong Fanli's *Chronicle of Su Shi* (苏轼年谱), Lin Yutang's *The Gay Genius*, Li Yibing's *A New Biography of Su Dongpo*, Wang Shuizhao and Cui Ming's *Biography of Su Shi*, his biography in the *History of Song*, and, for poem and essay texts, his collected poems, prose and lyrics. Where they disagree, the plan is to follow the chronicle.

## License

[MIT](LICENSE)
