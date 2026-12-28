# gaoshu-study · 高数学习站（个人版）

依照同济《高等数学》**第八版上、下册**目录组织的个人数学学习网页：12 章、82 节。

> 在线访问：**https://makise-soyo.github.io/gaoshu-study/**

> 本仓库由 `izumifushimi/Calculus-Study`（知微 · 高等数学）移植而来，仅作个人学习使用。
> 课程正文、题目与代码版权归原作者所有；如需再分发或商用，请先联系原作者取得许可，或替换为自编内容与实现。

## 功能

- **章节讲义**：每节包含核心知识点、常记公式、知识讲解、典型例题、**2 道课本例题**与易错提醒；全站共 **329 个核心知识点**、**366 条常记公式**与 **164 道课本例题**（按同济第八版对应小节整理，附完整解答步骤，每条公式附适用条件或记忆提示）
- **随堂练习**：每节一道选择题 + 一道填空题；第 7 章及下册第 8–12 章共 46 节另有学习目标、分步讲解与独立练习
- **刷题与错题本**：作答后即时判分、查看解析，错题自动收进错题本
- **配套视频课程**：结合 B 站 UP 主「一高数」《高等数学（上）/（下）全集》60 个视频，覆盖 63 个小节；每节顶部有配套视频卡片（桌面端为紧凑横排，点击后展开为页内播放器）与右侧栏「本节视频」，另有「视频课程」页按章折叠浏览（`#videos`，支持 `#videos/5` 直达第 5 章），以及 8 个学习方法 / 期末冲刺 / 刷题类视频。60 张封面已保存到本地 `dist/assets/videos/`，播放通过 B 站官方播放器 iframe，关闭所在章节会自动停止播放
- **复习工具**：全文搜索（覆盖知识点、常记公式与课本例题，含视频标题，输入“一高数”或留空可直接进入视频课程）、公式手册（「常记公式」按章折叠速查 + 「单节核心公式」卡片视图）、收藏、章节进度、阅读进度条
- **交互数学实验**：四个可拖参数的动态图形
- **进度存储**：浏览器本地保存，支持进度导出（只读 JSON 备份）
- **手机适配**：桌面端与手机端两种布局，视频页手机端默认折叠所有章节

全站为静态 HTML / CSS / JavaScript，KaTeX、字体与视频封面均本地加载；仅播放视频时需要联网访问 B 站播放器。

## 本地预览

```sh
npm install
python3 scripts/build-data.py
npm run check
npm start
# 另开一个终端可跑真实浏览器检查（需本机装有 Chrome 或 Edge，或设置 CHROME_PATH）
npm run check:browser
```

然后访问 http://localhost:4173 。

也可以直接用浏览器打开 `dist/index.html`（起本地服务器体验更完整）。

## 目录结构

```
dist/                    发布与部署目录（index.html / app.js / data.js / style.css / vendor/KaTeX）
  assets/videos/         60 个视频封面（480×270 webp，本地加载）
scripts/
  course.txt             课程概要、公式与自动练习
  expanded-lessons.txt   第 7–12 章完整讲解
  knowledge/ch01.txt…    各章核心知识点与常记公式（P 为要点，F 为公式）
  textbook/ch01.txt…     各章课本例题（E 为例题，S 为文字步骤，M 为展示公式）
  videos.txt             小节 ↔ B 站视频映射（含 8 条 extra 视频）
  video-meta.json        60 个视频的元数据（bvid / 标题 / 时长 / 远程封面地址）
  fetch-covers.py        下载视频封面到 dist/assets/videos/
  build-data.py          生成 dist/data.js
  check.cjs              全课程、视频与交互自检
  browser-check.cjs      桌面 / 手机布局与操作流程检查（自动寻找本机 Chrome / Edge）
.github/workflows/       推送到 main 后自动校验并部署 GitHub Pages
```

## 修改内容后

课程文本改的是 `scripts/course.txt` 或 `scripts/expanded-lessons.txt`，核心知识点和常记公式改的是 `scripts/knowledge/ch*.txt`，课本例题改的是 `scripts/textbook/ch*.txt`，改完重新运行：

```sh
python3 scripts/build-data.py
npm run check
```

`dist/data.js` 是生成文件，需要一并提交。

视频映射改的是 `scripts/videos.txt`；新增视频时把元数据补进 `scripts/video-meta.json` 后运行 `npm run covers` 下载封面，再重新生成数据。`build-data.py` 会校验每个视频都有对应封面、每个映射的小节都存在。

## 排查与自检

- `npm run check`：jsdom 下跑完全部 82 节、329 个知识点、366 条常记公式、164 道课本例题、164 道题、公式渲染、错题本/收藏/进度、搜索、四个实验，以及 60 个视频映射、章节折叠、直达链接与本地封面完整性。
- `npm run check:browser`：用真实浏览器（Edge / Chrome）走一遍桌面与 390px 手机布局、答题、刷新持久化、搜索跳转、黎曼和交互和手机端导航。

## 在线访问

- 网站已通过 GitHub Pages 发布：https://makise-soyo.github.io/gaoshu-study/
- 推送到 `main` 后，GitHub Actions 会自动校验并部署；仓库 Settings → Pages 的 Source 为 **GitHub Actions**。

## 来源

- 上游项目：https://github.com/izumifushimi/Calculus-Study
- 教材目录来源：高等教育出版社产品检索系统，书目 ID 62cdab46938b7cc2960eedb1（上册）、62bc8b97938b7cc2960eebb7（下册）
- 配套视频：B 站 UP 主「一高数」https://space.bilibili.com/1035929235/video （合集《高等数学（上）全集！从入门到精通》《高等数学（下）全集！从入门到精通》）；站内仅通过 B 站官方播放器嵌入，视频版权归原作者所有