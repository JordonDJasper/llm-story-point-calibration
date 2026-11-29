"""Figures for the manuscript. All numbers come from the Phase 2 result tables."""
import numpy as np
import matplotlib
matplotlib.use('pdf')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch

plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 7.5, 'axes.titlesize': 8, 'axes.labelsize': 7.5,
    'xtick.labelsize': 7, 'ytick.labelsize': 7, 'legend.fontsize': 6.8, 'axes.spines.top': False,
    'axes.spines.right': False, 'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
    'pdf.fonttype': 42, 'savefig.bbox': 'tight', 'savefig.pad_inches': 0.02,
})
# Okabe-Ito colour-blind-safe palette
ORANGE, VERM, SKY, BLUE, GREEN, PURPLE, YELLOW, GREY = '#E69F00', '#D55E00', '#56B4E9', '#0072B2', '#009E73', '#CC79A7', '#F0E442', '#7F7F7F'
GOLD = '#B8860B'
KS = [0, 10, 20, 50, 100, 200]
X = np.arange(len(KS))

COV = {  # 80% coverage, pooled over six projects (300 stories per cell)
    'LLM stated range':        [.42, .54, .59, .58, .59, .61],
    'LLM sampling range':      [.26, .35, .34, .34, .36, .35],
    'LLM + conformal':         [.91, .75, .80, .86, .80, .83],
    'LLM + conformal + scale': [.91, .82, .86, .87, .80, .83],
    'LLM pooled conformal':    [.62, .68, .75, .79, .74, .79],
    'Median + conformal':      [.91, .74, .79, .79, .82, .92],
    'TF-IDF + conformal':      [.91, .77, .79, .75, .71, .79],
}
SIZE = {
    'LLM stated range':        [3.0, 2.4, 3.0, 3.5, 3.5, 3.6],
    'LLM sampling range':      [2.0, 1.4, 1.6, 2.2, 2.2, 2.3],
    'LLM + conformal':         [9.0, 3.6, 4.3, 5.4, 5.4, 5.5],
    'LLM + conformal + scale': [9.0, 4.9, 5.2, 5.7, 5.6, 5.5],
    'LLM pooled conformal':    [4.1, 3.0, 3.8, 4.9, 4.9, 5.2],
    'Median + conformal':      [9.0, 3.3, 3.7, 4.8, 5.0, 5.7],
    'TF-IDF + conformal':      [9.0, 3.5, 3.7, 4.3, 4.3, 5.0],
}
STYLE = {
    'LLM stated range':        dict(color=VERM, marker='v', ls='-'),
    'LLM sampling range':      dict(color=PURPLE, marker='x', ls='-'),
    'LLM + conformal':         dict(color=ORANGE, marker='o', ls='-', lw=2.0),
    'LLM + conformal + scale': dict(color=ORANGE, marker='o', ls='--', lw=1.2, mfc='white'),
    'LLM pooled conformal':    dict(color=GREEN, marker='s', ls='-'),
    'Median + conformal':      dict(color=BLUE, marker='D', ls=':'),
    'TF-IDF + conformal':      dict(color=SKY, marker='^', ls=':'),
}

def band(ax):
    ax.axhspan(.75, .85, color='#EDE3C6', zorder=0, lw=0)
    ax.axhline(.80, color=GOLD, lw=0.8, ls=(0, (4, 3)), zorder=1)

def kaxis(ax, label='Stories of history (k)'):
    ax.set_xticks(X); ax.set_xticklabels([str(k) for k in KS]); ax.set_xlabel(label)
    ax.set_xlim(-0.35, len(KS) - 0.65)

# ---------------- Figure 1: study design ----------------
def fig_design():
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 1.95), gridspec_kw=dict(width_ratios=[1.2, 1, 1.2], wspace=0.32))
    # (a) chronological replay
    ax = axes[0]; ax.set_xlim(0, 25); ax.set_ylim(-1.0, 4.6); ax.axis('off')
    k, test, n, sp = 5, 5, 16, 1.53
    for i in range(n):
        c = GOLD if i < k else ('white' if i < k + test else '#D9D9D9')
        ec = VERM if k <= i < k + test else ('#A0A0A0' if i >= k + test else GOLD)
        ax.add_patch(Rectangle((0.4 + i * sp, 1.0), 1.22, 1.6, fc=c, ec=ec, lw=0.9 if k <= i < k + test else 0.4))
    ax.annotate('', xy=(24.9, 0.55), xytext=(0.4, 0.55), arrowprops=dict(arrowstyle='->', lw=0.7, color='#555555'))
    ax.text(12.5, 0.15, 'stories in creation order', ha='center', va='top', fontsize=6.8, color='#555555')
    ax.text(0.4 + k * sp / 2, 2.9, 'history:\nfirst $k$', ha='center', va='bottom', fontsize=6.8, color='#6B4F00')
    ax.text(0.4 + (k + test / 2) * sp, 2.9, 'test batch:\nnext 50', ha='center', va='bottom', fontsize=6.8, color=VERM)
    ax.text(0.4 + (k + test + 3) * sp, 2.9, 'not yet\nobserved', ha='center', va='bottom', fontsize=6.8, color='#777777')
    ax.set_title('(a) Chronological replay', loc='left', fontsize=7.5)
    # (b) leave-one-out calibration
    ax = axes[1]
    res = np.array([.05, .1, .12, .18, .2, .22, .28, .3, .33, .35, .4, .41, .45, .48, .5, .55, .6, .7, .9, 1.1])
    cols = [GREY] * 16 + [GOLD] + ['#C8C8C8'] * 3
    ax.bar(np.arange(len(res)), res, color=cols, width=0.75)
    ax.annotate('$\\hat q$: 80% of past\nerrors are this small', xy=(16, .6), xytext=(1.0, .9), fontsize=6.6,
                arrowprops=dict(arrowstyle='->', lw=0.6, color=GOLD), color='#6B4F00')
    ax.set_xticks([]); ax.set_ylabel('|log error| (illustrative)', fontsize=6.8)
    ax.set_title('(b) Leave-one-out errors', loc='left', fontsize=7.5)
    # (c) interval on the scale
    ax = axes[2]; vals = [1, 2, 3, 5, 8, 13, 20, 40]
    lx = lambda v: np.log1p(v)
    ax.set_xlim(lx(0.7), lx(50)); ax.set_ylim(-1.4, 2.3); ax.axis('off')
    pred, q = 5, 0.6
    ax.add_patch(Rectangle((lx(pred) - q, -0.35), 2 * q, 1.4, fc='#EDE3C6', ec=GOLD, lw=0.8))
    for v in vals:
        inside = abs(lx(v) - lx(pred)) <= q
        ax.add_patch(FancyBboxPatch((lx(v) - 0.1, -0.05), 0.2, 0.75, boxstyle='round,pad=0.01,rounding_size=0.03',
                                    fc='white', ec=GOLD if inside else '#9A9A9A', lw=1.0 if inside else 0.5))
        ax.text(lx(v), 0.32, str(v), ha='center', va='center', fontsize=6.8, fontweight='bold' if inside else 'normal')
    ax.annotate('$\\hat y = 5$', xy=(lx(pred), 0.72), xytext=(lx(pred), 1.65), ha='center', fontsize=6.8, color=VERM,
                arrowprops=dict(arrowstyle='->', lw=0.6, color=VERM))
    ax.annotate('actual $y{=}8$: covered', xy=(lx(8), -0.07), xytext=(lx(8) + 0.05, -1.25), fontsize=6.6, color=GREEN,
                arrowprops=dict(arrowstyle='->', lw=0.6, color=GREEN))
    ax.text(lx(1) - 0.05, -0.75, 'interval $\\{3,5,8\\}$', fontsize=6.6, color='#6B4F00')
    ax.set_title('(c) Conformal interval', loc='left', fontsize=7.5)
    fig.savefig('fig_design.pdf')

# ---------------- Figure 2: RQ1 coverage and size ----------------
def fig_rq1():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.25), gridspec_kw=dict(width_ratios=[1.35, 1], wspace=0.28))
    band(a)
    for m, v in COV.items():
        st = dict(STYLE[m]); lw = st.pop('lw', 1.2)
        a.plot(X, v, lw=lw, ms=3.6, label=m, **st)
    a.plot([0], [.91], marker='o', ms=9, mfc='none', mec='#777777', mew=0.6, ls='none')
    a.annotate('$k{=}0$: infinite interval (whole scale)', xy=(0.1, .92), xytext=(0.55, .975), fontsize=6.3, color='#555555',
               arrowprops=dict(arrowstyle='->', lw=0.5, color='#777777'))
    a.set_ylim(.2, 1.02); a.set_yticks([.2, .4, .6, .8, 1.0]); a.set_yticklabels(['20%', '40%', '60%', '80%', '100%'])
    a.set_ylabel('Coverage of 80% intervals'); kaxis(a)
    a.text(len(KS) - 0.7, .855, 'target band', ha='right', va='bottom', fontsize=6.3, color=GOLD)
    a.set_title('(a) Coverage', loc='left')
    for m, v in SIZE.items():
        st = dict(STYLE[m]); lw = st.pop('lw', 1.2)
        b.plot(X[1:], v[1:], lw=lw, ms=3.6, **st)
    b.set_ylabel('Mean interval size (values)'); kaxis(b); b.set_ylim(0.8, 6.3); b.set_xlim(0.65, len(KS) - 0.65)
    b.set_title('(b) Interval size ($k\\geq 10$)', loc='left')
    h, l = a.get_legend_handles_labels()
    fig.legend(h, l, loc='lower center', ncol=4, frameon=False, bbox_to_anchor=(0.5, -0.24), handlelength=2.4, columnspacing=1.2)
    fig.savefig('fig_rq1.pdf')

# ---------------- Figure 3: RQ2 thresholds heatmap ----------------
def fig_rq2():
    rows = ['LLM + conformal', 'LLM + conformal + scale', 'Median + conformal', 'TF-IDF + conformal', 'LLM pooled conformal', 'LLM stated range']
    cols = ['Pooled', 'clover', 'datam.', 'mesos', 'moodle', 'talend.', 'userg.']
    V = [[10, 10, 20, 10, 10, 10, 50], [10, 10, 20, 10, 10, 10, 50], [20, 200, 20, 10, 50, 100, 100],
         [200, 200, 20, 10, 10, None, 100], [200, None, 200, 0, None, 10, 0], [None, None, None, 50, None, None, 0]]
    order = {0: 0, 10: 1, 20: 2, 50: 3, 100: 4, 200: 5, None: 6}
    cmap = matplotlib.colors.ListedColormap(['#1A7F5A', '#3FA779', '#9BD3B5', '#F3D27A', '#F0A35E', '#D95F4C', '#E6E6E6'])
    M = np.array([[order[v] for v in r] for r in V])
    fig, ax = plt.subplots(figsize=(3.35, 1.95))
    ax.imshow(M, cmap=cmap, vmin=-0.5, vmax=6.5, aspect='auto')
    for i, r in enumerate(V):
        for j, v in enumerate(r):
            ax.text(j, i, '—' if v is None else str(v), ha='center', va='center', fontsize=6.8,
                    color='white' if order[v] in (0, 1, 5) else '#222222', fontweight='bold' if j == 0 else 'normal')
    ax.set_xticks(range(len(cols))); ax.set_xticklabels(cols, rotation=0, fontsize=6.4)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels(rows, fontsize=6.6)
    ax.tick_params(length=0); ax.xaxis.tick_top()
    for s in ax.spines.values(): s.set_visible(False)
    ax.axvline(0.5, color='white', lw=2); ax.axhline(1.5, color='white', lw=1.2); ax.axhline(3.5, color='white', lw=1.2)
    fig.savefig('fig_rq2.pdf')

# ---------------- Figure 4: RQ3 accuracy vs reliability ----------------
def fig_rq3():
    rel = {'LLM': [1.54, 1.08, .97, .98, 1.14, .94], 'Median': [.98, 1.12, 1.10, .83, .93, .61], 'TF-IDF': [.98, 1.05, .98, .79, .91, .67]}
    cov = {'LLM': COV['LLM + conformal'], 'Median': COV['Median + conformal'], 'TF-IDF': COV['TF-IDF + conformal']}
    st = {'LLM': dict(color=ORANGE, marker='o', lw=2.0), 'Median': dict(color=BLUE, marker='D', ls=':', lw=1.2), 'TF-IDF': dict(color=SKY, marker='^', ls=':', lw=1.2)}
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 1.95), gridspec_kw=dict(wspace=0.28))
    for m in rel:
        a.plot(X, rel[m], ms=3.6, label=m, **st[m])
        b.plot(X[1:], cov[m][1:], ms=3.6, **st[m])
    a.axhline(1.0, color='#BBBBBB', lw=0.6)
    a.set_ylabel('Relative MAE (lower is better)'); kaxis(a); a.set_title('(a) Accuracy of point estimates', loc='left')
    a.legend(frameon=False, loc='upper right')
    band(b); b.set_ylim(.66, .95); b.set_yticks([.7, .8, .9]); b.set_yticklabels(['70%', '80%', '90%'])
    b.axvline(1, color=GOLD, lw=1.0); b.text(1.08, .935, 'LLM + conformal reliable\n(pooled $\\geq$75% from here)', fontsize=6.3, va='top', color='#6B4F00')
    b.set_ylabel('Coverage of 80% intervals'); kaxis(b); b.set_title('(b) Reliability of conformal intervals ($k\\geq 10$)', loc='left')
    b.set_xlim(0.65, len(KS) - 0.65)
    fig.savefig('fig_rq3.pdf')

# ---------------- Figure 5: clover drift ----------------
def fig_clover():
    blocks = ['0–49', '50–99', '100–149', '150–199', '200–249']
    mean = [2.4, 2.5, 7.0, 9.3, 2.5]; mx = [13, 13, 40, 40, 8]
    fig, (a, b) = plt.subplots(1, 2, figsize=(3.35, 1.85), gridspec_kw=dict(width_ratios=[1.25, 1], wspace=0.45))
    xb = np.arange(5)
    a.bar(xb, mean, color=['#9CC3E0', '#9CC3E0', '#F2B880', '#F2B880', '#9CC3E0'], width=0.62)
    a.vlines(xb, mean, mx, color='#555555', lw=0.7); a.scatter(xb, mx, marker='_', s=30, color='#555555', lw=0.8)
    a.set_xticks(xb); a.set_xticklabels(blocks, rotation=35, ha='right', fontsize=6.2); a.set_ylabel('Story points')
    a.add_patch(Rectangle((1.62, -0.6), 0.76, 42, fill=False, ec=VERM, lw=0.9, clip_on=False))
    a.set_ylim(0, 42); a.set_title('(a) Mean (bar), max (line)', loc='left', fontsize=7)
    meth = ['Median', 'TF-IDF', 'LLM']; k50 = [.82, .78, .86]; k100 = [.34, .34, .78]
    xm = np.arange(3); w = 0.36
    band(b)
    b.bar(xm - w / 2, k50, w, color='#C9C9C9', label='$k{=}50$')
    b.bar(xm + w / 2, k100, w, color=[VERM, VERM, ORANGE], label='$k{=}100$')
    for i, v in enumerate(k100): b.text(i + w / 2, v + .02, f'{int(round(v * 100))}', ha='center', fontsize=6.2)
    b.set_xticks(xm); b.set_xticklabels(['Median', 'TF-IDF', 'LLM'], fontsize=6.0); b.set_ylim(0, 1.18); b.set_yticks([0, .4, .8]); b.set_yticklabels(['0%', '40%', '80%'])
    b.set_ylabel('Coverage (80% target)'); b.legend(frameon=False, fontsize=6, loc='upper center', ncol=2, handlelength=1, columnspacing=0.8); b.set_title('(b) Conformal coverage', loc='left', fontsize=7)
    fig.savefig('fig_clover.pdf')


# ---------------- Figure 6: practitioner guidance ----------------
def fig_guidance():
    fig, ax = plt.subplots(figsize=(3.35, 1.05))
    ax.set_xlim(0, 10); ax.set_ylim(1.2, 4.0); ax.axis('off')
    ax.annotate('', xy=(9.9, 2.9), xytext=(0.1, 2.9), arrowprops=dict(arrowstyle='->', lw=0.8, color='#555555'))
    stops = [(0.6, '0 stories', VERM, 'Nothing reliable.\nPlan with wide\nbuffers.'),
             (3.6, '10 stories', ORANGE, 'Own calibration\n+ full scale\n(82%).'),
             (6.4, '20 stories', GREEN, 'Own calibration\nalone (80%+).'),
             (9.0, 'ongoing', BLUE, 'Recalibrate;\nwatch for\nshifts.')]
    for x, lab, c, txt in stops:
        ax.plot([x], [2.9], 'o', ms=7, color=c, zorder=3)
        ax.text(x, 3.35, lab, ha='center', va='bottom', fontsize=7, fontweight='bold', color=c)
        ax.text(x, 2.45, txt, ha='center', va='top', fontsize=6.4, color='#222222', linespacing=1.15)
    fig.savefig('fig_guidance.pdf')

if __name__ == '__main__':
    fig_design(); fig_rq1(); fig_rq2(); fig_rq3(); fig_clover(); fig_guidance()
    print('figures written')
