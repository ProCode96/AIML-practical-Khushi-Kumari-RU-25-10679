"""Exp 27: Min-Max scaling and standardization."""
import math
def min_max(values):
    lo,hi=min(values),max(values)
    return [0.0 if hi==lo else (x-lo)/(hi-lo) for x in values]
def standardize(values):
    mean=sum(values)/len(values); variance=sum((x-mean)**2 for x in values)/len(values); sd=math.sqrt(variance)
    return [0.0 if sd==0 else (x-mean)/sd for x in values]
if __name__ == "__main__":
    x=[10,20,30,40,50]
    print("Min-Max:",min_max(x)); print("Standardized:",standardize(x))
