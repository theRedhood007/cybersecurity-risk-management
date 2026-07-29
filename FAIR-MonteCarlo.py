"""
GHU Cybersecurity Risk Management - Term Project
Task 3: FAIR Monte Carlo Simulation
Risk: Ransomware Attack with Backup Destruction (R4)

FAIR Ontology:
  Annual Loss Exposure (ALE) = Loss Event Frequency (LEF) x Loss Magnitude (LM)
  LEF = Threat Event Frequency (TEF) x Vulnerability (Vuln)

Distributions used: Triangular distributions for best/most-likely/worst estimates.
"""

# hena ben3mel import lel libraries el asasiya
# numpy lel hisabat, matplotlib lel graphs
import numpy as np
import matplotlib
matplotlib.use('Agg')  # backend mesh interactive 3ashan neshtaghal bel server
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# -----------------------------------------------------------------
# Simulation parameters
# -----------------------------------------------------------------

# 3adad el iterations - el project beytlab minimum 1000, e7na 3ameln 10,000
ITERATIONS = 10_000          # well above required 1,000

# seed da bye2men en el results tetshab nafs el 7aga kol mara netshaghal el code
np.random.seed(2025)         # reproducibility

# -----------------------------------------------------------------
# Loss Event Frequency (LEF) - kam mara el event hy7sal fel sana
# -----------------------------------------------------------------
# Rationale: Higher-education sector is a top ransomware target.
# GHU lacks MFA for most users, has no SOC, and demonstrated phishing
# susceptibility (500 credentials harvested last semester).
# Sub-components:
#   TEF  : Triangular(min=1, mode=3, max=6) attempts/year
#   Vuln : Triangular(min=0.40, mode=0.75, max=0.95) probability per attempt
# LEF   = TEF x Vuln  -> simulated below

# TEF = kam mara el attacker byhajem fel sana (min=1, most-likely=3, max=6)
tef  = np.random.triangular(1.0, 3.0,  6.0,  ITERATIONS)   # attempts/year

# Vuln = ehtemal en el hejom yngah (min=40%, most-likely=75%, max=95%)
# 3ali 3ashan: mafesh MFA, mafesh SOC, wa 500 credential etserego 3ala tool
vuln = np.random.triangular(0.4, 0.75, 0.95, ITERATIONS)   # probability

# LEF = 3adad el events el fe3leya fel sana = TEF madrob fe Vulnerability
lef  = tef * vuln                                            # events/year

# -----------------------------------------------------------------
# Loss Magnitude (LM) - kedah hay7sal khesara le kol event
# -----------------------------------------------------------------
# Primary Loss components:
#   Incident Response & Forensics  : $150K  - $600K
#   System Recovery / Rebuild      : $200K  - $800K
#   Regulatory Fines (FERPA/GDPR)  : $50K   - $500K
#   Operational Downtime           : $300K  - $1,500K
# Secondary Loss components:
#   Reputational Damage            : $100K  - $1,000K
#   Legal Liability (student PII)  : $50K   - $500K
#
# Triangular: min=$850K, mode=$2,000K, max=$4,900K per event

# el 7adod el se3reya lel khesara el expected (USD)
lm_min  =   850_000   # aktar ahsan case
lm_mode = 2_000_000   # el case el normal wel moto2a3
lm_max  = 4_900_000   # aktar worst case

# hena benshaghal el simulation lel LM - 10,000 random value mn el range da
lm = np.random.triangular(lm_min, lm_mode, lm_max, ITERATIONS)

# -----------------------------------------------------------------
# Annual Loss Exposure (ALE) - el khesara el sanawiya el muto2a3a
# da el result el asasi bta3 el FAIR model
# -----------------------------------------------------------------
ale = lef * lm

# -----------------------------------------------------------------
# Statistics - benhseb el statistics el asasiya 3ala el results
# -----------------------------------------------------------------
mean_ale   = np.mean(ale)       # el muto2a3 el wasaty lel ALE
median_ale = np.median(ale)     # el value el nos
std_ale    = np.std(ale)        # el inheraph el me3yari - kam el results mote2abat
p90        = np.percentile(ale, 90)  # 90% men el simulations taht el value da
p95        = np.percentile(ale, 95)  # el bad scenario
p99        = np.percentile(ale, 99)  # el very bad / worst scenario

mean_lef   = np.mean(lef)  # el muto2a3 el wasaty lel loss frequency
mean_lm    = np.mean(lm)   # el muto2a3 el wasaty lel loss magnitude

# hena benprint el results fel console - el output bya3mel summary 3an el simulation
print("=" * 60)
print("  GHU FAIR Monte Carlo - Ransomware Risk (R4)")
print(f"  Iterations : {ITERATIONS:,}")
print("=" * 60)
print(f"\n  LEF (events/year)")
print(f"    Mean     : {mean_lef:.2f}")
print(f"    Std Dev  : {np.std(lef):.2f}")
print(f"\n  LM per event (USD)")
print(f"    Mean     : ${mean_lm:,.0f}")
print(f"    Std Dev  : ${np.std(lm):,.0f}")
print(f"\n  Annual Loss Exposure (ALE)")
print(f"    Mean     : ${mean_ale:,.0f}")
print(f"    Median   : ${median_ale:,.0f}")
print(f"    Std Dev  : ${std_ale:,.0f}")
print(f"    90th Pct : ${p90:,.0f}")
print(f"    95th Pct : ${p95:,.0f}")
print(f"    99th Pct : ${p99:,.0f}")
print("=" * 60)

# -----------------------------------------------------------------
# Plots: 3-panel figure - el graphs eli byet7ato fel report
# benshaghal 3 graphs: LEF, LM, w ALE (el important)
# -----------------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle(
    "GHU - FAIR Monte Carlo Simulation  |  Risk R4: Ransomware Attack\n"
    f"({ITERATIONS:,} iterations, Triangular distributions)",
    fontsize=13, fontweight='bold', y=1.02
)

# Panel 1: LEF distribution - graph byet3rd kam mara el event hy7sal
axes[0].hist(lef, bins=60, color='steelblue', edgecolor='white', alpha=0.85)
axes[0].axvline(mean_lef, color='red', linestyle='--', lw=2,
                label=f'Mean = {mean_lef:.2f} events/yr')
axes[0].set_title('Loss Event Frequency (LEF)\nTriangular(1x0.40, 3x0.75, 6x0.95)',
                  fontsize=10)
axes[0].set_xlabel('Events per Year', fontsize=10)
axes[0].set_ylabel('Count', fontsize=10)
axes[0].legend(fontsize=9)
axes[0].grid(axis='y', alpha=0.3)

# Panel 2: LM distribution - graph byet3rd el khesara lel event el wahid
axes[1].hist(lm / 1_000_000, bins=60, color='darkorange', edgecolor='white', alpha=0.85)
axes[1].axvline(mean_lm / 1_000_000, color='red', linestyle='--', lw=2,
                label=f'Mean = ${mean_lm/1e6:.2f}M')
axes[1].set_title('Loss Magnitude (LM) per Event\nTriangular($0.85M, $2.0M, $4.9M)',
                  fontsize=10)
axes[1].set_xlabel('Loss per Event (USD Millions)', fontsize=10)
axes[1].set_ylabel('Count', fontsize=10)
axes[1].legend(fontsize=9)
axes[1].grid(axis='y', alpha=0.3)

# Panel 3: ALE distribution - da el graph el asasi eli beyt7at fel report
# byet3rd el khesara el sanawiya el muto2a3a men el 10,000 simulation
counts, bins, patches = axes[2].hist(ale / 1_000_000, bins=80,
                                      color='firebrick', edgecolor='white', alpha=0.85)

# khot vertical 3ashan net3ref fein el mean w el percentiles
axes[2].axvline(mean_ale / 1_000_000, color='black', linestyle='--', lw=2.5,
                label=f'Mean  = ${mean_ale/1e6:.2f}M')
axes[2].axvline(median_ale / 1_000_000, color='yellow', linestyle='-.', lw=2,
                label=f'Median = ${median_ale/1e6:.2f}M')
axes[2].axvline(p90 / 1_000_000, color='orange', linestyle=':', lw=2,
                label=f'90th % = ${p90/1e6:.2f}M')
axes[2].axvline(p95 / 1_000_000, color='cyan', linestyle=':', lw=2,
                label=f'95th % = ${p95/1e6:.2f}M')

axes[2].set_title('Annual Loss Exposure (ALE) Distribution\nFAIR Model - Ransomware (R4)',
                  fontsize=10)
axes[2].set_xlabel('Annual Loss Exposure (USD Millions)', fontsize=10)
axes[2].set_ylabel('Count', fontsize=10)
axes[2].legend(fontsize=8.5)
axes[2].grid(axis='y', alpha=0.3)

# text box gowa el graph byet3rd el stats el mohem - el grader hy2ra hena
stats_text = (
    f"Mean ALE:  ${mean_ale/1e6:.2f}M\n"
    f"Median:    ${median_ale/1e6:.2f}M\n"
    f"90th Pct:  ${p90/1e6:.2f}M\n"
    f"95th Pct:  ${p95/1e6:.2f}M"
)
axes[2].text(0.97, 0.97, stats_text, transform=axes[2].transAxes,
             fontsize=8, verticalalignment='top', horizontalalignment='right',
             bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))

# hena bensave el graph file - da eli beyt7at gowa el report
plt.tight_layout()
out_path = "GHU_FAIR_MonteCarlo.png"
plt.savefig(out_path, dpi=150, bbox_inches='tight')
print(f"\n  Histogram saved -> {out_path}")
