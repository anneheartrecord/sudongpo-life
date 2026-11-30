# 苏东坡的一生

[English](README_EN.md) | 简体中文

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Language](https://img.shields.io/badge/language-HTML%20%2B%20JavaScript-e34c26.svg)
![Build](https://img.shields.io/badge/build-Python%203%20stdlib-3776AB.svg)
[![Demo](https://img.shields.io/badge/demo-GitHub%20Pages-2ea44f.svg)](https://anneheartrecord.github.io/sudongpo-life/)

把苏轼一生的行迹、仕途起落和名篇放进同一个页面。单个 HTML 文件，中英双语，打开就能读。

**在线阅读**：https://anneheartrecord.github.io/sudongpo-life/

![开篇](docs/images/hero.png)

## 页面里有什么

- **开篇**：竖排《自题金山画像》，末句的黄州、惠州、儋州做成三枚印章，点一下跳到地图上对应的那一站。

- **一生行迹**：一张水墨风格的地图，标出长江、淮河与运河，按时间连出 24 站路线，可以自动播放，也可以逐站看。每站卡片列出年份、虚岁、官职、这一段写下的名篇和途经地。按途经地直线累计约 23,400 公里，停驻过 15 座城市。

- **仕途起落**：官位分成中枢、京官、知州、副职或闲职、贬谪安置、下狱六档，画成一条阶梯线，上方的印章标出 16 篇名篇的写作年份，点印章能读名句。16 篇里有 9 篇写于贬谪期间，而贬谪只占他仕途时间的 33%。这 16 篇是挑出来的常见篇目，不代表全部作品。

- **黄州四年**：讲东坡这个名字的由来。配一个可以点的小组件，还原他在《答秦太虚书》里写的过法：每月四千五百钱分成三十串挂在梁上，每天天亮挑下一串。旁边是黄州时间线和竖排的《定风波》。

- **数据出处**：年龄、日期、坐标、里程怎么换算，哪些条目核对过，哪些还没有，以及待核对的参考书目。

![一生行迹](docs/images/route.png)

![仕途起落](docs/images/curve.png)

![黄州四年](docs/images/huangzhou.png)

手机上目录收成顶部一排标签，系统为深色模式时页面换成夜色主题：

<img src="docs/images/phone.png" alt="手机深色模式" width="320">

## 数据可信到什么程度

这个项目还在核对中。请把页面当作讲述底稿，不要当作考据结论。

- **已对照网络资料核对**：生卒日期，乌台诗案的被捕与下狱日期，在黄州先住定惠院、后迁临皋亭，雪堂建于 1082 年，1084 年四月离黄州后游庐山、七月在金陵访王安石，1101 年五月在金山寺为李公麟所画的像题诗，《答秦太虚书》原文。依据的是维基百科、新闻报道和维基文库，还不是年谱原书。

- **尚未逐条核对**：到黄州的具体日期，其余各站的日期与官职，除《答秦太虚书》以外的诗文原文，地图上的全部途经地。途经地是按常见记载拼出的示意路线，海岸线与河道按今天的大致走向绘制。

完整清单和核对进度见 [docs/PROGRESS.md](docs/PROGRESS.md)。发现错误欢迎开 issue，最好附上年谱或原书的出处与页码。

## 怎么做出来的

- **事实底稿**：`data/facts.json` 是唯一事实源，包括 24 站、16 篇名篇、官阶分段、地名坐标、黄州专题和参考书目。底稿由 Claude 整理，部分条目对照网络资料核对过。

- **页面文字**：中英文字由 Gemini 按事实底稿撰写，存在 `data/copy/`。

- **构建**：`build.py` 把底稿和文字合进 `src/template.html`，生成 `index.html`。它会独立重算页面上的里程、城市数和贬谪占比，数据一改，数字的变化就会出现在构建输出里。

- **绘制**：地图、曲线和远山都是页面运行时用原生 JavaScript 画出的 SVG，没有用任何前端框架。

## 本地运行

用浏览器直接打开 `index.html`。

改了数据或模板之后重新构建：

```bash
python3 build.py
```

构建输出会打印复核数字：

```text
km=23369 rounded=23400 places=15 stops=24 ban_share=0.334 works_in_ban=9/16 missing_coords=[]
```

在桌面和手机两种宽度、中英两种语言下检查页面没有报错、没有横向溢出，并刷新 README 截图：

```bash
pip install playwright && playwright install chromium
python3 scripts/check.py --shots
```

## 目录

```text
index.html          构建产物，GitHub Pages 直接服务
src/template.html   页面模板：样式、结构和全部交互脚本
data/facts.json     事实底稿
data/copy/          页面中英文字
build.py            合并数据并复核数字
scripts/check.py    无头浏览器检查与截图
docs/PLAN.md        方案：功能规划和待拍板的决策
docs/PROGRESS.md    进度：版本记录、核对清单和已知问题
```

## 参考书目

下面是计划用来逐条核对事实的书目，目前的页面内容还没有对照它们核对过：孔凡礼《苏轼年谱》，林语堂《苏东坡传》，李一冰《苏东坡新传》，王水照与崔铭的《苏轼传》，《宋史·苏轼传》，以及诗文底本《苏轼诗集》《苏轼文集》《东坡乐府》。核对时计划以年谱为准。

## 许可证

[MIT](LICENSE)
