# Fundamentals of Programming

5 ECTS · FUC name: Programming Fundamentals / Fundamentos da Programação

[Semester index](../../README.md) · [Assessment](../../assessment.md) · [Practice](practice.md) · [Solutions](solutions.md)

**学习说明：** 下文为根据 FUC 教学范围编写的原创复习笔记与补充示例，并非官方讲义或确认考题。先阅读概念，再独立完成练习，最后用英文复述。

## 1. Algorithms, data and control flow
算法是明确的有限步骤；程序是算法在编程语言中的实现。C# uses static types: int, float, double, bool, char, string. A constant cannot be reassigned; enum describes named discrete options. Distinguish integer division (5/2 = 2) from floating-point division (5.0/2 = 2.5). Comparison yields bool; && and || short-circuit.

```csharp
enum State { Idle, Running }
int score = 72;
const int Pass = 50;
string grade = score >= Pass ? "pass" : "fail";
for (int i = 0; i < 3; i++) Console.WriteLine(i);
```
if/else handles arbitrary conditions; switch selects discrete cases. while checks before iteration, do-while after. for is useful with a counter, foreach traverses values. Trace variables on paper, including zero iterations and boundaries.

## 2. Collections and methods
数组固定长度，List 可增长，Dictionary 根据 key 查找。索引从0开始；二维数组用 a[row,col]。Use TryGetValue when a key may be absent. Method signature includes name and parameter types; return type describes output. Avoid integer division and empty-array errors.

```csharp
static double Average(int[] values) {
    if (values.Length == 0) throw new ArgumentException("empty");
    double sum = 0;
    foreach (int value in values) sum += value;
    return sum / values.Length;
}
```

## 3. Object-oriented programming
Class = blueprint; object = instance. Encapsulation protects internal state via controlled methods; abstraction exposes essential behaviour; inheritance specializes a base class; polymorphism lets a base-class reference invoke derived behaviour.

```csharp
class Shape { public virtual double Area() => 0; }
class Square : Shape {
    private readonly double side;
    public Square(double s) { side = s; }
    public override double Area() => side * side;
}
Shape shape = new Square(3); // Area() returns 9
```
Composition is an alternative to inheritance; choose based on actual relationships.

## 4. Unity basics
Scene contains GameObjects and Components. MonoBehaviour Start initializes; Update runs each frame. Transform stores position, rotation, scale. Color uses RGBA, alpha 0 transparent, 1 opaque (material must support transparency). Use Time.deltaTime for frame-rate-independent movement. The example uses Unity's legacy Input API; verify input system configured by lecturer.

```csharp
using UnityEngine;
public class Move : MonoBehaviour {
    public float speed = 3f;
    void Update() {
        float h = Input.GetAxisRaw("Horizontal");
        transform.Translate(Vector3.right * h * speed * Time.deltaTime);
    }
}
```

## 5. ASCII image conversion practice
Pixel brightness -> index into a ramp such as " .:-=+*#%@". For normalized brightness b in [0,1], index = floor(b*(ramp.Length-1)). Traverse rows and columns, build a text line, output rows. In Unity Color.grayscale supplies a brightness value; distinguish image orientation and clamp out-of-range values. The FUC mentions image-to-ASCII as coursework, not a confirmed final exam question.

Resources: [Microsoft C# guide](https://learn.microsoft.com/en-us/dotnet/csharp/) · [Unity Manual](https://docs.unity3d.com/Manual/).

## Mastery check
- [ ] Explain each heading in your own words in English.
- [ ] Complete practice without looking at solutions or using AI.
- [ ] Correct errors and retest after 1, 3 and 7 days.
