# D06 — Answer key / 答案与评分

Open only after independent work. / 独立作答后查看。

A（20）:
```csharp
using System;
class Shape{public virtual double Area()=>0;}
class Circle:Shape{double radius;public Circle(double r){radius=r;}public override double Area()=>Math.PI*radius*radius;}
class Rectangle:Shape{double width,height;public Rectangle(double w,double h){width=w;height=h;}public override double Area()=>width*height;}
class Program{static void Main(){Shape[] shapes={new Circle(3),new Rectangle(4,5)};foreach(Shape s in shapes)Console.WriteLine(s.Area().ToString("F2"));}}
```
28.27,20.00. Base, derived, constructors, calculation, loop 4 each. / 五项各4。
B（20）: Add random RGB fields in constructor, `this.vy += 0.05;` before Y update, fill(this.r,this.g,this.b,this.life*2.55), break when particles.length>=300 in emitter. State is independent per particle; mouse event creates, frame updates, rendering fades, filter removes. / 重力颜色上限；对象独立状态与事件。Written4 OOP4 input3 animation3 extension4 evidence2.
C（20）: Proximity labels near fields; similarity consistent controls; closure incomplete outline; continuity timeline. Conflicting similarity/proximity may imply wrong function association; improve spacing, labels, separators. / 视觉线索冲突可导致功能误判。Four examples 4 each; conflict analysis4.

## Objective quiz / 客观题

1. B — Warrior is Character. Is-a. / 是一种。
2. C — virtual. virtual allows overriding. / virtual 允许重写。
3. B — Mage. Actual runtime type. / 运行时类型。
4. A — Calls base constructor. Passes constructor argument. / 调用父构造。
5. A — Event-driven. Event triggers behavior. / 事件触发。
6. B — Proximity. Spatial grouping. / 空间分组。
7. C — Closure. Perceptual completion. / 闭合。
8. A — 35. 100−65=35.

Score proportionally to 20 points (D05–D07 objective section 16 points, written response 4). / 按正确率换算20分（D05–D07客观16，开放4）。
