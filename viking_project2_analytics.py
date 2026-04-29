"""
viking_project2_analytics.py
Shipment Volume & OTD Analysis
Employer: Viking Freight Canada
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
def main():
    rng = np.random.default_rng(1373)
    months = np.arange(1, 25); xlabels = [f"M{i}" for i in range(1, 25)]
    base_vol = 395; slope = 2.7
    volume = np.clip(base_vol + slope * months + rng.normal(0, 18, 24), 300, 560).astype(int)
    base_otd = 93.9
    otd = np.clip(base_otd + rng.normal(0, 0.72, 24) + np.sin(np.linspace(0, 2*np.pi, 24)) * 0.9, 90.0, 97.5)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    ax1.bar(months, volume, color=NAVY, alpha=0.78)
    ax1.set_title("Shipment Volume -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
    ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Shipments", fontsize=8)
    ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
    pv = np.argmax(volume)
    ax1.annotate(f"Peak M{pv+1}: {volume[pv]}", xy=(months[pv], volume[pv]),
        xytext=(months[pv]-5, volume[pv]+18), fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    ax2.plot(months, otd, color=TEAL, linewidth=2, marker="o", markersize=3)
    ax2.axhline(base_otd, color=SLATE, linestyle="--", linewidth=1, label=f"Base {base_otd}%")
    ax2.set_title("On-Time Delivery Rate -- Viking Freight Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("OTD (%)", fontsize=8)
    ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7)
    ax2.set_ylim(89, 98); ax2.legend(fontsize=7)
    po = np.argmax(otd); lo = np.argmin(otd)
    ax2.annotate(f"Peak M{po+1}: {otd[po]:.2f}%", xy=(months[po], otd[po]),
        xytext=(months[po]-5, otd[po]+0.5), fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))
    ax2.annotate(f"Dip M{lo+1}: {otd[lo]:.2f}%", xy=(months[lo], otd[lo]),
        xytext=(months[lo]+1, otd[lo]-0.7), fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    fig.tight_layout(pad=1.5)
    fig.savefig("viking_project2_chart.png", dpi=150, bbox_inches="tight"); plt.close(fig)
if __name__ == "__main__":
    main()
