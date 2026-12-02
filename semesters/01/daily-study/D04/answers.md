# D04 — Answer key / 答案与评分

Open only after independent work. / 独立作答后查看。

A（20）: discrete quantitative; 20:3 (37.5%),25:2 (25%),30/35/45:1 each (12.5%); sum220 mean27.5, median25 mode20; replace45→200 gives375/8=46.875, median25. Each question4. / 离散定量、频数、均值中位众数、异常值。
B（20）:
```csharp
static double Median(double[] values){
 if(values.Length==0)throw new ArgumentException("Empty dataset");
 double[] sorted=(double[])values.Clone();Array.Sort(sorted);
 int n=sorted.Length,m=n/2;
 return n%2==1?sorted[m]:(sorted[m-1]+sorted[m])/2.0;
}
static double Range(double[] values){
 if(values.Length==0)throw new ArgumentException("Empty dataset");
 double min=values[0],max=values[0];
 foreach(double v in values){if(v<min)min=v;if(v>max)max=v;}
 return max-min;
}
```
Signatures4, median6, range4, empty4, preserve2. / 方法、逻辑、空数组、保留原数组。
C（20）: The Internet connects networks; the Web links resources over that infrastructure. Wikis and social media extend collaborative production and publishing. Participation does not guarantee equal influence: ranking, moderation and incentives shape visibility. / 互联网基础设施，Web资源系统，参与与平台权力并存。Definitions6 history4 example4 critique4 English2.

## Objective quiz / 客观题

1. C — Response time. Measured over a continuum. / 连续测量。
2. B — 5. (4+6)/2=5.
3. B — 25%. 3/12=25%.
4. B — 10. 40/(5−1)=10.
5. B — Square root of variance. SD is square root. / 方差平方根。
6. A — 3. Integer truncation. / 整数截断。
7. B — False. Infrastructure vs information system. / 基础设施与信息系统。
8. A — Feedback loop. Feedback affects exposure. / 反馈影响曝光。

Score proportionally to 20 points (D05–D07 objective section 16 points, written response 4). / 按正确率换算20分（D05–D07客观16，开放4）。
