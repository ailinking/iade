# IADE D14 | 2026-12-09 | Week 02 assessment · Statistics, p5.js & Project I

[HTML lesson](../web/D14.html) · [Interactive lab](interactive.html) (download and open locally / 下载后本地打开，GitHub Markdown不执行JS)

2026-12-09 · Europe/Lisbon · 150 min · Target 14/20 / 目标14分。 Adapted from the delivered D14 tutorial and checked against the repository study plan. / 根据已发送教程改编，并核对仓库原计划。 Project I timing corrected to 20 minutes written + 40 minutes practical, including break. / 下午修正为20分钟书面＋40分钟实操（含休息）。 Original mock questions, not official exams. / 自拟非真题。不推断实际完成或成绩。 No actual completion or grades inferred.

## Session A — 09:00–10:00 | Fundamentals of Data Science + Creative Programming

学习目标：独立计算描述统计、回归预测和残差，解释时间序列；准确追踪代码和坐标变换，独立实现边界反弹和暂停。 Learning objectives: compute descriptive statistics, regression predictions and residuals; interpret time series; trace code and coordinate transformations; independently implement bouncing and pausing.

时间 / Timeline: 09:00–09:05 准备 Preparation；09:05–09:15 描述统计 Descriptive statistics；09:15–09:25 回归与时间序列 Regression/time series；09:25–09:35 代码追踪 Code tracing；09:35–09:45 独立编程 Independent coding；09:45–09:55 评分与核验 Marking and verification；09:55–10:00 错题 Error log. 前45分钟不要使用AI、资料、运行代码或查看答案。 First 45 minutes: no AI, references, code execution or answer key. Open labs only after completing the test. / 考完再展开实验。

### Part A — Fundamentals of Data Science (10 points / 分)

### Q1. Descriptive statistics / 描述统计 (4)

自拟网站五日访问量 / Synthetic website daily visits:

| Day / 日期 | Mon | Tue | Wed | Thu | Fri |
|---|---:|---:|---:|---:|---:|
| Visits / 访问 | 4 | 6 | 8 | 10 | 12 |

计算均值、中位数、总体方差、样本方差，写出中间步骤，每项1分。 Calculate mean, median, population variance and sample variance; show workings, one point each.

### Q2. Linear regression / 线性回归 (3)

已知 ŷ=2x+3，x=5，实际y=15，求预测值、残差，并用英文解释斜率2的含义，各1分。 Given ŷ=2x+3, x=5 and observed y=15, calculate the predicted value and residual and explain slope 2 in English. One point each.

### Q3. Time series / 时间序列 (3)

| Time / 时间 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Observed / 自拟观测 | 80 | 120 | 100 | 140 | 120 | 160 |

描述趋势和季节性；计算前三期移动平均；解释居中移动平均为何可能造成预测泄漏。 Describe trend and seasonal pattern; calculate the average of the first three observations; explain why a centered moving average may introduce forecasting leakage. Each 1 point / 各1分。

### Part B — Creative Programming (10 points / 分)

### Q4. Code tracing / 代码追踪 (3)

```javascript
let x = 20;
let speed = 5;
function setup() { createCanvas(200, 100); }
function draw() {
  background(220);
  x += speed;
  circle(x, 50, 20);
  if (x >= 35) { speed = -speed; }
}
```

不运行代码，写出前四帧结束的x和speed，再解释为何不能保证圆始终在画布内。 Without executing, write x and speed after frames 1–4, then explain why the circle is not guaranteed to stay inside the canvas.

| Frame / 帧 | x | speed |
|---|---|---|
| 1 | ? | ? |
| 2 | ? | ? |
| 3 | ? | ? |
| 4 | ? | ? |

### Q5. Coordinate transformation / 坐标变换 (3)

```javascript
push();
translate(100, 100);
rotate(PI / 2);
rect(20, 0, 40, 20);
pop();
circle(50, 50, 20);
```

示意 / Diagram: screen origin / 屏幕原点 (0,0) → translate / 平移 → local origin / 局部原点 (100,100). X points right / X向右；Y points down / Y向下。

局部原点在哪？局部点(20,0)变换后的全局坐标？pop对随后圆形位置有何影响？ Where is the local origin? Where does local point (20,0) end up? Explain whether pop() changes the following circle's position. One point each / 各1分。

### Q6. Independent coding / 独立编程 (4)

独立编写400×300画布、水平移动圆、左右反弹、点击暂停恢复。 Build a 400×300 p5.js canvas with a circle moving horizontally, bouncing at both horizontal boundaries, and a mouse-click pause/resume toggle. Save D14-weekly-test.js / 保存代码。

### Post-test experiments / 考后实验

09:45后使用互动实验：把第五个观测从12提高至40，比较均值、中位数、总体与样本方差。 After 09:45 use the variance lab: increase fifth observation from 12 to 40 and compare mean, median and both variances. 静态等价：手算两组数据，用SS=Σ(x−mean)²再分别除以N或n−1。 Static equivalent: compute both datasets manually; divide SS by N or n−1.

坐标实验：调节平移与角度，观察标记点和不受影响的圆。 Transformation lab: adjust translation and angle, observe the marked point and unaffected circle. 静态等价：预测(100,100,90°)及(100,100,0°)两组坐标。 Static equivalent: predict the marked point for these two settings before checking.

## Session B — 14:00–15:00 | Project I

学习目标：书面解释交互系统架构，在限时内实现或修复功能，记录真实测试证据。 Explain interactive-system architecture in writing, implement or repair features within the time limit, and record actual test evidence.

时间 / Timeline: 14:00–14:10 系统架构 Architecture；14:10–14:20 书面设计 Written design；14:20–14:35 独立实现 Implementation；14:35–14:40 休息 Break；14:40–14:50 交互、修复和测试 Interaction, repair and testing；14:50–15:00 验收保存 Acceptance/save.

### Interactive Object Controller / 交互对象控制器

原创检查点，不代表正式考试题。仓库考核登记记载四小时笔试及实操，工具、权重与预提交要求仍未知。 Original checkpoint, not a confirmed exam question. The repository assessment register records a four-hour written/practical exam; exact tools, weighting and pre-submission requirements are unresolved.

示意 / Diagram: Input / 输入 → State / 状态 → Update / 更新 → Output / 输出；Update modifies State again / 更新反馈到状态，下一帧再次读取。

输入是鼠标点击或键盘等事件；状态保存位置、速度、暂停标志；更新改变状态并检查边界；输出绘制对象与状态。运行和暂停是两个由输入切换的状态，暂停时可继续绘制但不移动。 Input is an event such as a mouse click or key press. State stores position, velocity and pause flag. Update changes state and checks boundaries. Output draws the object and status. Running and Paused are states controlled by input; rendering may continue without moving the object.

书面题：用4–6句英文解释输入、状态、更新及渲染。 Written task: in 4–6 English sentences explain how the program receives input, stores state, updates position and renders output.

实操：p5.js 或 Unity/C# 二选一实现移动对象、边界反弹、点击暂停恢复、R重置及状态显示，先独立完成再看参考。 Practical task: choose either stack, implement one moving object, boundary bounce, click pause/resume, R reset and visible current state. Do not copy the post-test reference before attempting it.

| Requirement / 要求 | Points / 分 |
|---|---:|
| Written input/state/update/output / 书面解释 | 4 |
| Movable object / 移动对象 | 3 |
| Boundary bounce / 反弹 | 3 |
| Click pause / 点击暂停 | 3 |
| R reset / 重置 | 2 |
| Visible state / 状态显示 | 2 |
| Actual test records / 三项实测 | 3 |
| Total / 总计 | 20 |

| Test / 测试 | Expected / 预期 | Actual / 实际 |
|---|---|---|
| Boundary / 边界 | Bounce / 反弹 | Pending / 待测 |
| Pause / 暂停 | Position unchanged / 位置不变 | Pending / 待测 |
| Reset / 重置 | Initial state restored / 恢复初始状态 | Pending / 待测 |

考后实验：单步、暂停后再单步、恢复与重置，核验状态。 Post-test lab: step, pause, step again, resume and reset. 静态等价：x=40,v=15,r=12,width=300，单步两次，暂停单步，恢复单步，写出每次状态。 Static equivalent: start with these values, step twice, pause and step, resume and step; record every state.

保存源代码、实际测试证据、运行截图及英文说明。 Save source, actual test evidence, screenshot and English explanation.

## Session C — 20:00–20:30 | All 7 courses

目标：闭卷跨七科回忆，定位失分并形成下一周补弱计划。 Objectives: recall all seven courses closed-book, identify errors and prepare targeted review.

时间 / Timeline: 20:00–20:05 Programming + Data Science；20:05–20:10 Creative Programming + Project I；20:10–20:15 theory / 理论三科；20:15–20:25 quiz / 测验；20:25–20:30 correction / 订正。

示意 / Diagram: Digital system / 数字系统 ← Programming (logic / 逻辑), Data Science (evidence / 数据), Creative Programming (interaction / 交互), Project I (integration / 综合), Visual Ergonomics (usability / 可用性), Digital Aesthetics (experience / 体验), Cyberculture (culture and power / 文化与权力).

以个性化推荐、互动图形和统计分析新闻网站为例，从七科分别解释系统。 Consider a news website with personalized recommendations, interactive graphics and statistical analysis. Each course examines a different aspect of the same system. 每题先中文解释再两句英文。 Explain each concept in Chinese first, then formulate two English sentences.

| Course / 课程 | Recall / 回忆 |
|---|---|
| Fundamentals of Programming | 封装与多态有什么区别？ What distinguishes encapsulation from polymorphism? |
| Fundamentals of Data Science | 为什么相关性不等于因果？ Why does correlation not imply causation? |
| Creative Programming | setup()与draw()区别？ How do setup and draw differ? |
| Project I | 输入如何改变状态？ How does input change state? |
| Visual Ergonomics | 接近原则如何改善分组？ How does proximity improve grouping? |
| Digital Aesthetics | 为何不只是视觉美？ Why is digital aesthetics more than visual beauty? |
| Cyberculture | 推荐算法如何影响可见性？ How do recommendations shape visibility? |

重做最难错题，记录修正及下周一个补弱目标。 Rework the hardest previous mistake, record what changed and choose one weakness for next week.

## Evening quiz / 晚间测验

先独立答题，每题4分，共20分。 Answer independently, four points per question, 20 total.

1. Which denominator is used for sample variance? / 样本方差分母？
   - A. n
   - B. n − 1
   - C. n + 1

2. Which restores p5.js transformation state? / 哪个恢复变换状态？
   - A. translate()
   - B. push()
   - C. pop()

3. What commonly enables runtime polymorphism in C#? / C#运行时多态通常使用什么？
   - A. virtual + override
   - B. private + static
   - C. int + float

4. Which principle groups nearby elements? / 哪个原则将相邻元素感知为一组？
   - A. Contrast / 对比
   - B. Proximity / 接近
   - C. Randomness / 随机

5. Clicks affect recommendations, which affect clicks. What is this? / 点击影响推荐，推荐又影响点击，属于什么？
   - A. Linear sequence / 线性序列
   - B. Encapsulation / 封装
   - C. Feedback loop / 反馈回路

## Spaced repetition / 间隔复习

D13 (1 day): additive vs multiplicative time-series models / 加法与乘法时间序列；D11 (3 days): recall three concepts from actual D11 notes / 根据实际D11笔记回忆三概念；D07 (7 days): sample variance, C# polymorphism, object lifecycle / 样本方差、多态、对象生命周期。 Suggestions only, no verified mastery. / 建议复习，未确认掌握。

## Acceptance / 验收

保存统计手算、D14-weekly-test.js、项目源代码（任选一栈）、截图、书面解释、实测记录、成绩及错题。 Save statistical workings, weekly-test sketch, project source (one stack), screenshot, written explanation, actual test records, quiz scores and error log.

不足14分按薄弱项补弱：方差分母、代码追踪、半径边界、坐标变换、理论定义与应用。 If below 14, target the weakest area: variance denominator, code tracing, radius-aware bounds, coordinate transformations or theory definition/application. 提交真实反馈，验收后手动勾选TickTick；不自动同步。 Submit actual scores and errors to tutor for diagnosis; manually mark TickTick only after actual completion.

| Question / 题目 | My answer / 我的答案 | Cause / 错因 | Correction / 修正 | Retest / 重测 |
|---|---|---|---|---|
| | | | | |

## Sources and limits / 资料与限制

原计划核对三时段及20/40分配；考核登记列出Data Science Fundamentals FUC pp.2–3、Creative Programming FUC p.3、Project I FUC p.3，仅为仓库指引，非本次重新阅读原件。 Repository study-plan Day 14 confirms the three time blocks, including the 20/40 Project I allocation. The assessment register lists these FUC page pointers, not newly read original pages. 本次未重新核验Space、教师资料和私人试题。 Current Space, teacher files and private test papers were not reverified during archival. 仅原创例题，不公开私人资料。 All examples and mock questions are original; no private source files or grades are included.

[Study plan / 原计划](../../study-plan.md) · [Assessment / 考核登记](../../assessment.md) · [Data Science](../../courses/03-fundamentals-of-data-science/README.md) · [Creative Programming](../../courses/02-creative-programming/README.md) · [Project I](../../courses/07-project-i/README.md) · [p5.js reference](https://p5js.org/reference/) · [Unity docs](https://docs.unity3d.com/ScriptReference/) · [Python statistics](https://docs.python.org/3/library/statistics.html)

<details><summary>Answer key — reveal after independent work / 独立完成后展开答案</summary>

## Answer key / 答案与评分

### Morning / 上午 (20)

Q1 (4): mean=(4+6+8+10+12)/5=8; median=8. / 均值、中位数均8。

| x | x−8 | (x−8)² |
|---:|---:|---:|
| 4 | −4 | 16 |
| 6 | −2 | 4 |
| 8 | 0 | 0 |
| 10 | 2 | 4 |
| 12 | 4 | 16 |
| Sum / 合计 | 0 | 40 |

总体方差=40/5=8，样本方差=40/4=10，每项1分。 Population variance=8, sample variance=10; one point per statistic. 总体分母N，独立同分布样本的常用无偏估计分母n−1。 The population denominator is N; the usual unbiased variance estimator for iid samples uses n−1.

```python
import statistics as s
data=[4,6,8,10,12]
print(s.mean(data),s.median(data),s.pvariance(data),s.variance(data))
# expected: 8 8 8 10
for d in [data,[4,6,8,10,40]]:
    print(s.mean(d),s.median(d),s.pvariance(d),s.variance(d))
```

考后运行Python 3核验。第五值40时均值13.6，中位数8，平方和891.2，总体方差178.24，样本方差222.8。异常值影响均值与方差，中位数不变。 Run Python 3 after the exam; with last value 40, mean=13.6, median=8, SS=891.2, population variance=178.24, sample variance=222.8. An extreme value changes mean and variance more than median.

Q2 (3): ŷ=2×5+3=13; residual=15−13=2. x每增1单位预测y增2单位，不意味着因果。 The slope means that predicted y increases by two units for each one-unit increase in x; it does not establish causality. Each 1 point / 各1分。

Q3 (3): 上升趋势及交替高低（自拟例周期2）；MA=(80+120+100)/3=100；居中移动平均使用预测时尚未知的未来数据，应按时间划分并仅用当时可得特征。 Upward trend with alternating high/low values (a period-two pattern in this synthetic example); moving average=100; centered smoothing uses future observations unavailable at the forecast origin. Use chronological evaluation and features available at prediction time. Each 1 point / 各1分。

Q4 (3): 追踪2分，解释1分。 Two points for trace and one for explanation.

| Frame / 帧 | x | speed |
|---|---:|---:|
| 1 | 25 | 5 |
| 2 | 30 | 5 |
| 3 | 35 | −5 |
| 4 | 30 | −5 |

缺少左侧及考虑半径的画布边界，球可离开。 Missing left boundary and radius-aware canvas constraints allow exit.

Q5 (3): 原点(100,100)；局部(20,0)旋转为(0,20)再平移至(100,120)；pop恢复变换，圆仍在(50,50)。 Local origin (100,100); point rotates to (0,20) then translates to (100,120); pop restores state, circle remains at (50,50). Each 1 point / 各1分。 General formula / 通式 x'=tx+20cosθ, y'=ty+20sinθ. At θ=0°, (120,100) / 0度时标记点。

### Q6 and Project I p5.js reference / p5.js参考实现

```javascript
let x=40, speed=3, paused=false;
const r=15;
function setup(){createCanvas(400,300);}
function draw(){
  background(230);
  if(!paused){
    x+=speed;
    if(x>=width-r){x=width-r;speed=-abs(speed);}
    if(x<=r){x=r;speed=abs(speed);}
  }
  fill(40,120,220);circle(x,height/2,r*2);
  fill(0);text(paused?"Paused":"Running",10,20);
}
function mousePressed(){paused=!paused;}
function keyPressed(){
  if(key==="r"||key==="R"){x=40;speed=3;paused=false;}
}
```

粘贴到 [p5.js Editor](https://editor.p5js.org/) 的sketch.js，运行、点击、观察两侧、按R。 Run by pasting into sketch.js, click canvas, watch both edges, press R. 球心范围15–385，边界反向，暂停位置不变，R在下一次更新前恢复初始状态。 Expected: centre in [15,385], reverses at bounds, pause freezes x, R restores initial state before the next update. 每帧固定移动；越界查半径截断，暂停查事件，重置查下一次更新。 Movement is per-frame; check radius/clamping if out of bounds, event/state if pause fails, next update if reset seems to move immediately. Q6：画布、移动、双边界、暂停各1分。 One point each.

### Project I written reference / 书面参考

程序接收鼠标与键盘输入；状态包括位置、速度、暂停标记；未暂停时按速度更新位置；边界反转方向；渲染显示对象及状态；重置恢复初始值。 The program receives mouse and keyboard events as input. Its state includes the object's position, velocity and pause flag. During each update the position changes according to the velocity unless the program is paused. Boundary conditions reverse movement direction. The rendering function displays the object and its current state. The reset event restores the initial values.

### Unity/C# alternative / Unity备选

```csharp
using UnityEngine;
public class ObjectController : MonoBehaviour
{
    private float velocity = 3f;
    private bool paused = false;
    private Vector3 initialPosition;
    void Start() { initialPosition = transform.position; }
    void Update()
    {
        if (Input.GetMouseButtonDown(0)) paused = !paused;
        if (Input.GetKeyDown(KeyCode.R))
        {
            transform.position = initialPosition;
            velocity = 3f;
            paused = false;
            return;
        }
        if (paused) return;
        Vector3 p = transform.position;
        p.x += velocity * Time.deltaTime;
        if (p.x >= 4f) { p.x = 4f; velocity = -Mathf.Abs(velocity); }
        else if (p.x <= -4f) { p.x = -4f; velocity = Mathf.Abs(velocity); }
        transform.position = p;
    }
    void OnGUI()
    {
        GUI.Label(new Rect(10,10,200,30), paused ? "Paused" : "Running");
    }
}
```

创建2D场景和x=0可见精灵，挂ObjectController.cs，启用旧Input Manager或Both，运行测试点击、R、边界。 Create a 2D scene with a visible sprite at x=0, assign ObjectController.cs, enable legacy Input Manager or Both, enter Play Mode and test click/R/bounds. Time.deltaTime使速度单位为每秒世界单位；±4是自定义球心边界，不等于相机边缘；若要求完整可见需结合相机及精灵尺寸。 Time.deltaTime gives world units per second; ±4 are custom centre bounds, not automatically camera edges; adjust camera and sprite size or derive radius-aware bounds if visual containment is required. 重置帧直接返回，下一帧恢复移动。 Reset returns immediately in the reset frame; movement resumes next frame. 两套实际引擎未在本次执行。 Neither implementation was executed in the actual engine during archival. 按七项要求评分，测试分必须有实测证据。 Grade by the seven requirements, and give test points only for actual evidence.

状态实验静态答案 / Controller static trace: x=55,70,70 (paused / 暂停),85 (resumed / 恢复); velocity=15 throughout / 速度始终15。

### Seven-course recall references / 七科回忆参考

Programming: 封装控制状态访问，多态让同一操作有不同实现。 Encapsulation controls access to state; polymorphism allows different implementations of a common operation.

Data Science: 相关可由混杂等解释，因果需更多证据与假设。 Association can be explained by confounding or other causes; causal inference requires additional evidence and assumptions.

Creative Programming: setup初始化一次，draw通常重复。 setup runs once per sketch start; draw normally repeats.

Project I: 事件修改状态，更新及绘制读取状态。 Event handlers modify state; update and render read it.

Visual Ergonomics: 接近原则将相邻元素分组，降低理解成本。 Proximity groups nearby elements and reduces effort to understand relationships.

Digital Aesthetics: 视觉形式、交互、时间性、参与和意义共同塑造体验。 Visual form, interaction, temporality, participation and meaning together influence experience.

Cyberculture: 排序改变可见性，可能提升相关性也可能集中注意力强化偏好。 Ranking changes visibility, potentially improving relevance but also concentrating attention and reinforcing preferences.

### Evening quiz / 晚间测验

1. B — The usual unbiased variance estimator for iid samples uses n−1. / 独立同分布样本的常用无偏估计使用n−1。

2. C — pop restores the state saved by push. / pop恢复push保存的状态。

3. A — Virtual methods and overrides enable runtime dispatch. / 虚方法与重写支持运行时分派。

4. B — Spatial proximity influences grouping. / 空间接近影响分组。

5. C — Output becomes input again. / 输出再次成为输入。

每题4分，共20。 Four points per correct answer; total 20. 三项独立20分，目标各≥14，等权平均仅学习诊断非官方成绩。 Each of morning, project and evening has its own 20-point scale. Target ≥14 per part; equal-weight average is an informal diagnostic only, not a school grade.

</details>
