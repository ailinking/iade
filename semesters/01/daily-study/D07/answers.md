# D07 — Answer key / 答案与评分

Open only after independent work. / 独立作答后查看。

Morning（20）: Q1 total 2,2,10,10,20; output20; % remainder. (3)
Q2:
```csharp
static int FindMax(int[] values){int max=values[0];foreach(int value in values){if(value>max)max=value;}return max;}
```
Initialize from first value, not zero (negative-only inputs). / 初始值不能为0。Signature, initialization, loop, return 1 each.
Q3 Dog; is-a; virtual dispatch based on actual runtime type. / 实际类型分派。(3)
Q4 mean14, median12, mode12, range12. (4)
Q5 deviations −4,−2,−2,0,8; squares16,4,4,0,64; SS88; population variance17.6; SD≈4.20; sample variance22. (4) tolerance .01.
Q6 new mean29.6, median12. Median better represents typical day in this example because less sensitive to extreme value. / 均值上升，中位数不变，较稳健。(2)
Project（20）: state=values at a moment; event responds to occurrence, loop repeatedly updates; removal avoids retaining unnecessary objects. / 状态、事件循环、资源。6 marks. Tests actual results 8. life:200, opacity = p.life/200*255 (4), evidence2. With decrement before display first rendered alpha is slightly below255; render before decrement if exact initial opacity required. / 先减寿命再绘制的细微差异。
Evening（20）: objective answers 4 each (16), written4. Personalized recommendations improve relevant discovery but may narrow exposure. Proximity groups title, source, image, summary, clarifying relationships. / 个性化提高相关性也可能减少多样性；接近原则分组。Benefit/risk/principle/application 1 each.
Seven recall: controlled access/extends type/runtime dispatch; rank-based median; setup once/draw repeats; input-state-update-output; near/similar grouping; form+experience+meaning; ranking/moderation/design. / 七科回忆对应概念。

## Objective quiz / 客观题

1. B — override. override supplies implementation. / override 提供实现。
2. B — Median. Median depends on rank. / 中位数取决于排序。
3. C — draw(). draw repeats. / draw 重复。
4. B — 4. 12/3=4.

Score proportionally to 20 points (D05–D07 objective section 16 points, written response 4). / 按正确率换算20分（D05–D07客观16，开放4）。
