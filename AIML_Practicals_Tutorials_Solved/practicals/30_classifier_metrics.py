"""Exp 30: Accuracy, precision, recall, F1 and confusion matrix."""
def metrics(tp,tn,fp,fn):
    total=tp+tn+fp+fn
    accuracy=(tp+tn)/total if total else 0
    precision=tp/(tp+fp) if tp+fp else 0
    recall=tp/(tp+fn) if tp+fn else 0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0
    return {"accuracy":accuracy,"precision":precision,"recall":recall,"f1":f1}
if __name__ == "__main__":
    values=metrics(tp=40,tn=50,fp=5,fn=5)
    print("Confusion matrix [[TN, FP], [FN, TP]] = [[50, 5], [5, 40]]")
    for name,value in values.items(): print(f"{name.title()}: {value:.3f} ({value*100:.1f}%)")
