"""Analyze the public seaborn tips dataset and generate a restaurant sales dashboard."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

ROOT = Path(__file__).resolve().parent

def main():
    df = pd.read_csv(ROOT / "data" / "restaurant_bills.csv")
    required = ["total_bill", "tip", "day", "time", "size"]
    missing = int(df[required].isna().sum().sum())
    if missing:
        raise ValueError("Missing values in required fields")
    assert (df.total_bill > 0).all() and (df.tip >= 0).all() and (df["size"] > 0).all()
    df["tip_pct"] = df.tip / df.total_bill * 100
    sales = df.total_bill.sum()
    day = df.groupby("day").total_bill.sum().reindex(["Thur","Fri","Sat","Sun"])
    time = df.groupby("time").total_bill.agg(["sum","mean","count"]).reindex(["Lunch","Dinner"])
    size = df.groupby("size").total_bill.mean()
    fig, axs = plt.subplots(2,2,figsize=(14,8.5),facecolor="#f1f5f9")
    fig.subplots_adjust(left=.09,right=.95,top=.71,bottom=.11,hspace=.55,wspace=.33)
    fig.text(.045,.94,"Restaurant sales & tipping",fontsize=30,weight="bold",color="#14243b")
    fig.text(.045,.9,"Public seaborn tips dataset  |  244 observed dining bills  |  USD",fontsize=12,color="#475569")
    for x,label,value in zip([.045,.29,.535,.78],["TOTAL BILL VALUE","AVERAGE BILL","PARTIES","WEIGHTED TIP RATE"],[f"${sales:,.2f}",f"${df.total_bill.mean():.2f}",str(len(df)),f"{df.tip.sum()/sales:.1%}"]):
        fig.text(x,.84,label,fontsize=10,weight="bold",color="#475569")
        fig.text(x,.785,value,fontsize=23,weight="bold",color="#0c766e")
    def setup(ax,title):
        ax.set_facecolor("#f1f5f9"); ax.set_title(title,loc="left",fontsize=14,weight="bold",pad=12)
        for spine in ax.spines.values(): spine.set_visible(False)
        ax.tick_params(length=0); ax.set_axisbelow(True); ax.grid(axis="y",alpha=.24)
    def bar(ax,series,title):
        setup(ax,title)
        bars=ax.bar(series.index.astype(str),series.values,color="#0c766e",width=.57)
        ax.set_ylim(0,series.max()*1.22); ax.bar_label(bars,labels=[f"${x:,.2f}" for x in series.values],padding=5)
        ax.yaxis.set_major_formatter(StrMethodFormatter('${x:,.0f}'))
    bar(axs[0,0],day,"Total bills by day")
    bar(axs[0,1],time["mean"],"Average bill by meal")
    bar(axs[1,0],size,"Average bill by party size")
    ax=axs[1,1]; setup(ax,"Relationship between bill and tip")
    ax.scatter(df.total_bill,df.tip,c="#4779a5",alpha=.55,edgecolors="none")
    ax.set_xlabel("Bill (USD)"); ax.set_ylabel("Tip (USD)")
    fig.text(.045,.025,"Observed sample only; no dates or profit data are available. Source: github.com/mwaskom/seaborn-data (tips.csv).",fontsize=10,color="#475569")
    (ROOT / "charts").mkdir(exist_ok=True)
    fig.savefig(ROOT / "charts" / "Restaurant_Sales_Dashboard.png",dpi=150,facecolor=fig.get_facecolor())
    plt.close(fig)
    summary=f"""# Restaurant sales results
- Bills: {len(df)}
- Total bill value: ${sales:,.2f}
- Average bill: ${df.total_bill.mean():.2f}
- Total tips: ${df.tip.sum():,.2f}
- Weighted tip rate: {df.tip.sum()/sales:.2%}
- Highest total sampled bill value by day: {day.idxmax()} (${day.max():,.2f})
- Higher average meal bill: {time['mean'].idxmax()} (${time['mean'].max():.2f})
- Missing values in analysis fields: {missing}

The public sample describes observed bills, not a full accounting period. Days have unequal sample sizes; total bill value is not profit.
"""
    (ROOT/"RESTAURANT_RESULTS.md").write_text(summary)
    print(summary)

if __name__ == "__main__":
    main()
