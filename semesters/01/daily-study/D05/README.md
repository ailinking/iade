# IADE D05 | 2026-11-30 | C# OOP · Unity Graphics & Input · Digital Aesthetics

Adapted from delivered D05 / 已发送教程仓库改编版。

Lisbon local time · 4.5 hours · Target 14/20 / 里斯本时间，目标14/20。

[Daily index / 日索引](../README.md) · [Study plan / 原计划](../../study-plan.md) · [Assessment / 考纲](../../assessment.md) · [Answers / 答案](answers.md) · [Interactive lab / 互动实验](interactive.html) (download and open locally / 下载后本地打开；GitHub Markdown 不执行 JavaScript)。

## Session A — 09:00–11:00 | Fundamentals of Programming

**Timeline / 学习步骤:** 09:00–09:10 recall；09:10–09:25 class/object；09:25–09:40 constructors；09:40–09:55 encapsulation；09:55–10:00 break；10:00–10:15 abstraction；10:15–10:30 example；10:30–10:45 lab；10:45–10:55 practice；10:55–11:00 review.

Class defines structure and behavior; object is an instance with independent state. Constructor initializes instance, shares class name, has no return type. Encapsulation controls access and protects valid state; abstraction exposes essential operations and hides unnecessary implementation. / 类定义结构行为，对象是实例，构造函数初始化无返回类型，封装保护状态，抽象隐藏不必要细节。
```mermaid
classDiagram
 class Robot {
 +Name
 +Energy
 +Move()
 +Recharge(amount)
 }
 Robot --> "2" Instance : creates
```
```csharp
using System;
class Robot {
 public string Name {get;}
 public int Energy {get;private set;}
 public Robot(string name,int energy){Name=name;Energy=Math.Clamp(energy,0,100);}
 public void Move(){
  if(Energy>=10){Energy-=10;Console.WriteLine(Name+" is moving.");}
  else Console.WriteLine("Not enough energy.");
 }
 public void Recharge(int amount){if(amount>0)Energy+=Math.Min(amount,100-Energy);}
}
class Program {
 static void Main(){
  Robot a=new("Alpha",80),b=new("Beta",50);
  a.Move();a.Recharge(40);b.Move();
  Console.WriteLine(a.Energy);Console.WriteLine(b.Energy);
 }
}
```
Output Alpha is moving, Beta is moving, 100,40. State trace Alpha 80→70→100; Beta 50→40. / 独立状态。
**Independent / 独立:** Player class Name, Health private setter, constructor clamps 0–100; TakeDamage and Heal reject negative values; create two instances and verify independent health. / 玩家类封装生命值并测试。

---

## Session B — 14:00–15:30 | Fundamentals of Programming

**Timeline / 学习步骤:** 14:00–14:15 RGBA；14:15–14:30 coordinates；14:30–14:45 scene；14:45–14:50 break；14:50–15:05 controller；15:05–15:20 practice；15:20–15:30 debug.

RGB describes color, alpha opacity. Unity Color commonly uses 0–1 floats. Actual transparency depends on material blending. X horizontal, Y vertical in 2D world. Time.deltaTime converts per-second speed into per-frame movement; normalizing diagonal input avoids √2 speed increase. / RGB与不透明度，坐标，时间步长与归一化。
Create Unity 2D Square sprite named Player at origin. Attach PlayerController.cs:
```csharp
using UnityEngine;
public class PlayerController:MonoBehaviour{
 public float speed=3f;
 private SpriteRenderer sprite;
 void Start(){sprite=GetComponent<SpriteRenderer>();sprite.color=Color.yellow;}
 void Update(){
  float x=Input.GetAxisRaw("Horizontal"),y=Input.GetAxisRaw("Vertical");
  Vector3 direction=new Vector3(x,y,0).normalized;
  transform.position+=direction*speed*Time.deltaTime;
  if(Input.GetMouseButtonDown(0))sprite.color=Color.red;
  if(Input.GetMouseButtonDown(1))sprite.color=new Color(0f,0f,1f,.5f);
  if(Input.GetKeyDown(KeyCode.Space)){transform.position=Vector3.zero;sprite.color=Color.yellow;}
 }
}
```
Play mode: WASD/arrows move, left click red, right click translucent blue, Space reset. Legacy Input Manager required; adapt if using new Input System. / 测试方向键鼠标与空格；旧输入系统配置。
**Independent / 独立:** speed5, G green, clamp X−5..5 and Y−3..3, explain diagonal normalization. / 修改速度、颜色、边界及解释。

---

## Session C — 20:00–21:00 | Digital Aesthetics

**Timeline / 学习步骤:** 20:00–20:10 awareness；20:10–20:20 experience；20:20–20:30 interface comparison；20:30–20:40 VR；20:40–20:50 essay；20:50–21:00 quiz.

Aesthetic awareness means noticing and evaluating form, color, composition and sound. Aesthetic experience involves perception, emotion, cognition and interaction. / 审美意识识别评价特征；体验包含感知、情感、认知和交互。
Compare a restrained music interface with negative space/simple geometry and a saturated futuristic design with luminous effects. Calmness or energy may be suggested, but audience and context matter. / 极简与未来感界面可能传达不同情绪，非普遍必然。
VR exhibition: artwork changes color and spatial audio as visitors approach. Embodiment, presence and feedback can shape experience; excessive stimulation or motion discomfort can reduce accessibility. / VR距离反馈改变色彩声音；身体参与及临场感影响体验，过度刺激可能不适。
**Independent / 独立:** write 80–120 English words comparing interactive VR and static images with one disadvantage. Use definition→observation→interpretation→critique. / 定义观察解释批判。

## Daily assessment / 每日测验

Answer independently before opening answers.md. / 先独立完成再看答案。

1. Object is? / 对象是？
   - A. Class definition
   - B. Instance of class
   - C. Same as class
2. Valid constructor? / 正确构造函数？
   - A. public void Robot()
   - B. public int Robot()
   - C. public Robot()
3. Restrict writes? / 限制写入？
   - A. get; private set;
   - B. public field
   - C. get; set;
4. A80 B50, A moves −10. B? / B多少？
   - A. 40
   - B. 70
   - C. 50
5. Semi-transparent red? / 半透明红？
   - A. 0,1,0,.5
   - B. 1,0,0,.5
   - C. 1,0,0,1
6. deltaTime helps? / 作用？
   - A. Color
   - B. Frame-rate independence
   - C. Size
7. Aesthetics only visual beauty? / 仅视觉漂亮？
   - A. True
   - B. False
8. Abstraction? / 抽象？
   - A. Expose everything
   - B. Call Move without internals
   - C. Remove methods

## End-of-day / 结束验收

Save independent code/calculations, English written response, test evidence and error log locally. Mark corresponding tasks manually only after completion. / 保存代码、手算、英文论述、运行证据与错题；完成后手动勾选对应学习任务。

Review D−1 and D−3 when within study cycle; D−7 starts D08. Recall without notes, retest incorrect questions, target 14/20; do not infer mastery from reading. / 周期内回忆前1/3天，D08起前7天；闭卷重做，未达标补弱。

Error log / 错题模板: Question → My answer → Root cause → Correction → Retest. / 原题→我的答案→原因→修正→重测。

## References and limitations / 资料与限制

[Fundamentals of Programming](../../courses/01-fundamentals-of-programming/README.md) · [Digital Aesthetics](../../courses/04-digital-aesthetics/README.md). Original course PDFs and private messages are not republished. Code examples are expected to run with the specified environments but not executed in this archival operation; interactive HTML is an original portable reconstruction, not an actual runtime. Historical task completion is not inferred. / 不公开原始讲义及私人消息；代码未实际运行；互动网页为移植版模拟器；不推断学习完成状态。
