"""Load sales data, calculate KPIs and render a four-chart Python dashboard."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

ROOT = Path(__file__).resolve().parent
def load_data():
    df = pd.read_csv(ROOT / "data" / "retail_sales.csv", parse_dates=["Date"])
    assert df["OrderID"].is_unique
    assert ((df.Quantity * df.UnitPriceUSD * (1-df.Discount) - df.RevenueUSD).abs() < .01).all()
    return df

def main():
    df = load_data()
    rev = df.RevenueUSD.sum()
    profit = df.ProfitUSD.sum()
    monthly = df.groupby(df.Date.dt.to_period("M")).RevenueUSD.sum()
    category = df.groupby("Category").RevenueUSD.sum().sort_values()
    region = df.groupby("Region").RevenueUSD.sum().sort_values()
    products = df.groupby("Product").ProfitUSD.sum().nlargest(5).sort_values()
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.spines.top":False,"axes.spines.right":False,"axes.spines.left":False,"axes.spines.bottom":False,"axes.labelcolor":"#475569","xtick.color":"#475569","ytick.color":"#475569"})
    fig, axes = plt.subplots(2,2,figsize=(15,9),facecolor="#f1f5f9")
    fig.subplots_adjust(left=.12,right=.94,top=.70,bottom=.10,hspace=.50,wspace=.43)
    fig.text(.045,.94,"Retail sales performance",fontsize=30,weight="bold",color="#14243b")
    fig.text(.045,.90,"JAN – DEC 2025  |  Synthetic classroom dataset  |  USD",fontsize=12,color="#475569")
    kpis=[("TOTAL REVENUE",f"${rev:,.0f}"),("TOTAL PROFIT",f"${profit:,.0f}"),("ORDERS",f"{len(df):,}"),("PROFIT MARGIN",f"{profit/rev:.1%}")]
    for x,(label,val) in zip([.045,.29,.535,.78],kpis):
        fig.text(x,.84,label,fontsize=10,color="#475569",weight="bold")
        fig.text(x,.785,val,fontsize=24,weight="bold",color="#0c766e")
    def setup(ax,title):
        ax.set_facecolor("#f1f5f9")
        ax.set_title(title,loc="left",fontsize=15,weight="bold",color="#14243b",pad=14)
        ax.tick_params(length=0)
        ax.set_axisbelow(True)
    fmt=mticker.FuncFormatter(lambda x,_: f"${x/1000:g}k")
    ax=axes[0,0]; setup(ax,"Monthly revenue")
    ax.plot(range(12),monthly.values,marker="o",color="#0c766e",linewidth=2.8)
    ax.fill_between(range(12),monthly.values,alpha=.12,color="#0c766e")
    ax.set_xticks(range(12),[p.strftime("%b") for p in monthly.index])
    ax.yaxis.set_major_formatter(fmt); ax.grid(axis="y",color="#dbe3ec"); ax.set_ylim(0,max(monthly)*1.17)
    def horizontal(ax,series,title,color):
        setup(ax,title)
        bars=ax.barh(series.index,series.values,color=color,height=.55)
        ax.set_xlim(0,max(series)*1.30); ax.xaxis.set_major_formatter(fmt); ax.grid(axis="x",color="#dbe3ec")
        ax.bar_label(bars,labels=[f"${v:,.0f}" for v in series],padding=5,color="#14243b",fontsize=10)
    horizontal(axes[0,1],category,"Revenue by category","#0c766e")
    horizontal(axes[1,0],region,"Revenue by region","#4779a5")
    horizontal(axes[1,1],products,"Top 5 products by profit","#0c766e")
    fig.text(.045,.025,f"Leading category: {category.idxmax()}  •  Highest-revenue region: {region.idxmax()}  •  Best month: {monthly.idxmax().strftime('%B')}",fontsize=11,color="#475569")
    fig.savefig(ROOT/"charts"/"Retail_Sales_Dashboard.png",dpi=160,facecolor=fig.get_facecolor())
    plt.close(fig)
    summary=f"""# Sales analysis results
- Total revenue: ${rev:,.2f}
- Total profit: ${profit:,.2f}
- Orders: {len(df)}
- Profit margin: {profit/rev:.2%}
- Best month: {monthly.idxmax().strftime('%B')} (${monthly.max():,.2f})
- Highest revenue category: {category.idxmax()} (${category.max():,.2f})
- Highest revenue region: {region.idxmax()} (${region.max():,.2f})
- Most profitable product: {products.idxmax()} (${products.max():,.2f})

These are findings from synthetic sample data, not a real retailer.
"""
    (ROOT/"RESULTS.md").write_text(summary)
    print(summary)

if __name__ == "__main__":
    main()
