# IADE D12 | 2026-12-07 | Creative Programming: OOP, events & animation · Digital Aesthetics: art movements

2026-12-07 · Lisbon · 270 min · Target 14/20. Schedule verified against the actual task titles and descriptions and repository plan; no completion inferred. / 已核对真实任务与原计划，不推断完成状态。 This corrected lesson supersedes the earlier unsynced supplementary chat lesson. / 本正式安排修正此前未同步的临时教程。 Original exercises and examples, not official exam questions. / 原创练习，非真题。

[HTML lesson](../web/D12.html) · [Interactive lab](interactive.html) (download and open locally / 下载后本地打开，GitHub不执行JS)

## Session A — 09:00–11:00 | Creative Programming: OOP & events

Learning objectives / 学习目标：区分类、对象、引用与继承；追踪多态方法调用；独立实现一个带事件响应的动画对象。 Distinguish classes, objects, references and inheritance; trace polymorphic method calls; implement an animation object with event response.

Timeline / 时间：09:00–09:15 对象 Objects；09:15–09:30 类和构造函数 Classes and constructors；09:30–09:45 继承 Inheritance；09:45–10:00 多态 Polymorphism；10:00–10:10 休息 Break；10:10–10:25 事件 Events；10:25–10:40 运行例题 Run example；10:40–10:55 独立练习 Independent coding；10:55–11:00 保存与回忆 Save and recall.

### Objects, classes and references / 对象、类与引用

对象封装数据状态和操作行为。类是创建具有类似结构对象的模板，constructor 在 new 时初始化，this 指当前接收方法调用的对象。对象字面量也可直接创建对象，不需要类。 Objects combine state and behaviour. A class describes how similar objects are constructed; the constructor initializes a new instance and this refers to the receiver of a method call. Object literals can create objects without a class.

```javascript
const a={x:10}; const b={x:10};
a.x+=5;
console.log(a.x,b.x); // 15 10
const c=a; c.x+=2;
console.log(a.x,c.x); // 17 17
```

第一行创建两个独立对象；c=a只复制引用，不复制对象。 The first line creates separate objects; c=a copies a reference, not the object. Common mistake / 易错：两个变量不一定代表两个对象。 Two variables do not necessarily identify two objects.

**Diagram / 示意：** Class / 类 Mover → new → Object A / 对象A (x=10) | Object B / 对象B (x=20)；A reference alias / A的引用别名 → same A / 同一个A

### Inheritance and polymorphism / 继承与多态

继承让子类复用和扩展父类的状态及行为，extends 声明关系，super(...) 调用父构造函数。多态表示同一种操作能够根据实际对象的实现产生不同结果。在 JS 中不必具有共同父类也可通过相同方法接口实现这种行为。 Inheritance lets subclasses reuse and extend parent state and behaviour. extends declares the relationship, and super(...) calls the parent constructor. Polymorphism means a common operation can behave differently according to the actual object implementation. JavaScript can also use a shared method interface without inheritance.

```javascript
class Mover {
  constructor(x, speed) { this.x=x; this.speed=speed; }
  update() { this.x+=this.speed; }
  kind() { return "Mover"; }
}
class FastMover extends Mover {
  update() { this.x+=2*this.speed; }
  kind() { return "Fast"; }
}
const objects=[new Mover(10,3),new FastMover(20,3)];
for(const obj of objects){
  obj.update();
  console.log(obj.kind(),obj.x);
}
```

Run in browser developer console or Node.js / 浏览器控制台或Node运行。Expected / 预期：Mover 13; Fast 26. Step 1: constructor stores x/speed; step 2: update chooses actual method; step 3: Fast doubles speed. / 构造保存状态、调用实际对象方法、子类速度加倍。 super is necessary before accessing this in a derived constructor if you define one; no explicit derived constructor is needed here. / 自定义子类构造器时先super再用this；这里继承默认构造器。

### Events and animation objects / 事件与动画对象

事件是输入发生的通知，事件处理器负责修改状态；动画循环反复读取状态、更新和绘制。两者职责不同。鼠标按下不应被误当为每帧都会发生的事件。 An event notifies the program that input occurred. A handler changes state; an animation loop repeatedly reads state, updates and renders. A mouse press callback is not the same as checking a held button every frame.

```javascript
let balls=[];
class Ball {
  constructor(x,y){this.x=x;this.y=y;this.v=2;this.r=12;}
  update(){
    this.x+=this.v;
    if(this.x>width-this.r){this.x=width-this.r;this.v=-Math.abs(this.v);}
    if(this.x<this.r){this.x=this.r;this.v=Math.abs(this.v);}
  }
  show(){fill(40,130,200);circle(this.x,this.y,2*this.r);}
}
class LargeBall extends Ball {
  constructor(x,y){super(x,y);this.r=22;}
  show(){fill(230,110,60);circle(this.x,this.y,2*this.r);}
}
function setup(){createCanvas(400,240);noStroke();balls=[new Ball(40,70),new LargeBall(80,150)];}
function draw(){background(240);for(const b of balls){b.update();b.show();}}
function mousePressed(){balls.push(new Ball(constrain(mouseX,12,width-12),constrain(mouseY,12,height-12)));}
```

Open https://editor.p5js.org/, paste into sketch.js, run and click the canvas. / 打开编辑器粘贴运行并点击画布。 Two objects move separately; orange is larger; each click creates one more blue object. / 两对象独立移动，橙球更大，每次点击新建蓝球。 If nothing appears, inspect console and check setup/draw names; if objects move together unexpectedly, check separate new instances; if trails unwanted, keep background in draw. / 调试：检查控制台、生命周期函数名、独立new和清屏。 The example uses pixels per frame, not time-independent speed. / 本例速度单位像素每帧。

### Independent exercise A / 独立练习 A (8 points / 分)

A1 (2): Predict output: const a={x:5}; const b=a; b.x+=3; console.log(a.x); then explain why. / 预测输出并解释引用。 A2 (2): In the Mover example, start x=10,speed=4 for both types; predict positions after two updates. / 两类初始相同，两次更新后的位置。 A3 (4): Implement a SlowBall subclass that uses speed 1 and a distinct colour; create one in setup, and make key 's' add a separate instance. Demonstrate different balls moving independently. / 实现慢球子类、独特颜色、setup创建一个、按s新增独立实例并测试。 Save oop-balls.js and trace notes. / 保存代码和追踪记录。

## Session B — 14:00–15:30 | Creative Programming: animation & interaction

Objectives / 目标：区分事件与连续输入；使用deltaTime建立按秒运动；控制多个对象的状态并进行边界测试。 Distinguish events from held input, implement time-based motion, control multiple objects and test boundaries.

Timeline / 时间：14:00–14:15 时间变量 Time；14:15–14:30 输入与状态 Input/state；14:30–14:45 多对象 Multiple objects；14:45–14:55 休息 Break；14:55–15:10 例题与模拟 Worked example/lab；15:10–15:25 独立修改 Independent extension；15:25–15:30 测试保存 Test/save.

### Time-based animation / 基于时间的动画

固定每帧移动5像素会导致高帧率设备移动更快。deltaTime 是p5.js距上一帧的毫秒数；乘速度(像素/秒)与 deltaTime/1000 得位移。 A fixed movement of five pixels per frame produces faster motion on higher-frame-rate devices. p5.js deltaTime measures milliseconds between frames; multiply pixels per second by deltaTime/1000 to obtain displacement. x_next=x+vΔt. Example / 例：x=30,v=120 px/s,Δt=50ms→x=36. 60 frames×1/60s and 30 frames×1/30s both represent one second. / 两种帧率都代表一秒。

**Diagram / 示意：** Input / 输入 → State / 状态 → Update(dt) / 更新 → Boundary / 边界 → Draw / 绘制 ↻ Repeat / 循环

### Events versus polling / 事件与轮询

keyPressed 和 mousePressed 是事件回调，适合切换暂停、创建对象。keyIsDown 是持续状态检查，适合连续移动。避免在draw中无条件创建对象；对象数量可能每帧增长。 keyPressed and mousePressed are callbacks suitable for toggling pause or spawning objects. keyIsDown checks held input for continuous movement. Avoid creating objects unconditionally in draw because their count can grow every frame. Keyboard auto-repeat may trigger repeated presses; avoid accidental toggling if necessary. / 注意键盘自动重复。

### Worked example / 可控动画例题

```javascript
let dots=[], paused=false, factor=1;
class Dot {
  constructor(x,y,v){this.x=x;this.y=y;this.v=v;this.r=12;}
  update(dt){
    this.x+=this.v*dt*factor;
    if(this.x>=width-this.r){this.x=width-this.r;this.v=-Math.abs(this.v);}
    if(this.x<=this.r){this.x=this.r;this.v=Math.abs(this.v);}
  }
  show(){fill(60,140,200);circle(this.x,this.y,2*this.r);}
}
function setup(){createCanvas(400,240);noStroke();
  dots=[new Dot(40,60,120),new Dot(200,150,-80)];
}
function draw(){
  background(235);
  const dt=Math.min(deltaTime/1000,0.05);
  if(!paused){
    for(const d of dots) d.update(dt);
  }
  for(const d of dots) d.show();
  fill(20);text("Count: "+dots.length+" Speed: "+factor,10,20);
}
function mousePressed(){
  if(dots.length<50) dots.push(new Dot(constrain(mouseX,12,width-12),constrain(mouseY,12,height-12),100));
}
function keyPressed(){
  if(key==="p"||key==="P") paused=!paused;
  if(key==="+"||key==="=") factor=Math.min(3,factor+0.25);
  if(key==="-") factor=Math.max(0.25,factor-0.25);
  if(key==="r"||key==="R") dots=[];
}
```

Run in p5.js editor. / 在p5.js编辑器运行。 Click creates a dot, P pauses position updates but rendering continues, +/− adjusts speed, R clears. / 点击创建、P暂停更新但继续渲染、加减速、R清空。 Expected: at most 50 objects; x remains in [12,388]. / 最多50个，球心不越界。 Clamping dt helps prevent large jumps after stalls but sacrifices exact elapsed-time motion; clamping the boundary discards overshoot. / 限制dt避免卡顿后跳跃但丢失部分实际时间；边界截断舍弃超出位移。

Test / 测试：1. click twice → count+2; 2. pause → positions unchanged over frames; 3. speed increases → larger displacement when moving; 4. R→0; 5. boundary → direction reverses. / 点击两次计数+2；暂停不移动；加速位移增加；清空为0；边界反向。 Record actual results, not assumed pass. / 记录实际结果。

### Independent exercise B / 独立练习 B (6 points / 分)

B1 (2): Calculate displacement in 25ms at 160px/s; predict x from x=100. / 计算25毫秒的位移与新坐标。 B2 (2): Add vertical movement and top/bottom collision with radius. / 增加纵向移动和半径边界。 B3 (2): Add keyboard 'c' to remove only the last object (safe when empty); test empty, one and several objects. / 按c删除最后一个，空列表安全，测试0、1、多个对象。 Save interactive-dots.js and test log. / 保存代码及测试记录。

## Session C — 20:00–21:00 | Digital Aesthetics: art movements

Objectives / 目标：识别生成艺术、网络艺术和互动装置的机制与审美特征，比较两类作品并形成可用于考试的英文论述。 Identify mechanisms and aesthetic characteristics of generative art, net art and interactive installations; compare two works in a structured English response.

Timeline / 时间：20:00–20:10 概念 Categories；20:10–20:20 案例 Generative/net art；20:20–20:30 互动装置 Installation；20:30–20:40 比较与概念卡 Comparison/cards；20:40–20:50 独立英文论述 Independent writing；20:50–21:00 测验回忆 Quiz/recall.

### Digital art as an artistic practice / 数字艺术作为艺术实践

数字艺术并非仅把传统图像数字化。代码、网络和传感器可能是作品本身的机制。生成艺术使用规则系统产生作品或变化；艺术家选择规则、约束、参数和呈现。网络艺术把网络的连接、传播或参与作为媒介。互动装置让观众行为通过传感器和反馈改变体验。 Digital art is not merely digitizing traditional images. Code, networks and sensors may be constitutive mechanisms of the work. Generative art uses rule-based systems to produce outputs or variation; artists select rules, constraints and presentation. Net art uses network connectivity, circulation or participation as its medium. Interactive installations respond to audience actions through sensing and feedback. These categories overlap rather than form exclusive movements. / 类别可重叠，不是互斥流派。

**Diagram / 示意：** Artist / 艺术家 → Rules / 规则 + Data / 数据 → System / 系统 → Output / 输出 → Audience / 观众 → Feedback / 反馈 ↻

### Worked comparative cases / 案例比较

Original hypothetical teaching cases / 原创假想案例（不是实际艺术家作品）：G: a grid of circles changes position and colour from a seeded algorithm. N: a website combines contributions from remote visitors into a shared evolving map. I: a projected pattern changes with visitor motion. G foregrounds rules and variation; N foregrounds distributed participation; I foregrounds embodied agency and feedback. / G算法规则生成图形，N网络用户共同更新地图，I投影随观众移动变化。G关注规则与变异，N关注分布式参与，I关注身体参与和反馈。

For historical orientation, Vera Molnár is an illustrative pioneer of algorithmic/computer art; JODI is an illustrative net-art collective. These are supplementary examples, not a confirmed classroom artist list. / 历史方向：Vera Molnár可作为算法计算机艺术先驱示例，JODI作为网络艺术团体示例；不是已确认课堂指定名单。 Read the repository Digital Aesthetics §4 and build two concept cards: context, medium, mechanism, aesthetic effect, limitation. / 阅读仓库第4节，制作两张概念卡：背景、媒介、机制、审美效果、局限。

Critical analysis / 批判：生成艺术的作者不只是最终图像的手工执行者，也设计可能性空间；但规则不自动保证艺术价值。网络参与可扩大协作，同时带来平台控制、隐私和长期保存问题。 In generative art, authorship can include designing a space of possible outcomes, but rules alone do not guarantee artistic value. Network participation can broaden collaboration while raising questions of platform control, privacy and preservation. Interactivity may increase agency but a badly mapped interface can obscure meaningful participation. / 交互可增加能动性，但映射不清会削弱参与。

### Independent exercise C / 独立练习 C (6 points / 分)

Write 100–150 English words comparing hypothetical cases G and N. Define both categories, explain how the mechanism influences aesthetic experience, discuss authorship or preservation, and reach a qualified conclusion. / 用100–150英文词比较G和N，定义类别、分析机制如何影响体验、讨论作者或保存问题并给出有条件的结论。 Save two concept cards and an essay. / 保存两张概念卡及论述。

## Daily assessment / 每日测验

Answer independently / 独立作答。

1. Which keyword creates a new class instance? / 哪个关键字创建类实例？
   - A. new
   - B. extends
   - C. return
2. const a={x:4};const b=a;b.x=9; a.x? / 输出？
   - A. 4
   - B. 9
   - C. undefined
3. Which statements are true? / 多选正确说法
   - A. A subclass can override a method / 子类可重写
   - B. All objects share every instance field / 所有对象共享实例字段
   - C. A common method call can have different implementations / 同一调用可有不同实现
4. 120 px/s for 50ms: displacement in px? / 位移像素数？
   - Numeric answer / 数值：____
5. Does draw() usually repeat? / draw通常重复？
   - A. True / 正确
   - B. False / 错误
6. Width 400, radius 12: rightmost centre? / 最右球心？
   - Numeric answer / 数值：____
7. Which case centrally uses network participation? / 哪个以网络参与为核心？
   - A. A printed image / 印刷图像
   - B. Shared online contribution map / 在线共同地图
   - C. Offline static grid / 离线静态网格
8. Do generative rules alone guarantee artistic value? / 规则本身保证艺术价值吗？
   - A. Yes / 是
   - B. No / 否

### Spaced repetition / 间隔复习

D11 (1 day): explain instance vs shared reference / 实例与共享引用；D09 (3 days): trace a loop / 追踪循环；D05 (7 days): explain class and inheritance / 类和继承。 Suggested only; no actual mastery evidence. / 建议回忆，无掌握证据。

### Acceptance / 验收

Save oop-balls.js, interactive-dots.js, trace/test logs, two art concept cards and English essay. Check outputs and actual behaviour in p5.js; complete quiz and independently grade written work; report actual results to tutor. / 保存两份代码、追踪测试、概念卡、英文论述；实际运行、自测并提交真实结果。 Mark tasks manually only after acceptance. / 验收后手动勾选；不自动同步。 Error log / 错题：Question → My answer → Cause → Correction → Retry / 题目→答案→错因→修正→重做。

### Sources and limitations / 资料与限制

Original FUC excerpts retrieved: Programação Criativa p.2 learning outcomes and p.3 syllabus (objects, inheritance, OOP/polymorphism, interaction/animation); Digital Aesthetics 2024–2025 p.2 syllabus (digital artists and movements). / 已检索原件相关页段，非全套逐页阅读。 Read Creative Programming notes §§2–3 and Digital Aesthetics §§2–4. / 阅读仓库对应章节。 Current Space and teacher slides were not retrieved; illustrative artists/cases are not an official list. / 未获取当前Space及教师课件，艺术家示例不是官方名单。 Code examples are original and expected to work but actual p5.js execution not verified. / p5.js代码未真实运行。

The newly added Fundamentals of Programming syllabus is not scheduled today; keep it in remaining programming/review sessions. / 今天不安排Fundamentals of Programming，新考纲留待对应时段，不擅改日程。

[Course: Creative Programming](../../courses/02-creative-programming/README.md) · [Course: Digital Aesthetics](../../courses/04-digital-aesthetics/README.md) · [Study plan](../../study-plan.md) · [Assessment](../../assessment.md) · [p5.js reference](https://p5js.org/reference/) · [Nature of Code](https://natureofcode.com/)

## Answer key / 答案与评分

<details><summary>Reveal after independent work / 独立完成后展开</summary>

### A / 上午 (8)

A1: 8, because b aliases a; output 1, explanation 1. / 8，同一对象引用；各1分。 A2: Mover=18, FastMover=26. / 普通18，快速26，各1分。

```javascript
class SlowBall extends Ball {
  constructor(x,y){super(x,y);this.v=1;}
  show(){fill(40,170,100);circle(this.x,this.y,2*this.r);}
}
// add inside setup:
balls.push(new SlowBall(120,100));
// add callback:
function keyPressed(){
  if(key==="s"||key==="S") balls.push(new SlowBall(120,100));
}
```

A3: subclass + constructor 1, overridden colour 1, separate new instance in setup 1, event and actual independent behaviour 1. / 子类构造、颜色重写、独立创建、事件与实际行为各1分。

### B / 下午 (6)

B1: 160×0.025=4 px; x=104; each 1. / 位移4，新坐标104，各1分。

```javascript
// Inside Dot constructor:
this.vy=60;
// Inside update(dt):
this.y+=this.vy*dt*factor;
if(this.y>=height-this.r){this.y=height-this.r;this.vy=-Math.abs(this.vy);}
if(this.y<=this.r){this.y=this.r;this.vy=Math.abs(this.vy);}
// Inside keyPressed:
if((key==="c"||key==="C")&&dots.length>0) dots.pop();
```

B2 vertical state/update 1, two radius-aware boundaries 1. B3 safe removal 1, documented empty/one/many tests 1. / 纵向状态更新1、上下半径边界1；安全删除1、测试记录1。

### C / 晚间 (6)

Model answer / 英文参考：Generative art uses a system of rules to produce variation, while net art can make network connectivity and participation integral to the work. In case G, the artist defines an algorithm that produces changing circles. The aesthetic experience emerges from the tension between order and unpredictability. In case N, remote participants contribute to an evolving map, so the experience also depends on social interaction and collective authorship. Both cases shift artistic control away from making a single fixed image, but they do so differently. The algorithmic work raises questions about selection and authorship, whereas the networked work also depends on infrastructure, moderation and long-term preservation. Neither technology guarantees aesthetic value; artistic significance depends on how its mechanisms support the intended experience.

中文参考：生成艺术用规则产生变化，网络艺术将连接参与纳入作品机制。G的体验来自秩序与不可预测性，N依赖社会互动和共同创作。两者都重新分配创作控制权，但N还涉及平台治理与长期保存。技术不是价值保证。 / Definitions and mechanism 2; comparison of aesthetic experience 2; critical issue and qualified conclusion 2. 定义机制、体验比较、批判结论各2分。

### Daily quiz / 每日测验

1. A — new invokes construction / new创建实例。

2. B — Both refer to the same object / 同一引用对象。

3. A, C — Inheritance and polymorphism do not imply shared instance state / 继承多态不意味着共享实例状态。

4. 6 — 120×.05=6.

5. A — draw is the rendering loop / draw是循环。

6. 388 — 400−12=388.

7. B — Network participation is the mechanism / 网络参与是作品机制。

8. B — Context, choices and interpretation matter / 语境、选择与阐释也重要。

Quiz 8×2.5=20; multi-select must match all correct options, numeric tolerance ±0.01; practical A+B+C=20 independently. Target 14/20; quiz needs 6 correct. / 多选全对才得分，数值容差±.01；实践另计20，目标14分。 If below target, retrace references and method dispatch, recalculate seconds and boundaries, or rewrite art comparison using claim→case→critique. / 按失分点重做。

</details>
