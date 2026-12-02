# Daily content contract / 每日内容约定

The website is a one-time design. Open the **repository-root index.html** from a full clone or ZIP. No build, server, CDN, account, or package installation is required; JavaScript must be enabled for navigation and labs.

## Daily publishing (content only)

- Preserve `index.html`, `daily-study/assets/` and existing day pages. Do not redesign the site or regenerate layout/CSS/JS daily.
- Create `web/Dxx.html`, a complete UTF-8 HTML lesson, using the existing D07.html structure: link `../assets/study.css`, defer `../assets/lesson.js`, body class lesson-page, main lesson-wrap, lesson-hero, toc, article content. Include all public bilingual teaching, worked examples, all exercises, code, diagrams, static quiz, grading and review. Use semantic h2/h3, codeblock/codehead/pre/code, table-wrap/table, details/summary (answers collapsed), real static SVG or accessible diagrams. Do not link out to Markdown for necessary teaching or solutions.
- Include interactive labs inside the daily page using an iframe with class lab-frame, sandbox="allow-scripts", and src="../Dxx/interactive.html"; include a standalone lab link. Add the fixed shared script `<script src="../assets/lab-resize.js"></script>` before the lab's closing HTML tag. Use no external dependencies; for exams collapse the lab until after the test. Static equivalents remain in the HTML lesson.
- Update `web/days.js` **only the data array** `window.IADE_DAYS = [...];` with day (Dxx), date (YYYY-MM-DD), title, minutes (integer), archive (e.g. "Daily lesson / 当日教程"). Keep all existing records. No new UI code in this data file. Mark ready only after the actual lesson and lab exist. Root index automatically lists 30 days, highlights published days, and opens newest published lesson unless a day hash is selected.
- Keep existing Markdown and course archive as supplementary materials. Update content/index only as authorized. Verify HTML, all relative paths, lessons, answers, and registry before reporting commit. Never publish private records, marks, original copyrighted PDFs, credentials or private links. Browser completion is local-only; not actual attendance, grades, or TickTick sync.
- Read existing files first, preserve manual changes, use safe non-force commit to main, and report any failure honestly.

Historical D01–D02 are reconstructed and D03–D07 are adapted from previous archives, not exact chat exports. Interactive labs reproduce selected experiments, not every original chat widget.
