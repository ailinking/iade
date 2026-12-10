# IADE — Eight-course knowledge framework / 八科核心知识框架

Updated 2026-12-10 · [Semester index](README.md) · [Assessment and sources](assessment.md) · [Study plan](study-plan.md)

This is an independent exam-preparation map, not an official exam specification. Current instructor materials take precedence over older provisional notes. Eight-course working scope = seven documented courses + Information Design (scope pending). Mobile Programming remains a possible additional outstanding unit; its registration/validation status must be confirmed by the Academic Office. The seven documented courses total 30 ECTS; no credits are assumed for the additional units.

## 1. Core knowledge / 核心知识点

| Course / 科目 | Core topics / 核心知识点 | Competencies / 重点考核能力 | ECTS |
|---|---|---|---:|
| [Fundamentals of Programming](courses/01-fundamentals-of-programming/README.md) 编程基础 | C#, algorithms, data types, variables/constants, operators, control flow, loops, arrays/2D arrays, List, Dictionary, methods, OOP, inheritance, polymorphism, encapsulation, RGBA, Texture2D, grayscale conversion, ASCII images, Unity basics | Code reading, output prediction, debugging, independent implementation / 阅读代码、预测输出、找错、独立编程 | 5 |
| [Creative Programming](courses/02-creative-programming/README.md) 创意编程 | Unity Engine, GameObject, Component, C# scripts, lifecycle, collision/physics, Canvas, UI, events, prefabs, data-driven UI, AudioMixer, Coroutine, Animator, Unity Builds | Engine explanations, code analysis/error identification, implementation / 引擎原理、代码分析、错误识别、技术实现 | 5 |
| [Fundamentals of Data Science](courses/03-fundamentals-of-data-science/README.md) 数据科学基础 | Descriptive statistics, mean/median, variance, SD, covariance, correlation, linear regression, time series, probability, Bayes, distributions, sampling, inference, EDA, SVM, Naive Bayes, data visualization | Calculation, statistical reasoning, model understanding and chart analysis / 公式计算、统计推理、模型理解、图表分析 | 2.5 |
| [Digital Aesthetics](courses/04-digital-aesthetics/README.md) 数字美学 | Philosophical aesthetics, aesthetic experience, subjectivity/objectivity, digital art, authenticity/reproduction, artists and movements, AI, VR, AR, digital ethics | Concept explanation, theory comparison, case analysis, English argumentation / 概念解释、理论比较、案例分析、英文论述 | 2.5 |
| [Cyberculture](courses/05-cyberculture/README.md) 网络文化 | Cybernetics, feedback, Internet development and architecture, participatory culture, digital identity, network power, platform governance, four modalities of regulation (law, norms, market, architecture; current revision topic), digital culture research methods | Theory distinction, concept application, analysis of social phenomena / 理论辨析、概念应用、社会现象分析 | 2.5 |
| [Visual Ergonomics](courses/06-visual-ergonomics/README.md) 视觉人因工程 | Visual perception, cognition, attention, Gestalt, hierarchy, color/contrast, UX, usability, user-centered design, prototyping, usability testing, accessibility, multisensory design | Interface analysis, application of principles, issue identification and improvement / 界面分析、设计原则应用、问题识别及改进 | 2.5 |
| [Project I](courses/07-project-i/README.md) 交互媒体项目 | Algorithmic thinking, OOP, graphic transformations, 3D, interaction, animation, event-driven programming, text/media, generative art, implementation, testing, documentation, evaluation | Integrated knowledge, independent interactive project development, written explanation / 综合运用、独立开发交互项目、书面解释 | 10 |
| Information Design (Design de Informação) 信息设计 | Official syllabus and lecture materials unavailable; do not infer mandatory topics / 正式考纲和课件待取得，不编造必考范围 | Pending instructor confirmation / 待确认 | TBD |

**Learner priority (2026-12-10): Class 04 — Prefabs and Creating UI from Data, especially data-driven instantiation.** Read pp. 13–22 and the original InfoButton/InfoClass, InfoSpawner and InfoWindow scripts; trace InfoClass[] → foreach → Instantiate with Canvas parent → component lookup → assign data/window references → Start registers click and sets label → Clicked → ShowInfo updates shared panel. Practice independently creating at least three data-driven buttons under Scroll View Content, explaining serializable data, references, layout and Destroy vs SetActive. Include targeted MCQ, written explanation and code tracing/error identification in D20/D24; retest implementation in D27. Keep all other classes, courses and scheduled sessions unchanged. This priority reflects learner preference, not confirmed exam weighting.

## 2. Examination and study priority / 考试与优先级

Priorities are study-planning judgments based on credit weight, dependencies and assessment format, not official marks or guaranteed questions.

| Course | Examination status | Study priority |
|---|---|---|
| Project I | Confirmed four hours, written and practical | P0 |
| Fundamentals of Programming | 100% final exam; precise format to confirm | P0 |
| Creative Programming | MCQ, written explanations, code analysis/error identification | P0 |
| Fundamentals of Data Science | 100% written exam; FUC also mentions possible oral examination | P1 |
| Cyberculture | Individual test indicated; retake format to confirm | P1 |
| Visual Ergonomics | Exact final format to confirm | P2 |
| Digital Aesthetics | Exact final format to confirm | P2 |
| Information Design | Syllabus and exam details unavailable | Obtain materials first |

## 3. Knowledge relationships / 知识协同关系

The following conceptual diagram is a revision aid, not a formal prerequisite graph or a prescribed Project I examination scope.

```mermaid
flowchart TD
    FP["Fundamentals of Programming<br/>C# · Algorithms · OOP"] --> CP["Creative Programming<br/>Unity · Interaction · Implementation"]
    DS["Fundamentals of Data Science<br/>Statistics · Data · ML"] --> PI["Project I<br/>Design · Implementation · Testing<br/>4-hour examination · 10 ECTS"]
    CP --> PI
    VE["Visual Ergonomics<br/>Usability · UX"] --> PI
    DA["Digital Aesthetics<br/>Experience · Expression"] --> PI
    CC["Cyberculture<br/>Culture · Society"] --> PI
    ID["Information Design<br/>Syllabus pending"] -. Potential complement .-> PI
```

Fundamentals of Programming, Creative Programming and Project I share substantial programming, interaction and implementation skills (20 ECTS combined). Train shared skills efficiently but preserve each subject's independent scope. The previous Creative Programming p5.js/RiTa syllabus is not the active basis for that course; Project I's own FUC topics remain valid.

## 4. Source boundaries and pending verification / 资料边界

- [Creative Programming syllabus](courses/02-creative-programming/README.md): current Classes 00–07, Unity 6000.3 LTS; eight instructor PDFs and seven example archives. [Example learning index](courses/02-creative-programming/instructor-examples.md). Original materials remain private; no instructor source code is published here.
- Other seven-course study materials: [course notes](courses/) and [assessment register](assessment.md). Topics in generated notes are preparation guidance; confirm the latest syllabus and exam details where still missing.
- Information Design: course-specific FUC, materials, credits and assessment format pending.
- Mobile Programming (Programação Mobile): possible additional outstanding course. Do not assume it is exempt, registered, or required until the Academic Office confirms the graduation record and any exam registration.
- This framework does not change the existing daily study schedule or claim completed mastery.
