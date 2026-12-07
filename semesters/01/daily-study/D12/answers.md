# D12 Answers / 答案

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
