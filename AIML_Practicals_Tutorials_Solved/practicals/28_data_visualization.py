"""Exp 28: Bar chart, pie chart and histogram. Requires matplotlib."""
import matplotlib.pyplot as plt
categories=["AI","ML","Data Science"]; counts=[30,25,20]
scores=[45,55,60,62,68,70,72,75,80,85,88,90]
fig,ax=plt.subplots(); ax.bar(categories,counts); ax.set_title("Students by Subject"); ax.set_ylabel("Students"); fig.tight_layout(); fig.savefig("bar_chart.png"); plt.close(fig)
fig,ax=plt.subplots(); ax.pie(counts,labels=categories,autopct="%1.1f%%"); ax.set_title("Subject Distribution"); fig.savefig("pie_chart.png"); plt.close(fig)
fig,ax=plt.subplots(); ax.hist(scores,bins=5,edgecolor="black"); ax.set_title("Score Distribution"); ax.set_xlabel("Score"); ax.set_ylabel("Frequency"); fig.tight_layout(); fig.savefig("histogram.png"); plt.close(fig)
print("Saved bar_chart.png, pie_chart.png and histogram.png")
