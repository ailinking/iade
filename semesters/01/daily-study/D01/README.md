# IADE D01 | 2026-11-26 | C# fundamentals · Project I setup · Cyberculture

Reconstructed / 重建版：原始消息全文不可访问；依据已检索的 D01 教学记录及仓库原计划重建。具体例题不是逐字恢复。

Lisbon local time · 4.5 hours · Target 14/20 / 里斯本时间，目标14/20。

[Daily index / 日索引](../README.md) · [Study plan / 原计划](../../study-plan.md) · [Assessment / 考纲](../../assessment.md) · [Answers / 答案](answers.md) · [Interactive lab / 互动实验](interactive.html) (download and open locally / 下载后本地打开；GitHub Markdown 不执行 JavaScript)。

## Session A — 09:00–11:00 | Fundamentals of Programming

**Timeline / 学习步骤:** 09:00–09:15 exam information / 考试资料；09:15–09:30 variables / 变量；09:30–09:45 types / 类型；09:45–10:00 constants and enum / 常量枚举；10:00–10:05 break / 休息；10:05–10:20 operators / 运算符；10:20–10:35 worked example / 例题；10:35–10:50 independent practice / 独立练习；10:50–11:00 review / 订正.

### Variables, types and algorithms / 变量、类型与算法
变量是具有名称、类型和可变化值的存储位置。C# 的 int 表示整数，double 表示浮点数，bool 表示逻辑值，string 表示文字。常量 const 不允许重新赋值；enum 为一组命名的整数常量提供类型。算法是有限、明确的操作步骤。
A variable has a name, type and changeable value. C# int represents integers, double floating-point numbers, bool logical values and string text. A const cannot be reassigned; an enum defines a type with named integral constants. An algorithm is a finite sequence of explicit steps.

| Expression / 表达式 | Result / 结果 |
|---|---|
| 7 / 2 | 3 (integer division / 整数除法) |
| 7.0 / 2 | 3.5 |
| 7 % 2 | 1 (remainder / 余数) |
| 5 > 3 | true |
| true && false | false |

### Worked example / 购物计算器
Create a Rider console application or use `dotnet new console -n Shopping`. Replace Program.cs, then run `dotnet run`. / 创建控制台项目，替换 Program.cs 后运行。
```csharp
using System;
decimal price = 12.50m;
int quantity = 3;
const decimal discount = 0.10m;
decimal subtotal = price * quantity;
decimal total = subtotal * (1 - discount);
Console.WriteLine($"{subtotal:F2} -> {total:F2}");
```
12.50 × 3 = 37.50; discount = 3.75; total = 33.75. decimal is suitable for monetary arithmetic; integer division is not. / 金额采用 decimal；不要用整数除法计算折扣。

```mermaid
flowchart LR
 A["Input / 输入"] --> B["Multiply / 乘法"] --> C["Discount / 折扣"] --> D["Output / 输出"]
```
**Independent practice / 独立练习:** Write an algorithm and C# program for 4 items at 8.50 with a 15% discount; predict 9/4, 9.0/4, 9%4; declare an enum Difficulty with Easy, Normal, Hard. / 编写购物程序、预测三个表达式并声明难度枚举。

---

## Session B — 14:00–15:30 | Project I

**Timeline / 学习步骤:** 14:00–14:15 exam requirements / 考试要求；14:15–14:30 Unity / 环境；14:30–14:45 Rider / C#；14:45–14:50 break / 休息；14:50–15:05 p5.js；15:05–15:20 verification / 验证；15:20–15:30 log and backup / 日志.

Project I is a four-hour written and practical exam; the brief is distributed on exam day. Exact tools and grading weights are not assumed. / Project I 为四小时笔试和实操，考试当天提供 brief；具体工具和权重不作假设。
Verify the installed Unity and C# editor by creating a 2D project and a script with Debug.Log("Ready") in Start(). Enter Play Mode and inspect Console. / 在 Unity 新建2D项目，脚本 Start() 中输出 Ready 并进入 Play Mode 检查控制台。
Open [p5.js Web Editor](https://editor.p5js.org/), paste and run:
```javascript
function setup() {
  createCanvas(400, 400);
  describe("A gray canvas with a circle that follows the mouse.");
}
function draw() {
  background(220);
  circle(mouseX, mouseY, 40);
}
```
setup runs once, draw repeatedly renders the current mouse position. Drawing background first clears previous frames. / setup 初始化一次，draw 不断绘制当前位置；先清背景避免残影。
**Independent practice / 独立练习:** Change circle diameter to 80 and background to dark gray, predict the result, run both environments, record tool versions, errors, project tree and a backup. / 修改圆直径及背景，预测后运行，记录版本、错误、目录及备份。

---

## Session C — 20:00–21:00 | Cyberculture

**Timeline / 学习步骤:** 20:00–20:10 historical reading / 阅读；20:10–20:20 cybernetics / 控制论；20:20–20:30 feedback / 反馈；20:30–20:40 case / 案例；20:40–20:50 recall / 回忆；20:50–21:00 quiz / 测验.

Historical reading / 历史阅读：Vicente & Amaral, Cyberculture (2020), PDF pp. 3–5 (prior course-material audit; original not re-opened during archival). Focus on Wiener, Gibson and Haraway. / 阅读控制论、赛博空间、赛博格概念。
Cybernetics studies communication and control in animals and machines. Wiener emphasized feedback: a system measures an output and uses it to adjust its behavior. Negative feedback counteracts deviations; positive feedback amplifies changes. / 控制论研究动物与机器中的通信和控制；负反馈抵消偏差，正反馈放大变化。
Cyberspace describes digitally mediated spaces of interaction; Gibson popularized the term. A cyborg combines organic and technological elements; Haraway uses it as a critical figure questioning boundaries. Cyberculture concerns cultural practices emerging around digital networks, not merely technology. / 赛博空间指数字媒介交互空间；赛博格结合有机体和技术，Haraway 用它批判传统边界；网络文化涉及数字网络周围的社会文化实践。
```mermaid
flowchart LR
 A["Goal / 目标"] --> B["Controller / 控制器"] --> C["System / 系统"] --> D["Output / 输出"]
 D --> E["Measurement / 测量"] --> B
```
Example: thermostat compares measured temperature with a target and changes heating. / 恒温器比较实测温度和目标，再调整加热。
**Independent practice / 独立练习:** Define cybernetics, feedback, cyberspace, cyborg and cyberculture in English, then explain a thermostat or recommendation feedback loop in 60–100 words. / 闭卷写五个英文定义与反馈案例。

## Daily assessment / 每日测验

Answer independently before opening answers.md. / 先独立完成再看答案。

1. What type represents true/false? / 哪个类型表示真假？
   - A. int
   - B. bool
   - C. string
2. 7 / 2 in C#? / C# 整数除法结果？
   - A. 3
   - B. 3.5
   - C. 4
3. Which cannot be reassigned? / 哪个不能重新赋值？
   - A. const
   - B. int
   - C. var
4. Which function normally runs once? / 哪个通常运行一次？
   - A. draw()
   - B. setup()
   - C. mousePressed()
5. Which changes the next action using output? / 哪个通过输出改变下一步？
   - A. feedback / 反馈
   - B. enum / 枚举
   - C. syntax / 语法
6. Which describes cyberspace? / 哪个描述赛博空间？
   - A. A CPU / 处理器
   - B. Digitally mediated interaction / 数字媒介交互
   - C. An integer / 整数

## End-of-day / 结束验收

Save independent code/calculations, English written response, test evidence and error log locally. Mark corresponding tasks manually only after completion. / 保存代码、手算、英文论述、运行证据与错题；完成后手动勾选对应学习任务。

Review D−1 and D−3 when within study cycle; D−7 starts D08. Recall without notes, retest incorrect questions, target 14/20; do not infer mastery from reading. / 周期内回忆前1/3天，D08起前7天；闭卷重做，未达标补弱。

Error log / 错题模板: Question → My answer → Root cause → Correction → Retest. / 原题→我的答案→原因→修正→重测。

## References and limitations / 资料与限制

[Fundamentals of Programming](../../courses/01-fundamentals-of-programming/README.md) · [Cyberculture](../../courses/05-cyberculture/README.md) · [Project I](../../courses/07-project-i/README.md). Original course PDFs and private messages are not republished. Code examples are expected to run with the specified environments but not executed in this archival operation; interactive HTML is an original portable reconstruction, not an actual runtime. Historical task completion is not inferred. / 不公开原始讲义及私人消息；代码未实际运行；互动网页为移植版模拟器；不推断学习完成状态。
