# D14 Answers / 答案

## Answer key / 答案与评分

### Morning / 上午 (20)

Q1 (4): mean=(4+6+8+10+12)/5=8; median=8. / 均值、中位数均8。

| x | x−8 | (x−8)² |
|---:|---:|---:|
| 4 | −4 | 16 |
| 6 | −2 | 4 |
| 8 | 0 | 0 |
| 10 | 2 | 4 |
| 12 | 4 | 16 |
| Sum / 合计 | 0 | 40 |

总体方差=40/5=8，样本方差=40/4=10，每项1分。 Population variance=8, sample variance=10; one point per statistic. 总体分母N，独立同分布样本的常用无偏估计分母n−1。 The population denominator is N; the usual unbiased variance estimator for iid samples uses n−1.

```python
import statistics as s
data=[4,6,8,10,12]
print(s.mean(data),s.median(data),s.pvariance(data),s.variance(data))
# expected: 8 8 8 10
for d in [data,[4,6,8,10,40]]:
    print(s.mean(d),s.median(d),s.pvariance(d),s.variance(d))
```

考后运行Python 3核验。第五值40时均值13.6，中位数8，平方和891.2，总体方差178.24，样本方差222.8。异常值影响均值与方差，中位数不变。 Run Python 3 after the exam; with last value 40, mean=13.6, median=8, SS=891.2, population variance=178.24, sample variance=222.8. An extreme value changes mean and variance more than median.

Q2 (3): ŷ=2×5+3=13; residual=15−13=2. x每增1单位预测y增2单位，不意味着因果。 The slope means that predicted y increases by two units for each one-unit increase in x; it does not establish causality. Each 1 point / 各1分。

Q3 (3): 上升趋势及交替高低（自拟例周期2）；MA=(80+120+100)/3=100；居中移动平均使用预测时尚未知的未来数据，应按时间划分并仅用当时可得特征。 Upward trend with alternating high/low values (a period-two pattern in this synthetic example); moving average=100; centered smoothing uses future observations unavailable at the forecast origin. Use chronological evaluation and features available at prediction time. Each 1 point / 各1分。

Q4 (3): 追踪2分，解释1分。 Two points for trace and one for explanation.

| Frame / 帧 | x | speed |
|---|---:|---:|
| 1 | 25 | 5 |
| 2 | 30 | 5 |
| 3 | 35 | −5 |
| 4 | 30 | −5 |

缺少左侧及考虑半径的画布边界，球可离开。 Missing left boundary and radius-aware canvas constraints allow exit.

Q5 (3): 原点(100,100)；局部(20,0)旋转为(0,20)再平移至(100,120)；pop恢复变换，圆仍在(50,50)。 Local origin (100,100); point rotates to (0,20) then translates to (100,120); pop restores state, circle remains at (50,50). Each 1 point / 各1分。 General formula / 通式 x'=tx+20cosθ, y'=ty+20sinθ. At θ=0°, (120,100) / 0度时标记点。

### Q6 and Project I p5.js reference / p5.js参考实现

```javascript
let x=40, speed=3, paused=false;
const r=15;
function setup(){createCanvas(400,300);}
function draw(){
  background(230);
  if(!paused){
    x+=speed;
    if(x>=width-r){x=width-r;speed=-abs(speed);}
    if(x<=r){x=r;speed=abs(speed);}
  }
  fill(40,120,220);circle(x,height/2,r*2);
  fill(0);text(paused?"Paused":"Running",10,20);
}
function mousePressed(){paused=!paused;}
function keyPressed(){
  if(key==="r"||key==="R"){x=40;speed=3;paused=false;}
}
```

粘贴到 [p5.js Editor](https://editor.p5js.org/) 的sketch.js，运行、点击、观察两侧、按R。 Run by pasting into sketch.js, click canvas, watch both edges, press R. 球心范围15–385，边界反向，暂停位置不变，R在下一次更新前恢复初始状态。 Expected: centre in [15,385], reverses at bounds, pause freezes x, R restores initial state before the next update. 每帧固定移动；越界查半径截断，暂停查事件，重置查下一次更新。 Movement is per-frame; check radius/clamping if out of bounds, event/state if pause fails, next update if reset seems to move immediately. Q6：画布、移动、双边界、暂停各1分。 One point each.

### Project I written reference / 书面参考

程序接收鼠标与键盘输入；状态包括位置、速度、暂停标记；未暂停时按速度更新位置；边界反转方向；渲染显示对象及状态；重置恢复初始值。 The program receives mouse and keyboard events as input. Its state includes the object's position, velocity and pause flag. During each update the position changes according to the velocity unless the program is paused. Boundary conditions reverse movement direction. The rendering function displays the object and its current state. The reset event restores the initial values.

### Unity/C# alternative / Unity备选

```csharp
using UnityEngine;
public class ObjectController : MonoBehaviour
{
    private float velocity = 3f;
    private bool paused = false;
    private Vector3 initialPosition;
    void Start() { initialPosition = transform.position; }
    void Update()
    {
        if (Input.GetMouseButtonDown(0)) paused = !paused;
        if (Input.GetKeyDown(KeyCode.R))
        {
            transform.position = initialPosition;
            velocity = 3f;
            paused = false;
            return;
        }
        if (paused) return;
        Vector3 p = transform.position;
        p.x += velocity * Time.deltaTime;
        if (p.x >= 4f) { p.x = 4f; velocity = -Mathf.Abs(velocity); }
        else if (p.x <= -4f) { p.x = -4f; velocity = Mathf.Abs(velocity); }
        transform.position = p;
    }
    void OnGUI()
    {
        GUI.Label(new Rect(10,10,200,30), paused ? "Paused" : "Running");
    }
}
```

创建2D场景和x=0可见精灵，挂ObjectController.cs，启用旧Input Manager或Both，运行测试点击、R、边界。 Create a 2D scene with a visible sprite at x=0, assign ObjectController.cs, enable legacy Input Manager or Both, enter Play Mode and test click/R/bounds. Time.deltaTime使速度单位为每秒世界单位；±4是自定义球心边界，不等于相机边缘；若要求完整可见需结合相机及精灵尺寸。 Time.deltaTime gives world units per second; ±4 are custom centre bounds, not automatically camera edges; adjust camera and sprite size or derive radius-aware bounds if visual containment is required. 重置帧直接返回，下一帧恢复移动。 Reset returns immediately in the reset frame; movement resumes next frame. 两套实际引擎未在本次执行。 Neither implementation was executed in the actual engine during archival. 按七项要求评分，测试分必须有实测证据。 Grade by the seven requirements, and give test points only for actual evidence.

状态实验静态答案 / Controller static trace: x=55,70,70 (paused / 暂停),85 (resumed / 恢复); velocity=15 throughout / 速度始终15。

### Seven-course recall references / 七科回忆参考

Programming: 封装控制状态访问，多态让同一操作有不同实现。 Encapsulation controls access to state; polymorphism allows different implementations of a common operation.

Data Science: 相关可由混杂等解释，因果需更多证据与假设。 Association can be explained by confounding or other causes; causal inference requires additional evidence and assumptions.

Creative Programming: setup初始化一次，draw通常重复。 setup runs once per sketch start; draw normally repeats.

Project I: 事件修改状态，更新及绘制读取状态。 Event handlers modify state; update and render read it.

Visual Ergonomics: 接近原则将相邻元素分组，降低理解成本。 Proximity groups nearby elements and reduces effort to understand relationships.

Digital Aesthetics: 视觉形式、交互、时间性、参与和意义共同塑造体验。 Visual form, interaction, temporality, participation and meaning together influence experience.

Cyberculture: 排序改变可见性，可能提升相关性也可能集中注意力强化偏好。 Ranking changes visibility, potentially improving relevance but also concentrating attention and reinforcing preferences.

### Evening quiz / 晚间测验

1. B — The usual unbiased variance estimator for iid samples uses n−1. / 独立同分布样本的常用无偏估计使用n−1。

2. C — pop restores the state saved by push. / pop恢复push保存的状态。

3. A — Virtual methods and overrides enable runtime dispatch. / 虚方法与重写支持运行时分派。

4. B — Spatial proximity influences grouping. / 空间接近影响分组。

5. C — Output becomes input again. / 输出再次成为输入。

每题4分，共20。 Four points per correct answer; total 20. 三项独立20分，目标各≥14，等权平均仅学习诊断非官方成绩。 Each of morning, project and evening has its own 20-point scale. Target ≥14 per part; equal-weight average is an informal diagnostic only, not a school grade.
