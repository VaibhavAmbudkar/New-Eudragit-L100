import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    'font.size': 13, 'axes.labelsize': 15, 'axes.titlesize': 16,
    'xtick.labelsize': 12.5, 'ytick.labelsize': 12.5, 'legend.fontsize': 12,
    'font.family': 'sans-serif', 'font.sans-serif': ['DejaVu Sans'],
    'axes.linewidth': 1.3, 'xtick.major.width': 1.3, 'ytick.major.width': 1.3,
    'xtick.major.size': 5, 'ytick.major.size': 5,
})

BLUE = "#2C5F8A"; ORANGE = "#D96C3B"

# ---- errors [acid, intestinal]; None = still to be calculated ----
water_e = [87.25, 5.2]          # (B) acid: from earlier manuscript (925.71 +/- 87.25); intestinal: block SE
dtec_e  = [0.036, 0.125]        # (E) SE over 18 molecules, same calculation as plotted values
coul_e, lj_e = [120, 48], [22, 25]   # (D) gmx energy Err.Est
rg_e, sep_e = [0.03, 0.025], [0.84, 0.24]   # (A), (C): as in the original script

def pct_err(a, b, sa, sb):      # error of 100*(b-a)/a by propagation
    return 100*abs(b/a)*np.sqrt((sa/a)**2 + (sb/b)**2)
cond = ["Acid\n(gastric)", "Intestinal\n(ionized)"]
x = [0, 1]

fig, axes = plt.subplots(2, 3, figsize=(15, 9.5))
fig.subplots_adjust(left=0.06, right=0.98, top=0.92, bottom=0.08, hspace=0.32, wspace=0.30)

def bars(ax, vals, ylabel, title, fmt, ymax, errs=None, pct=True):
    b = ax.bar(x, vals, width=0.55, color=[BLUE, ORANGE], edgecolor='black',
               linewidth=1.3, yerr=errs, capsize=7 if errs else 0,
               error_kw=dict(lw=1.5) if errs else {})
    for xi, v in zip(x, vals):
        off = (np.nan_to_num(errs[xi]) if errs else 0) + ymax*0.02
        ax.text(xi, v+off if v>=0 else v-off*3, fmt.format(v), ha='center',
                va='bottom' if v>=0 else 'top', fontsize=12.5, fontweight='bold')
    ax.set_xticks(x); ax.set_xticklabels(cond)
    ax.set_ylabel(ylabel); ax.set_title(title, loc='left', fontweight='bold')
    ax.grid(alpha=0.2, axis='y')
    if ymax>0: ax.set_ylim(0, ymax)
    if pct and vals[0]!=0:
        p = (vals[1]-vals[0])/abs(vals[0])*100
        ax.text(0.5, 0.93, f"{'+' if p>=0 else ''}{p:.0f}%", transform=ax.transAxes,
                ha='center', va='top', fontsize=15, fontweight='bold', color=ORANGE)

# A: per-chain Rg
bars(axes[0,0], [0.758, 1.015], "Per-chain $R_g$ (nm)", "(A) Chain size",
     "{:.3f}", 1.25, errs=[0.03, 0.025])
# B: water uptake
bars(axes[0,1], [925, 1501], "Water within 0.5 nm", "(B) Hydration",
     "{:.0f}", 1750, errs=water_e)
# C: inter-chain distance
bars(axes[0,2], [4.187, 5.464], "Inter-chain distance (nm)", "(C) Separation",
     "{:.2f}", 6.6, errs=[0.84, 0.24])
# B: expanded y-axis so both error bars show; break marks show the axis does not start at 0
ax = axes[0,1]; ax.set_ylim(750, 1600)
for yy in (0.035, 0.065):
    ax.plot([-0.025, 0.025], [yy-0.012, yy+0.012], transform=ax.transAxes, color='black', lw=1.3, clip_on=False)

# D: Coul-SR / LJ-SR, one zoomed axis per value so each error bar is visible
ax = axes[1,0]; ax.axis('off')
ax.set_title("(D) Electrostatic driver", loc='left', fontweight='bold')
panels = [("Acid Coul-SR", -6779, coul_e[0], "#4C72B0"), ("Intestinal Coul-SR", -27854, coul_e[1], "#4C72B0"),
          ("Acid LJ-SR", -1229, lj_e[0], "#DD8452"), ("Intestinal LJ-SR", 1072, lj_e[1], "#DD8452")]
for k, (name, v, e, c) in enumerate(panels):
    m = ax.inset_axes([0.10 + 0.55*(k % 2), 0.55 if k < 2 else 0.07, 0.35, 0.33])
    m.errorbar([0], [v], yerr=[e], fmt='o', ms=7, color=c, ecolor='black', capsize=8, lw=1.8)
    m.set_xlim(-1, 1); m.set_xticks([]); m.set_ylim(v-2.2*e, v+2.2*e)
    m.set_yticks([v-e, v, v+e]); m.tick_params(labelsize=10)
    m.set_title(name, fontsize=11); m.grid(alpha=0.2, axis='y')
ax.text(-0.14, 0.48, "Polymer\u2013solvent energy (kJ/mol)", rotation=90, va='center', ha='center',
        transform=ax.transAxes, fontsize=13)
ax.text(0.5, -0.06, "Coul 4.1\u00d7 stronger", transform=ax.transAxes,
        ha='center', fontsize=12.5, fontweight='bold', color="#4C72B0")
# E: TEC diffusion
bars(axes[1,1], [0.053, 0.556], "D(TEC) ($\\times10^{-5}$ cm$^2$/s)", "(E) Plasticizer mobility",
     "{:.3f}", 0.85, errs=dtec_e, pct=False)
axes[1,1].text(0.5, 0.93, "10\u00d7 faster", transform=axes[1,1].transAxes,
        ha='center', va='top', fontsize=15, fontweight='bold', color=ORANGE)
# F: summary of % changes
ax = axes[1,2]
metrics = ["$R_g$", "Water", "Sep.", "Coul", "D(TEC)"]
changes = [34, 62, 30, 311, 950]  # % changes; Coul (6779->27854)=311%, D 0.053->0.556=950%
colors = [ORANGE]*3 + ["#4C72B0", "#2E8B57"]
errs_f = [pct_err(0.758, 1.015, *rg_e),
          0,   # water bar: waits until both (B) errors are the same kind
          pct_err(4.187, 5.464, *sep_e),
          pct_err(6779, 27854, *coul_e),
          pct_err(0.053, 0.556, *dtec_e) if dtec_e else 0]
for k, (v, e) in enumerate(zip(changes[::-1], errs_f[::-1])):
    ax.barh(k, v, color=colors[::-1][k], edgecolor='black', linewidth=1.2)
    if e: ax.errorbar(v, k, xerr=e, fmt='none', ecolor='black', capsize=5, lw=1.5)
ax.set_yticks(range(5)); ax.set_yticklabels(metrics[::-1])
for i,(m,c) in enumerate(zip(metrics[::-1], changes[::-1])):
    ax.text(c+errs_f[::-1][i]+15, i, f"+{c}%", va='center', fontsize=12, fontweight='bold')
ax.set_xlabel("Change on ionization (%)")
ax.set_title("(F) Summary", loc='left', fontweight='bold')
ax.set_xlim(0, max(1100, 950+errs_f[-1]+180)); ax.grid(alpha=0.2, axis='x')

fig.suptitle("Phase 3: Acid \u2192 Intestinal pH-switch (5-chain L100 film)",
             fontsize=17, fontweight='bold', y=0.98)
fig.text(0.5, 0.01, "Draft: (B) error types differ; (E) values not corrected for periodic boundaries",
         ha='center', color='red', fontsize=12)
fig.savefig("figure08_revised.png", dpi=300, bbox_inches='tight', facecolor='white')
print("saved figure08_revised.png")
