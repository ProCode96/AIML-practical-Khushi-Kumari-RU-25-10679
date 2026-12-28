"""Exp 21: Categorical Naive Bayes classifier from a tiny dataset."""
data=[("sunny","hot","no"),("sunny","mild","no"),("rainy","mild","yes"),("cloudy","cool","yes"),("rainy","cool","yes"),("sunny","cool","no")]
def train(rows):
    classes=sorted({r[-1] for r in rows}); model={}
    for c in classes:
        subset=[r for r in rows if r[-1]==c]; model[c]={"prior":len(subset)/len(rows),"features":[]}
        for col in range(len(rows[0])-1):
            vals={r[col] for r in rows}; model[c]["features"].append({v:(sum(r[col]==v for r in subset)+1)/(len(subset)+len(vals)) for v in vals})
    return model
def predict(model, sample):
    scores={c:m["prior"] for c,m in model.items()}
    for c,m in model.items():
        for i,v in enumerate(sample): scores[c]*=m["features"][i].get(v,1e-6)
    return max(scores,key=scores.get),scores
if __name__ == "__main__":
    model=train(data); print("Prediction:",predict(model,("rainy","cool"))[0])
