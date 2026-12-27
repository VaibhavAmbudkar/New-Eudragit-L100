# Figure 5 (revised). Run: python3 figure05_revised.py
# Error bars: A, B as in the original script; C, D = SE of five block means; E = gmx energy Err.Est.
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    'font.size': 14, 'axes.labelsize': 15, 'axes.titlesize': 16,
    'xtick.labelsize': 13, 'ytick.labelsize': 13, 'legend.fontsize': 12,
    'font.family': 'sans-serif', 'font.sans-serif': ['DejaVu Sans'],
    'axes.linewidth': 1.4, 'xtick.major.width': 1.4, 'ytick.major.width': 1.4,
    'xtick.major.size': 6, 'ytick.major.size': 6,
})

BLUE="#2C5F8A"; RED="#C0392B"; GREEN="#2E8B57"; PURPLE="#7D3C98"

conc  = [12.9, 22.9, 30.8, 37.2]
rg    = [1.494, 1.573, 2.267, 2.269]; rg_sd = [0.293, 0.297, 0.118, 0.235]
diff  = [0.191, 0.409, 0.402, 0.367]; diff_sd = [0.12, 0.09, 0.05, 0.11]
fv    = [42.909, 43.013, 42.956, 42.958]   # gmx freevolume rerun, 3001 frames
fv_sd = [0.001, 0.002, 0.002, 0.002]       # SE of five block means
hb    = [0.0133, 0.0432, 0.0299, 0.1096]
coul  = [-0.39, -1.59, -1.40, -2.71]
lj    = [-1.26, -6.97, -2.57, -7.35]
coul_e = [0.24, 0.99, 0.89, 1.5]   # gmx energy Err.Est.
lj_e   = [0.86, 3.5, 1.6, 4.9]     # gmx energy Err.Est.

fig = plt.figure(figsize=(16, 9.5))
gs = fig.add_gridspec(2, 3, hspace=0.38, wspace=0.30)

def style(ax, title):
    ax.set_xlabel("TEC concentration (% w/w)")
    ax.set_title(title, loc='left', fontweight='bold')
    ax.set_xlim(8, 42); ax.grid(alpha=0.25)

# (A) Rg
ax = fig.add_subplot(gs[0,0])
ax.errorbar(conc, rg, yerr=rg_sd, fmt='o-', color=BLUE, lw=2.2, ms=10,
            markeredgecolor='white', markeredgewidth=1.4, capsize=6, ecolor='#555')
ax.set_ylabel("L100 chain $R_g$ (nm)"); style(ax, "(A)")

# (B) diffusion
ax = fig.add_subplot(gs[0,1])
ax.errorbar(conc, diff, yerr=diff_sd, fmt='s-', color=RED, lw=2.2, ms=10,
            markeredgecolor='white', markeredgewidth=1.4, capsize=6, ecolor='#555')
ax.set_ylabel("TEC diffusion coeff. ($10^{-5}$ cm$^2$/s)"); style(ax, "(B)")

# (C) free volume (errors are tiny: zoomed axis, small markers, bars drawn on top)
ax = fig.add_subplot(gs[0,2])
ax.plot(conc, fv, 'D-', color=GREEN, lw=1.4, ms=4, zorder=2)
ax.errorbar(conc, fv, yerr=fv_sd, fmt='none', ecolor='black', elinewidth=1.2,
            capsize=7, capthick=1.0, zorder=3)
ax.set_ylabel("Free volume fraction (%)"); ax.set_ylim(42.89, 43.03); style(ax, "(C)")

# (D) TEC-COO- H-bonds
ax = fig.add_subplot(gs[1,0])
ax.errorbar(conc, hb, yerr=[0.0081, 0.0314, 0.0185, 0.0754], fmt='^-', color=PURPLE, lw=2.2, ms=10,
            markeredgecolor='white', markeredgewidth=1.4, capsize=6, ecolor='#555')
ax.set_ylabel("TEC\u2013COO$^-$ H-bonds / frame"); style(ax, "(D)")

# (E) Coul-SR / LJ-SR decomposition
ax = fig.add_subplot(gs[1,1:])
w = 3.0
xa = np.array(conc)
ax.bar(xa-1.6, coul, width=w, yerr=coul_e, capsize=6, color="#4C72B0", edgecolor='black', linewidth=1.2, label="Coul-SR")
ax.bar(xa+1.6, lj, width=w, yerr=lj_e, capsize=6, color="#DD8452", edgecolor='black', linewidth=1.2, label="LJ-SR")
ax.set_ylabel("Polymer\u2013TEC energy (kJ/mol)")
ax.axhline(0, color='black', lw=0.9)
ax.legend(frameon=True, framealpha=0.95, edgecolor='#CCCCCC')
style(ax, "(E)")

fig.suptitle("Phase 1: TEC concentration series on a single L100 chain",
             fontsize=17, fontweight='bold', y=0.98)
fig.text(0.5, 0.005, "Internal record only. C, D: standard error of five block means. E: GROMACS error estimates.",
         ha="center", fontsize=13, color=RED)
fig.savefig("figure05_revised.png", dpi=300, bbox_inches='tight', facecolor='white')
print("saved figure05_revised.png")
