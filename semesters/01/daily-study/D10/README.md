# IADE D10 | 2026-12-05 | Probability, Transformations & Usability

2026-12-05 · Europe/Lisbon · 270 minutes · Target 14/20 / 目标14分。Adapted from the delivered D10 lesson / 根据当日已发送教程归档。 Original supplementary teaching, synthetic examples and practice, not official exam questions. / 原创补充教学、自拟数据与练习，非官方试题。 Schedule follows the delivered lesson; task details and original lecture files were not independently reverified during archival. / 沿用已发送的时间表，归档时未重新核验任务细节或原始讲义。

[HTML lesson](../web/D10.html) · [Interactive lab](interactive.html) (download and open locally / 下载后本地打开；GitHub Markdown does not execute JavaScript / 不执行JS)

## Session A — 09:00–11:00 | Fundamentals of Data Science

Objectives / 目标：独立解释概率、随机变量、二项与正态分布、抽样误差和CLT，完成四道计算题。 Explain probability, random variables, binomial and normal distributions, sampling error and CLT, and independently solve four calculations.

Timeline / 时间：09:00–09:15 概率 Probability；09:15–09:30 随机变量 Random variables；09:30–09:45 二项 Binomial；09:45–10:00 例题与实验 Worked example and lab；10:00–10:10 休息 Break；10:10–10:25 正态 Normal；10:25–10:40 抽样与CLT Sampling and CLT；10:40–10:55 独立练习 Independent work；10:55–11:00 回忆保存 Recall and save.

### Probability / 概率

概率描述不确定性，不保证单次结果。假设独立部署失败率为10%，不是每10次必失败一次，而是长期频率趋近10%。 Probability describes uncertainty, not individual guarantees. A 10% independent deployment failure probability implies a long-run frequency approaching 10%, not exactly one failure in each ten trials.

规则 / Rules: 0 ≤ P(A) ≤ 1; P(Ω)=1; P(Aᶜ)=1−P(A); independent events / 独立事件 P(A∩B)=P(A)P(B); union / 并集 P(A∪B)=P(A)+P(B)−P(A∩B). 独立不是互斥：独立指一个事件不改变另一个的概率；互斥指不能同时发生。 Independence means one event does not change the probability of another; mutual exclusivity means they cannot occur together.

### Random variables and expectation / 随机变量与期望

随机变量将实验结果映射为数值。两次公平抛硬币，X为正面次数：四种等概率结果映射为三个数值。 A random variable maps outcomes to numbers. For two independent fair tosses, X counts heads: four equally likely outcomes map to three values.

**Diagram / 示意：** Start / 开始 → HH, HT, TH, TT (each / 各 1/4) → X = 2, 1, 1, 0

Probability mass / 概率质量：P(X=0)=0.25, P(X=1)=0.50, P(X=2)=0.25. E(X)=ΣxP(X=x)=0×0.25+1×0.50+2×0.25=1. 期望是理论长期平均，不一定是单次可能结果。 Expectation is a theoretical long-run average, not necessarily a possible individual outcome. Continuous variables use density integrated over an interval, not point masses. / 连续变量通过区间密度积分求概率。

### Binomial distribution / 二项分布

固定n次、两类结果、概率p恒定、试验独立时，成功次数 X~B(n,p)。 The binomial model counts successes in a fixed number of independent two-outcome trials with constant p. P(X=k)=C(n,k)p^k(1−p)^(n−k); E(X)=np; Var(X)=np(1−p). C(n,k)=n!/[k!(n−k)!] counts which trials succeed. / 组合数表示选择哪些试验成功。

Worked example / 例题：五次独立部署，每次成功率0.8，恰好四次成功。 Five independent deployments with success probability 0.8; find exactly four successes. Step 1 / 第一步 n=5,p=0.8,k=4. Step 2 / 第二步 C(5,4)=5. Step 3 / 第三步 5×0.8^4×0.2=5×0.4096×0.2=0.4096=40.96%. Mean / 期望=4; variance / 方差=0.8. At least four / 至少四次=0.4096+0.32768=0.73728. Do not confuse exactly and at least. / 不混淆恰好与至少。

```python
from math import comb, sqrt
n,p=5,0.8
pmf=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
print(pmf[4],sum(pmf[4:]),n*p,n*p*(1-p))
print(sum(pmf)) # approximately 1
print((130-100)/15,20/sqrt(25))
```

Run with Python 3 after hand calculation; expected 0.4096, 0.73728, 4, 0.8, total ≈1, z=2 and SE=4. / 手算后运行Python 3核验；浮点误差正常。 Lab: change p to .2,.5,.8 while holding n fixed; compare shape and centre. / 实验：固定n调整p并比较分布。

### Normal distribution and z-score / 正态与标准分数

正态分布连续且对称，可描述某些测量误差，但不能假定任意数据服从正态。均值μ决定中心，标准差σ决定宽度，记为 N(μ,σ²)。 A normal distribution is continuous and symmetric; it can model some measurement errors but not every dataset. Mean μ controls centre and SD σ controls width. z=(x−μ)/σ. For μ=100,σ=15,x=130: z=2, two SD above mean / 高于均值两个标准差。

Normal empirical rule / 正态经验法则：μ±σ ≈68.27%; μ±2σ≈95.45%; μ±3σ≈99.73%. Only for normal or approximately normal data. / 仅适用于正态或近似正态。 Lab: adjust μ,σ,x and predict z before checking. / 调节参数前先预测z。

### Sampling and CLT / 抽样与中心极限定理

**Diagram / 示意：** Population / 总体 → Sampling / 抽样 → Sample / 样本 → Statistic / 统计量 → Inference / 推断

总体为完整研究对象，样本为选出的部分；parameter 为总体特征，statistic 为样本计算值。 Population is the full group; sample is a subset; a parameter describes the population and a statistic is calculated from a sample. Sampling error is random variation from finite samples; sampling bias is systematic error from the selection method. / 抽样误差是随机波动，偏差是系统性误差。

Simple random sampling / 简单随机：每个指定大小的样本等概率。 Every possible sample of the specified size is equally likely. Stratified / 分层：先按年级等特征分层再抽样。 Divide into meaningful strata and sample within each. Convenience / 便利：只调查容易接触的人，易有选择偏差。 Select accessible people, risking selection bias. 大样本不自动消除偏差。 Larger samples do not automatically remove bias.

独立同分布且有限方差等条件下，标准化样本均值的分布随n增加趋近正态。 Under suitable conditions including iid observations and finite variance, the standardized sample mean approaches normality as n grows. SE=σ/√n (independent draws / 独立抽样). σ=20,n=25→4; n=100→2. Quadrupling n halves SE. / 样本量四倍使标准误差减半。 Do not confuse population SD with variability of sample means. / 不混淆总体标准差与样本均值波动。

### Independent exercises / 独立练习 (8 points / 分)

A1 (3): Five independent trials, p=.6; calculate exactly three successes. / 5次独立试验，成功概率.6，求恰好3次成功。 A2 (1): calculate expectation. / 求期望。 A3 (2): μ=50,σ=10,x=65; find z. / 求标准分数。 A4 (2): σ=24,n=36; find SE. / 求标准误差。 Save workings in D10-probability.md / 保存手算过程。

## Session B — 14:00–15:30 | Creative Programming

Objectives / 目标：预测变换顺序、使用push/pop、实现双关节动画并独立扩展。 Predict transformation order, use push/pop and implement and extend an articulated animation.

Timeline / 时间：14:00–14:15 变换顺序 Transformation order；14:15–14:30 局部全局坐标 Local/world coordinates；14:30–14:45 层级 Hierarchy；14:45–14:55 休息 Break；14:55–15:10 机械臂 Worked example；15:10–15:25 独立编程 Independent coding；15:25–15:30 测试保存 Test and save.

### Transformation order / 变换顺序

```javascript
// A
translate(100, 0);
rotate(PI / 2);
rect(0, 0, 40, 20);
// B (run separately)
rotate(PI / 2);
translate(100, 0);
rect(0, 0, 40, 20);
```

两段需在独立绘图状态执行。A的局部原点为(100,0)，B的局部原点为(0,100)，因为平移沿当前坐标轴，p5.js默认Y向下，正旋转为顺时针。 Run snippets in separate drawing states. A puts the local origin at (100,0), B at (0,100), because translation follows the current axes. Default p5.js y points down and positive rotation appears clockwise. Transformation order generally is noncommutative. / 变换通常不可交换。

**Diagram / 示意：** World / 世界 → Base / 底座 → Joint 1 / 关节一 → Joint 2 / 关节二

父节点旋转时子节点跟随，但子节点仍可独立旋转。 push() 保存当前绘图状态，pop() 恢复状态，包括变换和绘图样式。 A child inherits parent transformations while retaining its own local transformation. push() saves the drawing state and pop() restores it, including transformations and relevant styles. Lab: switch TR/RT, vary angle and distance, predict origin. / 实验：交换顺序、调整角度和距离，预测原点。

### Worked example / 双关节机械臂

Open https://editor.p5js.org/ and paste into sketch.js, run, focus canvas, press A/D and J/L. / 打开p5.js编辑器粘贴以下代码，运行并让画布获得焦点；A/D与J/L控制关节。

```javascript
let angle1=-0.5;
let angle2=0.8;
function setup(){
  createCanvas(400,400);
  strokeWeight(12);
  strokeCap(ROUND);
}
function draw(){
  background(235);
  push();
  translate(200,220);
  noStroke(); fill(50); circle(0,0,30);
  rotate(angle1);
  stroke(50,110,210); line(0,0,100,0);
  translate(100,0);
  noStroke(); fill(50); circle(0,0,22);
  rotate(angle2);
  stroke(20,160,110); line(0,0,75,0);
  translate(75,0);
  noStroke(); fill(220,100,40); circle(0,0,18);
  pop();
  noStroke(); fill(30); textSize(14);
  text("A/D: joint 1",15,25);
  text("J/L: joint 2",15,45);
  if(keyIsDown(65)) angle1-=0.03;
  if(keyIsDown(68)) angle1+=0.03;
  if(keyIsDown(74)) angle2-=0.03;
  if(keyIsDown(76)) angle2+=0.03;
}
```

Expected / 预期：第一关节带动两段，第二关节仅改变第二段相对方向，文字不旋转。 First joint moves both segments, second changes the second segment relative to the first, text stays fixed. Angles are radians in code; key increments are per frame (frame-rate dependent). / 代码角度为弧度，每帧增量依赖帧率。

Geometry / 几何：x1=L1cosθ1, y1=L1sinθ1; x2=x1+L2cos(θ1+θ2), y2=y1+L2sin(θ1+θ2). The second world angle is the sum of local rotations. / 第二段全局角为两局部角之和。 Try joint1=30°, joint2=45°; predict the global angle and verify in the lab. / 实验预测全局角。 Applies to skeletal animation, robotics and game hierarchies. / 可用于骨骼动画、机器人与游戏层级。

Debug / 调试：未连接关节→检查是否平移到前段末端；旋转过快→检查角度单位及帧率；文字随臂旋转→检查pop()。 Disconnected joint: translate to previous endpoint; wrong speed: check angle units and frame rate; rotating text: restore state with pop().

### Independent exercise / 独立练习 (6 points / 分)

B1 (2): add a third segment of length 40. / 增加长度40的第三段。 B2 (2): independently control its angle with U/O. / U/O独立控制。 B3 (2): display all three angles in stationary text outside the transformation hierarchy. / 在层级外固定显示三个角度。 Test in p5.js; save D10-robot-arm.js. / 实际测试并保存。

## Session C — 20:00–21:00 | Visual Ergonomics

Objectives / 目标：区分可用性三维度与美感，应用菲茨定律、人因与反馈，提出可验证的界面假设。 Distinguish the three usability dimensions from aesthetics; apply Fitts's Law, human factors and feedback to formulate testable design hypotheses.

Timeline / 时间：20:00–20:10 定义 Definition；20:10–20:20 人因认知 Human factors；20:20–20:30 菲茨定律 Fitts's Law；20:30–20:40 案例 Case；20:40–20:50 独立论述 Independent writing；20:50–21:00 测验复习 Quiz and review.

### Usability and human factors / 可用性与人因

可用性关注特定用户在特定情境中有效、高效、满意地实现目标。 Usability concerns effectiveness, efficiency and satisfaction for specified users and goals in a context. Effectiveness / 有效性：正确重启目标服务器 / successful correct restart. Efficiency / 效率：时间、步骤及资源 / time, steps and resources. Satisfaction / 满意度：用户主观感受 / subjective experience. 美感可能改善满意度，但无法替代测试。 Aesthetics may contribute to satisfaction but cannot replace testing.

人因使系统适应人的感知、身体和认知限制，包括有限注意力与工作记忆、视觉能力差异、疲劳和运动精度。 Human factors adapts systems to perceptual, physical and cognitive limitations, including finite attention and working memory, perceptual differences, fatigue and pointing precision. Recognition vs recall / 识别与回忆：可见明确的Restart标签降低记忆命令的负担，但熟练用户可能更喜欢命令行。 Visible labels support recognition rather than recalling hidden commands; expert users may still be faster with CLI.

反馈应及时明确，例如重启后显示状态变化，而非无响应；危险操作须防错并尽可能支持恢复。 Feedback should show the state change promptly; destructive actions need error prevention and recovery where possible.

### Fitts's Law / 菲茨定律

MT=a+b log₂(1+D/W). D是移动距离，W为移动方向有效目标宽度，a,b需实验估计。 D is movement distance, W effective target width along the motion direction, a and b empirically fitted. ID=log₂(1+D/W) measures pointing difficulty. Example / 例：D=220,W=24→ID≈3.35 bits; illustrative a=100ms,b=150ms/bit gives MT≈602ms. These are assumed coefficients, not measured data. / 假设参数非实测。 Doubling width at fixed distance reduces ID; the law does not measure comprehension or entire usability. / 固定距离增大宽度可降低难度，但不能证明整体可用性。

**Diagram / 示意：** Pointer / 指针 ● ───── D / 距离 ───── [Target / 目标, W / 宽度]

### Worked case / VPS界面案例

**Diagram / 示意：** Design A / 方案A: Server 01 · Running / 运行中 · [Stop / 停止] [Restart / 重启] [Delete / 删除] (small, adjacent / 小而相邻)

**Diagram / 示意：** Design B / 方案B: Server 01 · Running / 运行中 → [Large Restart server / 大重启按钮] → [Stop server / 停止] → separate danger zone / 独立危险区 [Delete / 删除]

B明确标签、增大主操作、隔离危险操作，可能减少误触，但不保证对所有用户更好。 B may reduce accidental actions through clear labels, larger targets and separated destructive actions, but superiority is not guaranteed. Test ten users on both versions, measure success, time, errors, satisfaction; control device and task difficulty, counterbalance order to limit learning effects. / 两版本测试10人，记录成功率、时间、错误、满意度，控制设备和任务难度并平衡顺序。 Small samples help diagnose issues but do not precisely estimate population rates. / 小样本发现问题但无法精确推断总体。

### Independent written exercise / 独立论述 (6 points / 分)

Write 100–150 English words comparing A/B, explaining the three usability dimensions, applying Fitts's Law and proposing empirical validation. / 用100–150英文词比较方案，说明三维度、应用菲茨定律、提出验证方法。 Save D10-usability.md. / 保存论述。

## Daily assessment / 每日测验

Original practice; answer before opening key. / 自拟练习，先答后看答案。

1. Which binomial condition is required? / 二项分布必要条件？
   - A. Changing probability / 概率变化
   - B. Independent trials, constant p / 独立且p恒定
   - C. Continuous outcomes / 连续结果
2. E(X) for B(10,.3)? / 求期望
   - A. 0.3
   - B. 3
   - C. 7
   - D. 10
3. Larger samples automatically remove bias? / 大样本自动消除偏差？
   - A. True / 正确
   - B. False / 错误
4. If n quadruples, SE? / 样本量四倍时标准误差？
   - A. Doubles / 加倍
   - B. Halves / 减半
   - C. Unchanged / 不变
5. Are translate and rotate generally interchangeable? / 平移与旋转通常可交换？
   - A. Yes / 是
   - B. No / 否
6. Joint local angles 30° and 45°; second global angle? / 第二段全局角？
   - A. 15°
   - B. 45°
   - C. 75°
   - D. 90°
7. Which reduces Fitts pointing difficulty? / 哪个降低操作难度？
   - A. Increase distance / 增大距离
   - B. Reduce width / 缩小宽度
   - C. Increase width / 增大宽度
8. Which directly evaluates effectiveness? / 哪个直接衡量有效性？
   - A. Task completion rate / 成功率
   - B. Colour preference / 颜色偏好
   - C. Screen resolution / 分辨率

### Spaced repetition / 间隔复习

Suggested, not verified mastery / 建议复习，非已掌握证明：D09 (1 day): why sample variance uses n−1? / 为什么样本方差分母为n−1？ D07 (3 days): class vs object? / 类和对象区别？ D03 (7 days): variable vs constant? / 变量常量区别？ Recall without notes, explain in English, check against prior materials. / 闭卷英文复述后核验。

New programming syllabus topics (RGBA/grayscale, scope/access, Resources/build, persistent storage, testing) remain to be covered in scheduled programming/review sessions; no extra session today. / 新编程考纲主题留待原定编程及复习时段，不额外增加时段。

### End-of-day acceptance / 结束验收

Save D10-probability.md (workings / 手算), D10-robot-arm.js (three joints / 三关节), D10-usability.md (English analysis / 英文论述), D10-error-log.md (actual scores and mistakes / 真实成绩与错题). Explain concepts, independently compute, test code, write analysis and complete quiz. / 独立计算、运行、论述及测验后再手动完成对应任务。 No automatic task sync or cross-day progress persistence. / 无自动任务同步或跨日进度保存。

Error log / 错题模板: Question / 题目 → My answer / 我的答案 → Cause / 错因 → Correct principle / 正确原理 → Retry result / 重做结果. Submit actual work to tutor for open-ended marking. / 开放题提交导师批改。

### References and limitations / 资料与限制

Repository assessment register cites Data Science Fundamentals FUC syllabus pp.2–3, assessment p.5; Programação Criativa FUC syllabus p.3, assessment pp.6–8; Visual Human Factors FUC syllabus pp.3–4, assessment p.7. These are page pointers from the repository register, not direct verification of original files in this archival operation. / 页码来自仓库资料登记，非本次直接阅读原件。 Read Data Science course note §3 (probability/inference), Creative Programming §3 (transforms), Visual Ergonomics §§1,3–4 (human factors, usability, testing). / 阅读仓库对应章节。 No claims of actual exam format, completion or mastery. / 不推断实际考试形式或掌握程度。 p5.js code not executed in real runtime; HTML lab is a mathematical simulation. / 未运行真实p5.js；互动为数学模拟。

[Assessment / 考核](../../assessment.md) · [Study plan / 计划](../../study-plan.md) · [Data Science](../../courses/03-fundamentals-of-data-science/README.md) · [Creative Programming](../../courses/02-creative-programming/README.md) · [Visual Ergonomics](../../courses/06-visual-ergonomics/README.md) · [OpenStax Introductory Statistics](https://openstax.org/details/books/introductory-statistics-2e) · [p5.js reference](https://p5js.org/reference/) · [p5.js coordinates and transformations](https://p5js.org/tutorials/coordinates-and-transformations/) · [NN/g Usability 101](https://www.nngroup.com/articles/usability-101-introduction-to-usability/) · [Fitts's Law](https://lawsofux.com/fittss-law/)

## Answer key / 答案与评分

<details><summary>Reveal after independent work / 独立完成后展开</summary>

### A — Data Science (8)

A1: C(5,3)=10; 10×.6³×.4²=.3456=34.56%. Combination, expression, result each 1. / 组合数、表达式、结果各1分。 A2: np=3 (1). A3: (65−50)/10=1.5 (formula/result 1 each / 各1分). A4: 24/√36=4 (formula/result 1 each / 各1分).

### B — Creative Programming (6)

Add angle3 at top, draw third segment after translate(75,0) inside push/pop; add stationary text and keys after pop. / 顶部声明angle3，在第二段末端且pop前绘制第三段，在pop后显示文字及键盘控制。

```javascript
// Top / 顶部
let angle3=0;
// After translate(75,0), before pop() / pop前
rotate(angle3);
stroke(220,100,40);
line(0,0,40,0);
// After pop() / pop后
noStroke(); fill(30);
text(`Angles: ${degrees(angle1).toFixed(1)}, ${degrees(angle2).toFixed(1)}, ${degrees(angle3).toFixed(1)}`,15,75);
if(keyIsDown(85)) angle3-=0.03;
if(keyIsDown(79)) angle3+=0.03;
```

Geometry and connection 2; independent control 2; fixed text 2. / 正确长度连接2、独立控制2、固定文字2。

### C — Visual Ergonomics (6)

Model answer / 英文参考：Usability concerns effectiveness, efficiency and satisfaction within a specific context of use. Design A places small restart, stop and delete controls close together, which may increase accidental selections. Design B separates destructive actions and provides a larger, clearly labelled restart button. According to Fitts's Law, increasing target width while maintaining the same movement distance generally reduces pointing difficulty. Clear labels may also reduce cognitive demands by supporting recognition rather than recall. However, these design principles do not prove that Design B is superior for every user. A controlled usability test should compare task completion rates, completion times, error rates and satisfaction across both designs. Interface order should be counterbalanced to reduce learning effects.

中文参考：可用性涉及特定情境的有效性、效率和满意度。A小按钮相邻可能误触；B分离危险操作、增大并标明重启按钮。固定距离增大宽度可降低指向难度，明确标签有助于识别。理论不证明B总是更好，应控制测试条件并平衡顺序，比较成功率、时间、错误和满意度。 Concepts 2, application 2, critical validation 2. / 概念2、应用2、验证2。

### Objective quiz / 客观题

1. B — Independent Bernoulli trials have constant p. / 独立伯努利试验概率恒定。

2. B — np=10×.3=3.

3. B — Random error is not systematic bias. / 随机误差不等于系统偏差。

4. B — SE=σ/√n.

5. B — The transformations generally do not commute. / 通常不满足交换律。

6. C — 30+45=75°.

7. C — Larger W reduces log₂(1+D/W). / 增大宽度降低难度。

8. A — Effectiveness measures goal achievement. / 有效性衡量目标达成。

Quiz score = correct × 2.5 / 测验分=正确数×2.5; separate from practical A+B+C (20). Target 14/20 for each; quiz requires at least 6/8. / 两者独立计分，目标14分，测验至少6题。 If below target, revisit probability assumptions, transformation order, or usability distinctions based on errors. / 按错因补弱。

</details>
