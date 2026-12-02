# IADE D02 | 2026-11-27 | C# conditionals and loops · Digital Aesthetics

Reconstructed / 重建版：依据已检索 D02 教学记录和仓库原计划；完整消息不可访问，题目与代码为同主题重建。

Lisbon local time · 4.5 hours · Target 14/20 / 里斯本时间，目标14/20。

[Daily index / 日索引](../README.md) · [Study plan / 原计划](../../study-plan.md) · [Assessment / 考纲](../../assessment.md) · [Answers / 答案](answers.md) · [Interactive lab / 互动实验](interactive.html) (download and open locally / 下载后本地打开；GitHub Markdown 不执行 JavaScript)。

## Session A — 09:00–11:00 | Fundamentals of Programming

**Timeline / 学习步骤:** 09:00–09:15 recall / 回忆；09:15–09:30 Boolean / 布尔；09:30–09:45 if/else；09:45–10:00 switch；10:00–10:05 break / 休息；10:05–10:20 example / 例题；10:20–10:35 trace / 追踪；10:35–10:50 questions / 练习；10:50–11:00 review / 订正.

A conditional selects a branch according to a Boolean expression. && means both conditions, || means at least one, ! reverses a Boolean. Equality is ==, assignment is =. / 条件语句根据布尔表达式选择分支；&& 且、|| 或、! 非；== 比较，= 赋值。
```csharp
using System;
int age = 19;
bool hasID = true;
if (age >= 18 && hasID)
    Console.WriteLine("Eligible");
else
    Console.WriteLine("Not eligible");
string level = "B";
switch (level)
{
    case "A": Console.WriteLine("Excellent"); break;
    case "B": Console.WriteLine("Good"); break;
    default: Console.WriteLine("Other"); break;
}
```
Output: Eligible, Good. Test age 17 and false ID. / 输出 Eligible、Good；测试年龄17及无证件。
```mermaid
flowchart TD
 A["Input / 输入"] --> B{"age >= 18 AND ID?"}
 B -->|Yes / 是| C["Eligible / 合格"]
 B -->|No / 否| D["Not eligible / 不合格"]
```
**10 trace questions / 十道追踪题:** predict 5>3, 5==3, true&&false, true||false, !true, 8%2==0, (3>2)&&(1>2), (3>2)||(1>2), eligibility at age18 with ID, switch level C. / 预测每个结果。

---

## Session B — 14:00–15:30 | Fundamentals of Programming

**Timeline / 学习步骤:** 14:00–14:15 for/foreach；14:15–14:30 while/do while；14:30–14:45 sum / 求和；14:45–14:50 break / 休息；14:50–15:05 search / 查找；15:05–15:20 independent / 独立练习；15:20–15:30 review / 订正.

A for loop is useful when iterations are known. foreach visits elements; while tests before running, do-while tests afterwards and executes at least once. break exits the loop; continue skips the remaining current iteration. / for 适合已知次数；foreach 遍历元素；while 先判断，do-while 后判断且至少执行一次；break 退出，continue 跳过本次剩余部分。
```csharp
using System;
int sum = 0;
for (int i=1; i<=5; i++) sum += i;
Console.WriteLine(sum);
int[] values = { 4, 8, 2, 9 };
foreach (int v in values)
{
    if (v == 2) { Console.WriteLine("Found"); break; }
}
int k = 0;
while (k < 3) { Console.WriteLine(k); k++; }
do { k--; } while (k > 0);
```
Sum evolves 0→1→3→6→10→15; search stops at 2; while prints 0,1,2. / 总和逐步变化；查找到2退出；while 输出0、1、2。
**Independent practice / 独立练习:** sum even numbers 1–20; count positives in {-2,0,3,7,-1}; search for 9 and return its index or -1. Test an empty array. / 求偶数和、统计正数、查找索引，测试空数组。

---

## Session C — 20:00–21:00 | Digital Aesthetics

**Timeline / 学习步骤:** 20:00–20:10 beauty / 美；20:10–20:20 Hume；20:20–20:30 Kant；20:30–20:40 interface / 界面；20:40–20:50 essay / 论述；20:50–21:00 quiz / 测验.

Aesthetic judgment evaluates how something is experienced and valued. Subjective judgment depends on the viewer; objective or intersubjective criteria may concern composition, contrast, coherence, and shared standards. / 审美判断评价体验与价值；主观判断与观看者有关，客观或主体间标准可涉及构图、对比、一致性和共享标准。
Hume's standard of taste recognizes variation in sentiment but discusses practiced, attentive critics and standards of judgment. Kant distinguishes judgments of beauty from mere personal liking and connects them with disinterested pleasure and a claim to shared validity. Neither reduces aesthetic judgment to numerical rules. / 休谟承认品味差异，但讨论有经验、细致的评判者；康德区分美感与单纯个人喜好，强调无利害的愉悦及普遍有效性的诉求；二者都不是简单数值规则。
Compare an uncluttered gray interface and a saturated expressive interface: both may be attractive in different contexts. / 比较克制灰色界面与高饱和表达性界面，结合情境评价。
**Independent practice / 独立练习:** write two English paragraphs (50–80 words each): compare subjective/objective judgment; compare Hume and Kant using an interface. / 写两段英文比较，并给出案例与局限。

## Daily assessment / 每日测验

Answer independently before opening answers.md. / 先独立完成再看答案。

1. true && false?
   - A. true
   - B. false
2. Which runs at least once? / 哪个至少执行一次？
   - A. while
   - B. do-while
   - C. foreach
3. Sum 1+2+3+4+5?
   - A. 10
   - B. 15
   - C. 20
4. Which exits a loop? / 哪个退出循环？
   - A. continue
   - B. break
   - C. bool
5. Kant's beauty judgment is simply personal liking. / 康德认为美只是个人喜好。
   - A. True / 对
   - B. False / 错
6. Which compares equality? / 哪个判断相等？
   - A. =
   - B. ==
   - C. !=

## End-of-day / 结束验收

Save independent code/calculations, English written response, test evidence and error log locally. Mark corresponding tasks manually only after completion. / 保存代码、手算、英文论述、运行证据与错题；完成后手动勾选对应学习任务。

Review D−1 and D−3 when within study cycle; D−7 starts D08. Recall without notes, retest incorrect questions, target 14/20; do not infer mastery from reading. / 周期内回忆前1/3天，D08起前7天；闭卷重做，未达标补弱。

Error log / 错题模板: Question → My answer → Root cause → Correction → Retest. / 原题→我的答案→原因→修正→重测。

## References and limitations / 资料与限制

[Fundamentals of Programming](../../courses/01-fundamentals-of-programming/README.md) · [Digital Aesthetics](../../courses/04-digital-aesthetics/README.md). Original course PDFs and private messages are not republished. Code examples are expected to run with the specified environments but not executed in this archival operation; interactive HTML is an original portable reconstruction, not an actual runtime. Historical task completion is not inferred. / 不公开原始讲义及私人消息；代码未实际运行；互动网页为移植版模拟器；不推断学习完成状态。
