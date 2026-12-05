# D10 Answer key / 答案与评分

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
