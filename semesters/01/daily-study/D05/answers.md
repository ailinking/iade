# D05 — Answer key / 答案与评分

Open only after independent work. / 独立作答后查看。

A（10）: Player constructor clamps health; public read-only Name, private set Health; TakeDamage positive amount subtract min(amount,Health); Heal positive amount add min(amount,100−Health). Example A80 damage30 heal100→100; B50 stays50. / 构造、封装、行为和独立状态。Each class/properties, constructor, encapsulation, methods, tests 2.
B（10）: set speed5; `if(Input.GetKeyDown(KeyCode.G))sprite.color=Color.green;` after movement `Vector3 p=transform.position;p.x=Mathf.Clamp(p.x,-5f,5f);p.y=Mathf.Clamp(p.y,-3f,3f);transform.position=p;` Normalization scales diagonal length √2 to1. / 归一化防止约41.4%更快。Speed2 G2 bounds3 explanation3.
C（4）: VR aesthetic experience involves movement, exploration, color and spatial sound, producing presence. Unlike static images the visitor can affect the environment. Excess stimulation may cause discomfort; balance expressive feedback and accessibility. / 交互反馈、临场感及可访问性限制。Concept, example, mechanism, critique 1 each.

## Objective quiz / 客观题

1. B — Instance of class. Object is an instance. / 类的实例。
2. C — public Robot(). No return type. / 无返回类型。
3. A — get; private set;. Private setter. / 私有 setter。
4. C — 50. Independent state. / 状态独立。
5. B — 1,0,0,.5. Red=1 alpha=.5. / 红1透明度参数.5。
6. B — Frame-rate independence. Speed × time. / 速度乘时间。
7. B — False. Includes experience and interaction. / 还包括体验交互。
8. B — Call Move without internals. Essential interface. / 暴露必要接口。

Score proportionally to 20 points (D05–D07 objective section 16 points, written response 4). / 按正确率换算20分（D05–D07客观16，开放4）。
