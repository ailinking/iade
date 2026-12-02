# IADE D04 | 2026-11-29 | Statistics · C# methods · Internet history

Adapted from delivered D04 / 根据已发送 D04 教程改编；课程历史材料未在当日直接核验。

Lisbon local time · 4.5 hours · Target 14/20 / 里斯本时间，目标14/20。

[Daily index / 日索引](../README.md) · [Study plan / 原计划](../../study-plan.md) · [Assessment / 考纲](../../assessment.md) · [Answers / 答案](answers.md) · [Interactive lab / 互动实验](interactive.html) (download and open locally / 下载后本地打开；GitHub Markdown 不执行 JavaScript)。

## Session A — 09:00–11:00 | Fundamentals of Data Science

**Timeline / 学习步骤:** 09:00–09:10 recall；09:10–09:25 types；09:25–09:40 population/sample；09:40–09:55 frequency；09:55–10:00 break；10:00–10:15 charts；10:15–10:30 central tendency；10:30–10:45 lab；10:45–10:55 practice；10:55–11:00 review.

Nominal categories have no inherent order; ordinal categories are ordered without guaranteed equal intervals; discrete quantitative values are countable; continuous values may vary over a range. / 名义无顺序，有序有顺序无等距保证，离散计数，连续测量。
Population is the entire set of interest; sample is a subset. A large biased sample can still misrepresent the population. / 总体是研究全部对象，样本是子集；大样本仍可能偏差。
Synthetic exam scores / 自拟成绩: 8,12,14,12,16,10,14,18,12,14. Sorted 8,10,12,12,12,14,14,14,16,18.
| Score | Count / 频数 | Relative / 相对 | Cumulative / 累积 |
|---:|---:|---:|---:|
|8|1|10%|1|
|10|1|10%|2|
|12|3|30%|5|
|14|3|30%|8|
|16|1|10%|9|
|18|1|10%|10|
Mean = 130/10=13; median=(12+14)/2=13; modes 12,14; range=10. / 均值、中位数、众数、极差。
Bar charts compare categories, histograms represent numerical intervals (unequal widths use frequency density), line charts show time trends, scatterplots show two numeric variables. / 条形、直方、折线、散点图。
Outlier lab: [80,90,100,110,140] vs last value 1000. Change the last value in interactive.html. Mean responds to every value; median depends on rank. / 改变末值观察均值和中位数。
**Independent exercise / 独立练习:** 20,25,20,30,35,25,20,45. Classify data, frequency and relative frequency table, mean, median/mode; replace45 with200 and explain effect. / 类型、频数、均值中位众数，替换异常值。

---

## Session B — 14:00–15:30 | Fundamentals of Data Science + Fundamentals of Programming

**Timeline / 学习步骤:** 14:00–14:10 dispersion；14:10–14:25 calculations；14:25–14:35 methods；14:35–14:50 coding；14:50–14:55 break；14:55–15:10 run/debug；15:10–15:25 independent；15:25–15:30 review.

Variance measures squared deviation from the mean. Population divides by N; the usual unbiased sample variance estimator divides by n−1 under appropriate assumptions. Standard deviation is the square root, in original units. / 方差衡量平方偏差；总体除N，通常样本估计除n−1；标准差单位与原数据一致。
Worked example / 手算: [2,4,6,8,10], mean6, deviations −4,−2,0,2,4; squares 16,4,0,4,16; sum40. Population variance 8, SD 2.828; sample variance10, SD3.162.
Methods are named reusable blocks; parameters are declared inputs, arguments are supplied values, return type describes result. / 方法可复用；形参定义输入，实参传入数值，返回类型定义结果。
```csharp
using System;
double[] scores={2,4,6,8,10};
Console.WriteLine($"Mean: {Mean(scores):F3}");
Console.WriteLine($"Population variance: {Variance(scores,false):F3}");
Console.WriteLine($"Sample variance: {Variance(scores,true):F3}");
Console.WriteLine($"Population SD: {SD(scores,false):F3}");
Console.WriteLine($"Sample SD: {SD(scores,true):F3}");
static double Mean(double[] values){
 if(values.Length==0)throw new ArgumentException("Empty dataset");
 double sum=0;foreach(double v in values)sum+=v;return sum/values.Length;
}
static double Variance(double[] values,bool sample){
 if(values.Length==0||(sample&&values.Length<2))throw new ArgumentException("Insufficient data");
 double mean=Mean(values),ss=0;foreach(double v in values){double d=v-mean;ss+=d*d;}
 return ss/(sample?values.Length-1:values.Length);
}
static double SD(double[] values,bool sample)=>Math.Sqrt(Variance(values,sample));
```
Run using dotnet console, compare expected values with hand calculation. / 运行并核对。
**Independent / 独立:** Implement Median(double[]) without mutating input, Range(double[]), empty-input guard. Tests: [8,2,6,4,10]→6,8; [4,8,2,6]→5,6; [7]→7,0. / 独立实现中位数和极差。

---

## Session C — 20:00–21:00 | Cyberculture

**Timeline / 学习步骤:** 20:00–20:10 history；20:10–20:20 TCP/IP；20:20–20:30 Internet vs Web；20:30–20:40 platform culture；20:40–20:50 essay；20:50–21:00 quiz.

Timeline / 时间线: 1969 ARPANET; 1970s internetworking; 1983 TCP/IP transition; 1989–1991 early Web; 1990s commercial access; 2000s participatory web; 2010s– platform society. Phases overlap. / 阶段重叠。
Packet switching divides information into packets routed through networks. IP provides addressing and best-effort delivery; TCP provides a reliable ordered byte stream, while UDP is another transport protocol. / 分组交换路由数据包；IP尽力交付，TCP可靠有序字节流，UDP是另一传输协议。
Internet is the infrastructure of interconnected networks; Web is an information system built on it (HTTP, URLs, hypertext). SSH/email also use the Internet without necessarily using the Web. / 互联网是基础设施，万维网是运行其上的信息系统。
Participatory culture allows users to create/share content; network effects can increase service value; platform power shapes visibility through ranking and governance. / 参与文化、网络效应、平台权力。
```mermaid
flowchart LR
 A["User action / 用户行为"] --> B["Data / 数据"] --> C["Ranking / 排序"] --> D["Exposure / 曝光"] --> A
```
**Independent essay / 独立论述:** 100–150 English words explaining Internet vs Web and how platforms transform passive consumption into participation; discuss limits of autonomy. / 定义、历史、案例、批判分析。 [Internet Society](https://www.internetsociety.org/internet/history-internet/brief-history-internet/) · [CERN](https://home.cern/science/computing/birth-web)

## Daily assessment / 每日测验

Answer independently before opening answers.md. / 先独立完成再看答案。

1. Continuous variable? / 连续变量？
   - A. Server count
   - B. Operating system
   - C. Response time
2. Median of 2,4,6,8?
   - A. 4
   - B. 5
   - C. 6
3. 3 of 12 frequency %? / 相对频数？
   - A. 20%
   - B. 25%
   - C. 30%
4. Sample variance n=5, SS=40?
   - A. 8
   - B. 10
   - C. 40
5. SD is? / 标准差？
   - A. Variance squared
   - B. Square root of variance
   - C. Always mean
6. C# 7/2?
   - A. 3
   - B. 3.5
   - C. 4
7. Internet and Web identical? / 完全相同？
   - A. True
   - B. False
8. Clicks alter future recommendations? / 点击影响推荐？
   - A. Feedback loop
   - B. Packet switching
   - C. Mean

## End-of-day / 结束验收

Save independent code/calculations, English written response, test evidence and error log locally. Mark corresponding tasks manually only after completion. / 保存代码、手算、英文论述、运行证据与错题；完成后手动勾选对应学习任务。

Review D−1 and D−3 when within study cycle; D−7 starts D08. Recall without notes, retest incorrect questions, target 14/20; do not infer mastery from reading. / 周期内回忆前1/3天，D08起前7天；闭卷重做，未达标补弱。

Error log / 错题模板: Question → My answer → Root cause → Correction → Retest. / 原题→我的答案→原因→修正→重测。

## References and limitations / 资料与限制

[Fundamentals of Programming](../../courses/01-fundamentals-of-programming/README.md) · [Fundamentals of Data Science](../../courses/03-fundamentals-of-data-science/README.md) · [Cyberculture](../../courses/05-cyberculture/README.md). Original course PDFs and private messages are not republished. Code examples are expected to run with the specified environments but not executed in this archival operation; interactive HTML is an original portable reconstruction, not an actual runtime. Historical task completion is not inferred. / 不公开原始讲义及私人消息；代码未实际运行；互动网页为移植版模拟器；不推断学习完成状态。
