"""Supplementary practice; Python is not a confirmed examination tool."""
from statistics import mean, median, pvariance, variance
from math import sqrt

def ols(x, y):
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("need paired data")
    mx, my = mean(x), mean(y)
    den = sum((v-mx)**2 for v in x)
    if den == 0:
        raise ValueError("constant x")
    b = sum((a-mx)*(v-my) for a,v in zip(x,y))/den
    return my-b*mx,b

def posterior(prior, sensitivity, false_positive):
    total=prior*sensitivity+(1-prior)*false_positive
    if total == 0:
        raise ValueError("undefined conditional probability")
    return prior*sensitivity/total

if __name__ == "__main__":
    x=[2,4,6,8,10]
    assert mean(x)==6 and median(x)==6
    assert pvariance(x)==8 and variance(x)==10
    assert ols([1,2,3],[2,4,6])==(0,2)
    assert abs(posterior(.01,.9,.05)-.153846153846)<1e-9
    print("mean",mean(x),"population SD",sqrt(pvariance(x)))
