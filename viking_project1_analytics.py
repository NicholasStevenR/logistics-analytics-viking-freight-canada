"""
viking_project1_analytics.py
HS Classification & Duty Analysis
Employer: Viking Freight Canada
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
def main():
    rng = np.random.default_rng(1372)
    chapters = ["Ch.84","Ch.87","Ch.85","Ch.39","Ch.73","Ch.29","Ch.90","Ch.72"]
    vols = [2200,2080,1620,940,680,420,260,100]
    mfn = [5.5,6.5,6.5,6.5,6.5,0.0,6.5,0.0]
    duty_rev = [v * m/100 * rng.uniform(0.88, 1.12) for v, m in zip(vols, mfn)]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    bars = ax1.bar(chapters, vols, color=[NAVY,TEAL,AMBER,SLATE,RED,NAVY,TEAL,AMBER], alpha=0.82)
    ax1.set_title("HS Classification Volume -- Viking Freight Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax1.set_xlabel("HS Chapter", fontsize=8); ax1.set_ylabel("Shipment Volume (units)", fontsize=8)
    ax1.tick_params(axis="x", labelsize=7); ax1.tick_params(axis="y", labelsize=7)
    for b, v in zip(bars, vols):
        ax1.text(b.get_x()+b.get_width()/2, b.get_height()+25, f"{v:,}", ha="center", fontsize=6.5, color=NAVY)
    ax2.bar(chapters, duty_rev, color=AMBER, alpha=0.80)
    ax2.set_title("Estimated Duty Revenue by HS Chapter", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("HS Chapter", fontsize=8); ax2.set_ylabel("Duty Revenue (CAD)", fontsize=8)
    ax2.tick_params(axis="x", labelsize=7); ax2.tick_params(axis="y", labelsize=7)
    for i, (ch, dr, mr) in enumerate(zip(chapters, duty_rev, mfn)):
        ax2.text(i, dr+8, f"MFN {mr}%", ha="center", fontsize=6, color=SLATE)
    fig.tight_layout(pad=1.5)
    fig.savefig("viking_project1_chart.png", dpi=150, bbox_inches="tight"); plt.close(fig)
if __name__ == "__main__":
    main()
