# IADE D06 | 2026-12-01 | Inheritance & polymorphism · Particle prototype · Gestalt

Adapted from delivered D06 / 已发送教程仓库改编版。

Lisbon local time · 4.5 hours · Target 14/20 / 里斯本时间，目标14/20。

[Daily index / 日索引](../README.md) · [Study plan / 原计划](../../study-plan.md) · [Assessment / 考纲](../../assessment.md) · [Answers / 答案](answers.md) · [Interactive lab / 互动实验](interactive.html) (download and open locally / 下载后本地打开；GitHub Markdown 不执行 JavaScript)。

## Session A — 09:00–11:00 | Fundamentals of Programming

**Timeline / 学习步骤:** 09:00–09:10 recall；09:10–09:25 inheritance；09:25–09:40 base；09:40–09:55 polymorphism；09:55–10:00 break；10:00–10:15 example；10:15–10:30 lab；10:30–10:45 practice；10:45–10:55 pillars；10:55–11:00 review.

Inheritance extends an existing type and should express an is-a relationship, not arbitrary code reuse. Constructors are not inherited; base(name) calls base constructor. Polymorphism executes an overridden virtual method based on runtime type. Overloading is different: different signatures. / 继承是 is-a 关系；base调用父构造；多态根据运行时类型分派；重载是不同签名。
```mermaid
classDiagram
 Character <|-- Warrior
 Character <|-- Mage
 Character : +Attack()
 Warrior : +Attack()
 Mage : +Attack()
```
```csharp
using System;
class Character{
 public string Name{get;}
 public Character(string name){Name=name;}
 public virtual void Attack(){Console.WriteLine(Name+": Basic attack");}
}
class Warrior:Character{
 public Warrior(string name):base(name){}
 public override void Attack(){Console.WriteLine(Name+": Sword attack");}
}
class Mage:Character{
 public Mage(string name):base(name){}
 public override void Attack(){Console.WriteLine(Name+": Magic attack");}
}
class Program{
 static void Main(){
 Character[] team={new Warrior("Alex"),new Mage("Luna"),new Character("NPC")};
 foreach(Character c in team)c.Attack();
 }
}
```
Output Alex: Sword attack; Luna: Magic attack; NPC: Basic attack. / 同一调用不同实现。
Encapsulation protects state; abstraction exposes necessary interface; inheritance extends a type; polymorphism supports varying implementation. / 四大概念。
**Independent / 独立:** Shape virtual double Area(); Circle(radius) and Rectangle(w,h) override; Shape[] and foreach, test Circle(3), Rectangle(4,5). / 圆矩形面积多态。

---

## Session B — 14:00–15:30 | Project I

**Timeline / 学习步骤:** 14:00–14:10 brief；14:10–14:20 written；14:20–14:30 setup；14:30–14:45 class；14:45–15:00 animation/events；15:00–15:05 break；15:05–15:15 extension；15:15–15:25 test；15:25–15:30 save.

Original brief: Interactive Particle Playground. Mouse click emits particles with position, velocity, lifetime; move, fade, reset with R. First20min written, remaining70min practical including break. / 粒子游乐场，先20分钟书面后70分钟实操。
Input→State→Update→Output. Event triggers creation; draw loop updates and renders; expire removes objects. / 输入状态更新输出；事件触发，循环更新与渲染。
Write 60–100 English words with pseudocode explaining class, state and events before opening scaffold. / 先写伪代码和英文说明。
```javascript
let particles=[];
class Particle{
 constructor(x,y){this.x=x;this.y=y;this.vx=random(-3,3);this.vy=random(-3,3);this.life=100;}
 update(){this.x+=this.vx;this.y+=this.vy;this.life-=1;}
 display(){noStroke();fill(70,180,255,this.life*2.55);circle(this.x,this.y,10);}
}
function setup(){createCanvas(600,400);}
function draw(){background(15,23,42);for(let p of particles){p.update();p.display();}particles=particles.filter(p=>p.life>0);fill(255);text("Particles: "+particles.length,15,25);}
function mousePressed(){for(let i=0;i<15;i++)particles.push(new Particle(mouseX,mouseY));}
function keyPressed(){if(key==='r'||key==='R')particles=[];}
```
Run in p5.js Web Editor. Each click creates 15; particles move/fade, R clears. Unity equivalent: Start/Update, Instantiate(prefab), SpriteRenderer, Destroy; life decreases by Time.deltaTime in seconds. / Unity对应生命周期。
```csharp
using UnityEngine;
public class Particle : MonoBehaviour{
 public Vector2 velocity;public float life=2f;
 SpriteRenderer sprite;
 void Start(){sprite=GetComponent<SpriteRenderer>();}
 void Update(){transform.position+=(Vector3)velocity*Time.deltaTime;life-=Time.deltaTime;Color c=sprite.color;c.a=Mathf.Clamp01(life/2f);sprite.color=c;if(life<=0)Destroy(gameObject);}
}
```
Requires prefab and separate emitter. / 需要预制件和发射器，非完整场景。
**Independent / 独立:** add downward gravity, random color per particle, active particle cap300. Test one click, repeated clicks, expiration, reset, trajectory; save sketch/design/test log/screenshot. / 扩展并实际测试。

---

## Session C — 20:00–21:00 | Visual Ergonomics

**Timeline / 学习步骤:** 20:00–20:10 proximity；20:10–20:20 similarity/closure；20:20–20:30 continuity/lab；20:30–20:40 UI analysis；20:40–20:50 quiz；20:50–21:00 review.

Gestalt describes organization of stimuli into meaningful wholes. Proximity: nearby items group. Similarity: shared appearance groups. Closure: incomplete contours can be perceived as whole. Continuity: smooth aligned paths tend to be followed. / 格式塔把刺激组织成整体，接近、相似、闭合、连续。
Examples: label near field, consistent button style, incomplete icon outline, connected timeline. Cues can conflict; color alone is not sufficient for important states. / 表单标签、按钮样式、图标轮廓、时间线；线索可能冲突。
Historical reading from prior audit: Visual perception2.pdf pp.2–11 (seven Gestalt laws; original not re-opened during archival). / 历史讲义七项原则。
**Independent / 独立:** draw original examples for all four principles with one English definition and interface use each. Explain what happens if similar-looking buttons belong to different spatial groups. / 画四例并解释冲突。

## Daily assessment / 每日测验

Answer independently before opening answers.md. / 先独立完成再看答案。

1. Inheritance relationship? / 继承关系？
   - A. Car is Engine
   - B. Warrior is Character
   - C. Website is Button
2. Allows overriding? / 允许重写？
   - A. private
   - B. static
   - C. virtual
3. Character c = new Mage(...); c.Attack()?
   - A. Character
   - B. Mage
   - C. Both
4. base(name) does? / 作用？
   - A. Calls base constructor
   - B. Deletes class
   - C. Creates unrelated object
5. Click creates particles? / 点击生成？
   - A. Event-driven
   - B. Inheritance
   - C. Closure
6. Nearby label and input? / 标签靠近输入框？
   - A. Closure
   - B. Proximity
   - C. Continuity
7. Incomplete circle perceived whole? / 不完整圆？
   - A. Similarity
   - B. Proximity
   - C. Closure
8. Lifetime100 after65 updates? / 剩余寿命？
   - A. 35
   - B. 65
   - C. 165

## End-of-day / 结束验收

Save independent code/calculations, English written response, test evidence and error log locally. Mark corresponding tasks manually only after completion. / 保存代码、手算、英文论述、运行证据与错题；完成后手动勾选对应学习任务。

Review D−1 and D−3 when within study cycle; D−7 starts D08. Recall without notes, retest incorrect questions, target 14/20; do not infer mastery from reading. / 周期内回忆前1/3天，D08起前7天；闭卷重做，未达标补弱。

Error log / 错题模板: Question → My answer → Root cause → Correction → Retest. / 原题→我的答案→原因→修正→重测。

## References and limitations / 资料与限制

[Fundamentals of Programming](../../courses/01-fundamentals-of-programming/README.md) · [Visual Ergonomics](../../courses/06-visual-ergonomics/README.md) · [Project I](../../courses/07-project-i/README.md). Original course PDFs and private messages are not republished. Code examples are expected to run with the specified environments but not executed in this archival operation; interactive HTML is an original portable reconstruction, not an actual runtime. Historical task completion is not inferred. / 不公开原始讲义及私人消息；代码未实际运行；互动网页为移植版模拟器；不推断学习完成状态。
