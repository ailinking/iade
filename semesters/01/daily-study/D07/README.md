# IADE D07 | 2026-12-02 | Week 01 review · C# and Statistics · Project I checkpoint

Adapted from delivered D07 / 已发送教程仓库改编版；闭卷题与答案分离。

Lisbon local time · 2.5 hours · Target 14/20 / 里斯本时间，目标14/20。

[Daily index / 日索引](../README.md) · [Study plan / 原计划](../../study-plan.md) · [Assessment / 考纲](../../assessment.md) · [Answers / 答案](answers.md) · [Interactive lab / 互动实验](interactive.html) (download and open locally / 下载后本地打开；GitHub Markdown 不执行 JavaScript)。

## Session A — 09:00–10:00 | Fundamentals of Programming + Fundamentals of Data Science

**Timeline / 学习步骤:** 09:00–09:05 prepare；09:05–09:15 trace；09:15–09:25 coding/OOP；09:25–09:35 descriptive statistics；09:35–09:45 variance；09:45–09:55 grade；09:55–10:00 error log.

Closed-book assessment / 闭卷周测：45min exam,15min marking. No AI, reference, or code execution before 09:45. / 不用AI、资料或运行验证。
**Q1 (3)** Predict final output, total after each iteration, explain %. / 预测输出、追踪与取余解释。
```csharp
int[] numbers={2,5,8,3,10};
int total=0;
foreach(int n in numbers){if(n%2==0)total+=n;}
Console.WriteLine(total);
```
**Q2 (4)** Implement static int FindMax(int[] values), nonempty array, no Max/LINQ/sort. Tests [3,9,2,7]→9, [-8,-2,-5]→−2, [4]→4. / 独立最大值算法。
**Q3 (3)** Animal virtual Speak prints Animal; Dog:Animal override Speak prints Dog. Animal a=new Dog(); a.Speak(); predict output, relationship and mechanism. / 多态三问。
**Q4 (4)** Synthetic website counts: Mon10 Tue12 Wed12 Thu14 Fri22. Calculate mean, median, mode, range with workings. / 手算四统计量。
**Q5 (4)** Treat as population: variance and SD; then sample variance. Show x−mean, squared deviations for each value. Formulas SS/N, sqrt(variance), SS/(n−1). / 总体与样本方差。
**Q6 (2)** Friday becomes100. How do mean and median change? Which represents a typical day? Answer 2–3 English sentences. / 异常值解释。
After exam only, open interactive.html for outlier model, and verify:
```python
import statistics as s
data=[10,12,12,14,22]
print(s.mean(data),s.median(data),s.mode(data),max(data)-min(data))
print(s.pvariance(data),s.pstdev(data),s.variance(data))
```
Use answers.md only after exam. / 考后才查看。

---

## Session B — 14:00–15:00 | Project I

**Timeline / 学习步骤:** 14:00–14:10 written；14:10–14:20 run；14:20–14:35 test/debug；14:35–14:40 break；14:40–14:50 extension；14:50–15:00 save.

Checkpoint, not new project. / 检查昨日粒子原型，不重建大型项目。
Written 6 marks: define object state, distinguish event and animation loop, why remove expired particles. Two English sentences each. / 三题每题2分。
```mermaid
flowchart TD
 A["Created / 创建: life=5"] --> B["Active / 活跃"]
 B -->|Update / 更新| B
 B -->|life=0| C["Expired / 过期"]
 C --> D["Removed / 移除"]
```
Recovery example if no working project / 未完成时恢复示例:
```javascript
let particles=[];
function setup(){createCanvas(400,300);}
function draw(){background(20);for(let p of particles){p.x+=p.vx;p.y+=p.vy;p.life--;noStroke();fill(80,180,255,p.life*2.55);circle(p.x,p.y,12);}particles=particles.filter(p=>p.life>0);fill(255);text("Objects: "+particles.length,10,20);}
function mousePressed(){particles.push({x:mouseX,y:mouseY,vx:random(-2,2),vy:random(-2,2),life:100});}
function keyPressed(){if(key==='r'||key==='R')particles=[];}
```
Uses object literals rather than classes. Unity analog: Instantiate, Update, Destroy; life -= Time.deltaTime in seconds. / 对象字面量与类不同；Unity时间单位秒。
Test actual start, click creates, position changes, expires and resets (2 each). / 真实测试。
Independent modification 4 marks: life200, rescale opacity to full range. Save sketch, written answers, test log, screenshot, reflection and backup (2 marks). / 改寿命和不透明度，保存证据。

---

## Session C — 20:00–20:30 | All courses

**Timeline / 学习步骤:** 20:00–20:05 programming/statistics；20:05–20:10 creative/project；20:10–20:15 theory；20:15–20:25 quiz；20:25–20:30 review.

Original schedule labels All 6 courses; Creative Programming included within review without extending time. / 原计划六科标签；复习补入创意编程。
Recall without notes / 闭卷回忆:
- Programming: encapsulation, inheritance, polymorphism. / 封装继承多态。
- Data Science: mean versus median under outliers. / 异常值。
- Creative Programming: setup versus draw. / 初始化与循环。
- Project I: input, state, update, output. / 四环节。
- Visual Ergonomics: proximity/similarity. / 接近相似。
- Digital Aesthetics: why more than beauty? / 不只视觉美。
- Cyberculture: how platforms shape visibility? / 平台影响可见性。
Integrated case: chronological news feed vs personalized feed. Visual ergonomics concerns grouping/readability, aesthetics concerns experience/meaning, cyberculture concerns ranking/power. / 时间序列与个性化资讯流，从三门理论角度分析。
**Final written question (4)** Explain one benefit and one risk of personalized recommendations, and one concrete Gestalt improvement (40–80 English words). / 英文论述一项优势风险及界面改进。

## Daily assessment / 每日测验

Answer independently before opening answers.md. / 先独立完成再看答案。

1. Override virtual method? / 重写虚方法？
   - A. virtual
   - B. override
   - C. private
2. Robust to outlier? / 对异常值稳健？
   - A. Mean
   - B. Median
   - C. Range
3. Repeated rendering? / 持续渲染？
   - A. setup()
   - B. mousePressed()
   - C. draw()
4. Mean of 2,4,6? / 均值？
   - A. 2
   - B. 4
   - C. 6

## End-of-day / 结束验收

Save independent code/calculations, English written response, test evidence and error log locally. Mark corresponding tasks manually only after completion. / 保存代码、手算、英文论述、运行证据与错题；完成后手动勾选对应学习任务。

Review D−1 and D−3 when within study cycle; D−7 starts D08. Recall without notes, retest incorrect questions, target 14/20; do not infer mastery from reading. / 周期内回忆前1/3天，D08起前7天；闭卷重做，未达标补弱。

Error log / 错题模板: Question → My answer → Root cause → Correction → Retest. / 原题→我的答案→原因→修正→重测。

## References and limitations / 资料与限制

[Fundamentals of Programming](../../courses/01-fundamentals-of-programming/README.md) · [Creative Programming](../../courses/02-creative-programming/README.md) · [Fundamentals of Data Science](../../courses/03-fundamentals-of-data-science/README.md) · [Digital Aesthetics](../../courses/04-digital-aesthetics/README.md) · [Cyberculture](../../courses/05-cyberculture/README.md) · [Visual Ergonomics](../../courses/06-visual-ergonomics/README.md) · [Project I](../../courses/07-project-i/README.md). Original course PDFs and private messages are not republished. Code examples are expected to run with the specified environments but not executed in this archival operation; interactive HTML is an original portable reconstruction, not an actual runtime. Historical task completion is not inferred. / 不公开原始讲义及私人消息；代码未实际运行；互动网页为移植版模拟器；不推断学习完成状态。
