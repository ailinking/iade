# D03 — Answer key / 答案与评分

Open only after independent work. / 独立作答后查看。

Programming / 编程（20）: Q1 10,index3; Q2 6,2 rows,3 cols; Q3 totals 2,2,10,10; Q4 B,C,D Count3 a[1]=C; Q5 7, TryGetValue("C",out int value) returns false. Each 4 (result 2, reasoning 2). Shop with 40: Potion bought, Sword cannot afford, Shield bought, remaining 0.
Project / 项目（20）: use selected=-1; arrays of moods/colors; render neutral background when -1, selected color otherwise; click valid card assigns index; Reset assigns -1. Example modification:
```javascript
let selected=-1, moods=["Happy","Calm","Focused"], colors=["#F4D35E","#90C9B6","#9CB7E5"];
function setup(){createCanvas(360,240);textSize(16);}
function draw(){background(selected===-1?"#EEEEEE":colors[selected]);fill(30);text(selected===-1?"Choose a mood":moods[selected],20,40);for(let i=0;i<3;i++){fill(255);rect(15+i*115,80,105,50);fill(30);text(moods[i],25+i*115,110);}fill(255);rect(15,180,100,40);fill(30);text("Reset",40,205);}
function mousePressed(){if(mouseY>=80&&mouseY<130)for(let i=0;i<3;i++){let x=15+i*115;if(mouseX>=x&&mouseX<x+105){selected=i;return;}}if(mouseX>=15&&mouseX<115&&mouseY>=180&&mouseY<220)selected=-1;}
```
Requirements, flow, events, working prototype, testing/rationale each 4. / 五项各4。
Visual / 视觉（20）: Color-only indicators assume reliable color discrimination; color vision differences and poor lighting may cause errors. Combine text, icons and color. Hierarchy directs attention and labels reduce ambiguity; test actual detection speed and errors. / 颜色依赖可能造成误判；结合文字图标，测试识别速度。Concept 6, analysis 6, improvements 4, critical reasoning 2, English 2.

## Objective quiz / 客观题

1. A — 5. Indices start at zero. / 从0开始。
2. B — 15. Rows times columns. / 行乘列。
3. B — List. List can resize. / 列表可变。
4. A — Must be unique / 唯一. Keys must be unique; values can repeat. / 键唯一，值可重复。
5. A — Functional. Specific behavior. / 具体行为。
6. B — mousePressed(). Event callback. / 事件回调。
7. B — False. Detection differs from interpretation. / 检测不同于解释。
8. B — Color + text + icon. Multiple cues reduce reliance on color. / 多线索降低颜色依赖。

Score proportionally to 20 points (D05–D07 objective section 16 points, written response 4). / 按正确率换算20分（D05–D07客观16，开放4）。
