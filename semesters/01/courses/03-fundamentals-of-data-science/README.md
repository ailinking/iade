# Fundamentals of Data Science

2.5 ECTS · FUC name: Data Science Fundamentals / Fundamentos da Ciência de Dados

[Semester index](../../README.md) · [Assessment](../../assessment.md) · [Practice](practice.md) · [Solutions](solutions.md)

**学习说明：** 下文为根据 FUC 教学范围编写的原创复习笔记与补充示例，并非官方讲义或确认考题。先阅读概念，再独立完成练习，最后用英文复述。

## 1. Data organization and descriptive statistics
定性变量：nominal 无顺序、ordinal 有顺序；定量变量：discrete 离散、continuous 连续。频数表 count/frequency；相对频数 count/n. Bar charts compare categories, histograms show numeric distributions, scatter plots show relationships.

Mean = sum(x)/n; median = middle of sorted data (average middle pair when even); mode = most frequent. Range = max-min. Population variance = sum((x-mu)^2)/N; sample variance = sum((x-xbar)^2)/(n-1). Standard deviation = sqrt(variance). Coefficient of variation = SD/mean, meaningful on ratio scales with nonzero positive mean. Skewness describes asymmetry (positive = longer right tail); kurtosis relates to tail heaviness relative to a reference distribution, not simply peak height.

Example [2,4,6,8,10]: mean=median=6; squared deviations sum=40; population variance=8, SD≈2.828; sample variance=10.

## 2. Regression, correlation and time series
Sample covariance = sum((x-xbar)(y-ybar))/(n-1); Pearson r = covariance/(sx*sy), from -1 to 1 for nonconstant variables. Correlation is not causation. OLS minimizes squared residuals: slope b = sum((x-xbar)(y-ybar))/sum((x-xbar)^2); intercept a = ybar-b*xbar; prediction yhat=a+b*x. Example x=[1,2,3], y=[2,4,6]: b=2, a=0, predict x=4 ->8.

Time series: trend (long-run change), seasonality (repeating calendar pattern), residual (unexplained); additive model Y=T+S+R, multiplicative Y=T*S*R when seasonal amplitude scales with level. Avoid fitting future observations into past predictions.

## 3. Probability and inference
P(A|B)=P(A∩B)/P(B). Bayes: P(A|B)=P(B|A)P(A)/P(B). Discrete random variables have a probability mass function; continuous variables have a density whose integral over a range gives probability. CDF F(x)=P(X<=x). Expected value E[X]=sum(x*p(x)) for discrete X. Var(X)=E[X²]-E[X]². Standardized z=(x-mu)/sigma.

Distribution examples for practice: Bernoulli(p): mean p, variance p(1-p); Binomial(n,p): mean np, variance np(1-p); Normal(mu,sigma²): bell-shaped; standard normal mean0 variance1. Sampling distribution of the mean has SD sigma/sqrt(n) for independent draws; CLT explains approximate normality under suitable conditions. Statistical inference uses sample information to draw uncertain conclusions about a population; distinguish sample statistic from population parameter. Specific distributions examined should follow classroom materials.

## 4. EDA and machine learning
EDA: ask question, inspect data types/missingness, summarize, visualize, investigate anomalies, communicate uncertainty. Data science process: define problem, collect, clean, explore, model, validate, communicate. Split training/test before fitting preprocessing to avoid leakage.
Linear regression predicts numerical targets. SVM classification seeks a separating hyperplane with a large margin (soft margin trades off violations); scaling features often matters. Naive Bayes uses conditional independence of features given class: choose class maximizing P(class)*product P(feature|class). Explain assumptions and limitations rather than memorize buzzwords.

## 5. Visualization
Map variables to visual channels: position, length, size, shape, hue, brightness, orientation. Use position/length for quantitative comparison, hue for unordered categories, ordered luminance for ordered data. Label axes, units, legends and uncertainty; avoid misleading scales. Use the LMS case question for each topic as primary official practice.

Resources: [OpenStax Introductory Statistics](https://openstax.org/details/books/introductory-statistics-2e) · [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html).

## Mastery check
- [ ] Explain each heading in your own words in English.
- [ ] Complete practice without looking at solutions or using AI.
- [ ] Correct errors and retest after 1, 3 and 7 days.
