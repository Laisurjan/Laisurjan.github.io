# Laisurjan 教學創新作品庫

教師向的互動教材與教學工具展示站，發布於 `https://laisurjan.github.io/`。

## 收錄原則

- 收錄可供教師理解、試用或延伸的公開網頁。
- 依教學使用情境分類，不依程式語言分類。
- `money`、`hlbhteacher`、`teacher` 專案不收錄，也不進入自動詢問流程（例外：`teacher/ig/` 留言區教材頁、`teacher/jin/` 春秋棋局簡報、`teacher/jin/talk/` 說話的棋局、`teacher/scales/` 年關遊戲、`teacher/redbuilding/` 大觀園理家記、`teacher/gpt-talk/` 免費版 GPT 做教學遊戲（含前導簡報 `why.html`）、`teacher/campus3d/` 花蓮高商 3D 校園、`teacher/campusgame/` 校園改造遊戲經本人同意收錄；`teacher` 根目錄的行政人數統計頁仍不收錄）。
- 新專案不會自動加入：每日檢查流程會先開 Issue 詢問本人，確認後才更新展示站。

## 目前收錄（115 年 12 月 2 日核對）

共 **28 件**：教學工具 5 件、語文人文 12 件、跨域素養 11 件。

| 分類 | 作品 |
| --- | --- |
| 教學工具（5） | 即時互動平台、深度共讀 RIA、學習素材累積、免費版 GPT 做教學遊戲、做交通遊戲的代價與反思 |
| 語文人文（12） | 應用文：稱謂與題辭、即席・演說道場、《郁離子選》互動教學、縱谷無言、一個你以為你懂的制度、留言區：傷人與接住、名與利：春秋棋局、說話的棋局、年關：一桿「稱仔」、大觀園理家記、曲面鏡與透鏡 3D 實驗室、好運之島 |
| 跨域素養（11） | 花蓮縣災害風險地圖、台灣地理探險隊、地圖實驗室：把地球攤開、校園噪音地圖、上學路上、花蓮 Good Traffic Auto、花蓮高商 3D 校園、花蓮高商校園改造遊戲、未來魔法使圖鑑・新版、電玩主角刻板印象 BINGO、職場服務大挑戰 |

115/12/02 異動：首頁改版為「寅夜星光」；115/11/17 收錄的花蓮高商 3D 校園、校園改造遊戲、做交通遊戲的代價與反思補進 `data/projects.json`；「說故事學行銷 × 實地詢價」與舊版「未來魔法使圖鑑」不再展示（資料保留，標為 `retired`）。

## 網站結構

- `index.html`：首頁「寅夜星光」。首屏櫥窗、精選與全部作品清單，資料讀 `data/projects.json`，截圖在 `core/shots/`。
- `core/sky.html`：星空頁。作品依完成日期排成一圈，進場時依時間序亮起；點一顆星看說明、連結與相連的作品。
- `classic.html`：改版前的首頁，保留作對照，資料讀 `app.js`。

## 更新作品

1. 改 `data/build_data.py`（不要手改 JSON），再執行 `python -X utf8 data/build_data.py data/projects.json`。
2. 截圖：`python -X utf8 core/shoot.py <id>`，並在 `core/shots/t/` 放一張 240px 正方形縮圖。
3. 同步 `app.js` 的 `projects` 陣列：每日檢查流程靠它的 `repo:` 欄位判斷哪些專案已經問過。不再展示的作品加上 `retired: true`，不要整筆刪掉。
4. 更新本檔的件數與清單；`teacher` 專案底下的新路徑要一併寫進 `AGENTS.md` 的例外名單。

首頁櫥窗與精選放哪幾件，改 `index.html` 裡的 `STAGE` 與 `SYSTEMS` 兩行。

## 本機預覽

頁面用 `fetch` 讀資料，直接開檔案會是空白，要起伺服器：

```bash
python -m http.server 8766 --bind 127.0.0.1
# http://127.0.0.1:8766/
```
