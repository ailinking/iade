# IADE D03 | 2026-11-28 | Data structures · Interactive Media Project · Visual Perception

Adapted from the delivered D03 chat tutorial / 根据已发送 D03 教程改编为仓库版本；保留核心例题、练习和评分，非逐字聊天导出。

Lisbon local time · 4.5 hours · Target 14/20 / 里斯本时间，目标14/20。

[Daily index / 日索引](../README.md) · [Study plan / 原计划](../../study-plan.md) · [Assessment / 考纲](../../assessment.md) · [Answers / 答案](answers.md) · [Interactive lab / 互动实验](interactive.html) (download and open locally / 下载后本地打开；GitHub Markdown 不执行 JavaScript)。

## Session A — 09:00–11:00 | Fundamentals of Programming

**Timeline / 学习步骤:** 09:00–09:10 recall；09:10–09:20 data structures；09:20–09:35 arrays；09:35–09:50 2D arrays；09:50–10:05 lists；10:05–10:10 break；10:10–10:25 dictionaries；10:25–10:40 shop；10:40–10:55 exercises；10:55–11:00 review.

数据结构组织和访问数据。数组长度固定且从0开始；二维数组用行列索引；List 长度可变；Dictionary 通过唯一键访问，值可以重复。
Data structures organize and access data. Arrays are fixed-length and zero-indexed; rectangular arrays use row and column indices; lists resize dynamically; dictionaries use unique keys, while values can repeat.

| Structure | Access / 访问 | Length / 长度 |
|---|---|---|
| Array | index | fixed |
| 2D array | row,column | fixed |
| List | index | dynamic |
| Dictionary | key | dynamic |

```csharp
using System;
using System.Collections.Generic;
int[] scores = {12,15,8,17,14};
Console.WriteLine(scores[0]); // 12
scores[2]=10;
int[,] map = {{0,0,1,0},{1,0,0,0},{0,0,1,2}};
Console.WriteLine(map[2,3]); // 2
for (int r=0;r<map.GetLength(0);r++)
{
    for (int c=0;c<map.GetLength(1);c++)
        Console.Write(map[r,c]+" ");
    Console.WriteLine();
}
var inventory = new List<string>{"Key","Potion","Sword"};
inventory.Remove("Potion"); // Sword shifts to index 1
var servers = new Dictionary<string,int>{{"Node-A",8},{"Node-B",12}};
if (servers.TryGetValue("Node-D",out int ram)) Console.WriteLine(ram);
else Console.WriteLine("Server not found");
```
Use Length for arrays, Count for lists, GetLength for dimensions. Missing keys should be checked with TryGetValue. / 数组 Length、列表 Count、矩阵 GetLength；缺失键安全读取。

### Shop worked example / 道具商店
```csharp
using System;
using System.Collections.Generic;
string[] products={"Potion","Sword","Shield"};
Dictionary<string,int> prices=new(){{"Potion",10},{"Sword",50},{"Shield",30}};
List<string> inventory=new();
int gold=60;
foreach(string product in products)
{
    int price=prices[product];
    if(gold>=price){gold-=price;inventory.Add(product);Console.WriteLine($"Bought: {product}");}
    else Console.WriteLine($"Cannot afford: {product}");
}
Console.WriteLine($"Remaining gold: {gold}");
Console.WriteLine($"Items: {inventory.Count}");
```
Gold / 金币 60→50→0→0; purchases Potion, Sword; two items. Run in Rider or dotnet console. Change gold to 40 and predict output first. / 初始金币改40，先预测再运行。
### Five independent questions / 五道独立练习
1. int[] a={3,6,9,12}; a[1]=a[2]+1; output a[1], final index. / 输出与末索引。
2. int[,] a={{1,2,3},{4,5,6}}; value a[1,2], rows, columns. / 值与行列数。
3. int[] a={2,5,8,11}; sum even values with foreach; trace each iteration. / 追踪偶数和。
4. List<string> a=new(){"A","B","C"}; RemoveAt(0); Add("D"); final list, Count, a[1]. / 最终列表。
5. Dictionary<string,int> a=new(){{"A",5},{"B",8}}; a["A"]+=2; output and safe lookup C. / 输出并安全查找C。

---

## Session B — 14:00–15:30 | Project I

**Timeline / 学习步骤:** 14:00–14:10 brief；14:10–14:20 requirements；14:20–14:30 pseudocode；14:30–14:40 wireframe；14:40–14:45 break；14:45–15:00 p5.js；15:00–15:10 Unity；15:10–15:25 challenge；15:25–15:30 review.

Brief: create an interactive exhibition kiosk with three artworks, information on selection, and Reset. / 三件作品可点击显示信息并重置。Functional requirements describe behavior; non-functional requirements describe quality. Acceptance criteria must be testable. / 功能需求描述行为，非功能需求描述质量；验收可测试。
```mermaid
flowchart TD
 I["Idle / 初始: -1"] --> S["Click artwork / 点击作品"]
 S --> D["Display selected information / 显示信息"]
 D -->|Reset / 重置| I
```
Sketch: title, three cards A/B/C, details, Reset. Click gaps should preserve state. / 草图包含标题、卡片、详情、重置；点击空白保持状态。
```javascript
let selected=-1;
let names=["Ocean","Forest","Sunset"];
let colors=["#5279B8","#42998E","#C66C64"];
let descriptions=["Calm and depth","Growth and nature","Warmth and transition"];
function setup(){createCanvas(360,300);textSize(16);}
function draw(){
  background(235);fill(30);text("Digital Art Exhibition",20,30);
  for(let i=0;i<names.length;i++){
    let x=20+i*110;stroke(selected===i?0:180);strokeWeight(selected===i?4:1);
    fill(colors[i]);rect(x,60,100,100,8);noStroke();fill(30);text(names[i],x,185);
  }
  fill(30);
  if(selected===-1)text("Select an artwork",20,220);
  else {text(names[selected],20,215);text(descriptions[selected],20,237);}
  fill(210);rect(20,260,100,30,5);fill(30);text("Reset",45,280);
}
function mousePressed(){
  if(mouseY>=60&&mouseY<160)for(let i=0;i<names.length;i++){
    let x=20+i*110;if(mouseX>=x&&mouseX<x+100){selected=i;return;}
  }
  if(mouseX>=20&&mouseX<120&&mouseY>=260&&mouseY<290)selected=-1;
}
```
Run in p5.js Web Editor. setup initializes; draw renders state; mousePressed changes selected. / 初始化、绘制状态、事件更新。
Unity equivalent: create Canvas, three Buttons, Reset Button and TMP_Text. Attach:
```csharp
using UnityEngine;
using TMPro;
public class ExhibitionController : MonoBehaviour {
  public TMP_Text infoText;
  string[] artworks={"Ocean: Calm and depth","Forest: Growth and nature","Sunset: Warmth and transition"};
  void Start(){ResetSelection();}
  public void SelectArtwork(int i){if(i>=0&&i<artworks.Length)infoText.text=artworks[i];}
  public void ResetSelection(){infoText.text="Select an artwork";}
}
```
Bind buttons to SelectArtwork(0/1/2), ResetSelection, assign infoText. / 绑定按钮和文本引用。
**Independent challenge / 独立挑战:** Mood Selector with Happy, Calm, Focused: change background and message, Reset. Write three acceptance criteria and two English rationale sentences. Save requirements, wireframe and prototype. / 三情绪选择、背景文字反馈、重置，保存需求草图原型。

---

## Session C — 20:00–21:00 | Visual Ergonomics

**Timeline / 学习步骤:** 20:00–20:10 sensation/perception；20:10–20:20 color；20:20–20:30 shape/pattern；20:30–20:40 contrast；20:40–20:50 case writing；20:50–21:00 quiz.

Historical readings (prior audit, not re-opened for this archive): Sensation or Perception copia.pdf pp.24–37; Visual Modalities.pdf pp.22–39. / 历史讲义感觉受体、视觉与颜色。
Sensation detects physical stimuli and converts them into neural signals; perception organizes and interprets those signals using context and experience. / 感觉检测刺激并转化神经信号；感知组织解释信号。
```mermaid
flowchart LR
 A["Light / 光"] --> B["Photoreceptors / 感受器"] --> C["Neural processing / 神经处理"] --> D["Perception / 感知"]
```
Rods support dim-light vision; cones support color and fine detail in brighter light. S/M/L cones have overlapping spectral sensitivities; they are not RGB pixels. / 视杆弱光、视锥色觉细节，三类视锥波长敏感范围重叠。
RGB is additive: red+green yellow, green+blue cyan, red+blue magenta, all full white. Hue, saturation and lightness describe color in different models. / RGB加色混合。
Context affects perceived size (Ebbinghaus illusion). Contrast affects readability; WCAG AA minimum for ordinary text is 4.5:1 and large text 3:1. Ratio = (lighter relative luminance + .05)/(darker + .05). This is only one accessibility criterion. / 情境影响尺寸感知；对比度是可访问性的一项指标。 [W3C](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
**Independent case analysis / 独立案例:** A dashboard uses low-contrast labels and red/green dots only. B uses stronger contrast, text Online/Offline and prominent error background. Write two 50–80-word English paragraphs: risks of color-only status; how contrast, labels, hierarchy help and how to verify with user testing. / 分析颜色依赖与视觉层级，强调实际测试。

## Daily assessment / 每日测验

Answer independently before opening answers.md. / 先独立完成再看答案。

1. Final index of length 6? / 长度6末索引？
   - A. 5
   - B. 6
   - C. 7
2. 3 × 5 matrix elements? / 矩阵元素数？
   - A. 8
   - B. 15
   - C. 35
3. Dynamic inventory? / 动态背包？
   - A. Fixed array
   - B. List
   - C. int
4. Dictionary keys? / 字典键？
   - A. Must be unique / 唯一
   - B. Must be numeric / 必须数字
   - C. May repeat / 可重复
5. Display artwork after click? / 点击显示作品？
   - A. Functional
   - B. Non-functional
6. Mouse press callback? / 鼠标回调？
   - A. setup()
   - B. mousePressed()
   - C. createCanvas()
7. Sensation equals perception? / 感觉等同感知？
   - A. True
   - B. False
8. Best status indicator? / 较佳状态表示？
   - A. Color only
   - B. Color + text + icon
   - C. Low contrast

## End-of-day / 结束验收

Save independent code/calculations, English written response, test evidence and error log locally. Mark corresponding tasks manually only after completion. / 保存代码、手算、英文论述、运行证据与错题；完成后手动勾选对应学习任务。

Review D−1 and D−3 when within study cycle; D−7 starts D08. Recall without notes, retest incorrect questions, target 14/20; do not infer mastery from reading. / 周期内回忆前1/3天，D08起前7天；闭卷重做，未达标补弱。

Error log / 错题模板: Question → My answer → Root cause → Correction → Retest. / 原题→我的答案→原因→修正→重测。

## References and limitations / 资料与限制

[Fundamentals of Programming](../../courses/01-fundamentals-of-programming/README.md) · [Visual Ergonomics](../../courses/06-visual-ergonomics/README.md) · [Project I](../../courses/07-project-i/README.md). Original course PDFs and private messages are not republished. Code examples are expected to run with the specified environments but not executed in this archival operation; interactive HTML is an original portable reconstruction, not an actual runtime. Historical task completion is not inferred. / 不公开原始讲义及私人消息；代码未实际运行；互动网页为移植版模拟器；不推断学习完成状态。
