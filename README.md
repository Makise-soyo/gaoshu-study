# gaoshu-study · 高数学习站（个人版）

依照同济《高等数学》**第八版上、下册**目录组织的个人数学学习网页：12 章、82 节。

> 本仓库由 `izumifushimi/Calculus-Study`（知微 · 高等数学）移植而来，仅作个人学习使用，当前为私有仓库。
> 课程正文、题目与代码版权归原作者所有；如将来改为公开仓库，请先联系原作者取得许可，或替换为自编内容与实现。

## 功能

- **章节讲义**：每节包含知识讲解、典型例题、易错提醒
- **随堂练习**：每节一道选择题 + 一道填空题；第 7 章及下册第 8–12 章共 46 节另有学习目标、分步讲解与独立练习
- **刷题与错题本**：作答后即时判分、查看解析，错题自动收进错题本
- **配套视频课程**：结合 B 站 UP 主「一高数」《高等数学（上）/（下）全集》60 个视频，覆盖 63 个小节；每节顶部与右侧栏内嵌 B 站官方播放器，另有「视频课程」页按章折叠浏览，以及 8 个学习方法 / 期末冲刺 / 刷题类视频
- **复习工具**：全文搜索（含视频标题）、公式手册、收藏、章节进度、阅读进度条
- **交互数学实验**：四个可拖参数的动态图形
- **进度存储**：浏览器本地保存，支持进度导出（只读 JSON 备份）
- **手机适配**：桌面端与手机端两种布局

全站为静态 HTML / CSS / JavaScript，KaTeX 与字体本地加载，无外部运行时依赖。

## 本地预览

```sh
npm install
python3 scripts/build-data.py
npm run check
npm start
```

然后访问 http://localhost:4173 。

也可以直接用浏览器打开 `dist/index.html`（起本地服务器体验更完整）。

## 目录结构

```
dist/                    发布与部署目录（index.html / app.js / data.js / style.css / vendor/KaTeX）
scripts/
  course.txt             课程概要、公式与自动练习
  expanded-lessons.txt   第 7–12 章完整讲解
  videos.txt             小节 ↔ B 站视频映射（含 8 条 extra 视频）
  video-meta.json        60 个视频的元数据（bvid / 标题 / 时长 / 封面）
  build-data.py          生成 dist/data.js
  check.cjs              全课程与交互自检
  browser-check.cjs      桌面 / 手机布局与操作流程检查
.github/workflows/       推送到 main 后自动校验并部署 GitHub Pages（需仓库已开启 Pages）
```

## 修改内容后

课程文本改的是 `scripts/course.txt` 或 `scripts/expanded-lessons.txt`，改完重新运行：

```sh
python3 scripts/build-data.py
npm run check
```

`dist/data.js` 是生成文件，需要一并提交。

## 上线

- 当前为私有仓库，GitHub Pages 对私有仓库需要付费计划，所以暂不发布。
- 将来改为公开后：在仓库 Settings → Pages 把 Source 设为 **GitHub Actions**，再推送一次 `main`，工作流会自动校验并部署到
  `https://makise-soyo.github.io/gaoshu-study/`。

## 来源

- 上游项目：https://github.com/izumifushimi/Calculus-Study
- 教材目录来源：高等教育出版社产品检索系统，书目 ID 62cdab46938b7cc2960eedb1（上册）、62bc8b97938b7cc2960eebb7（下册）
- 配套视频：B 站 UP 主「一高数」https://space.bilibili.com/1035929235/video （合集《高等数学（上）全集！从入门到精通》《高等数学（下）全集！从入门到精通》）；站内仅通过 B 站官方播放器嵌入，视频版权归原作者所有