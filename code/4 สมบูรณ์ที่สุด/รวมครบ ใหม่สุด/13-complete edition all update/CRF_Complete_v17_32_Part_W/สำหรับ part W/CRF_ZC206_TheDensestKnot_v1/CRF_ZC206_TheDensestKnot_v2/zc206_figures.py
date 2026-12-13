"""
ZC206 v2 --- figure generator.
Every figure is a rendering of numbers produced by zc206_master_probe.py.
Nothing is drawn that was not computed.
"""
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['DejaVu Serif'],
    'mathtext.fontset': 'dejavuserif',
    'axes.linewidth': 0.8,
    'figure.dpi': 200,
})

D = json.load(open('zc206_master_results.json'))

DEEP = '#14286E'
MID  = '#3C64B4'
AMB  = '#965A0A'
RED  = '#781919'
GRN  = '#195A3C'
PLUM = '#5F2D6E'
GOLD = '#A07800'
GREY = '#555555'
LGT  = '#E1EBFA'


# ======================================================================
# FIG 1 --- the carrier ladder: entanglement appears with no input
# ======================================================================
def fig1():
    lad = D['ladder']
    ks = [1, 2, 3, 4]
    tot = [lad[str(k)]['contexts'] for k in ks]
    fe = [lad[str(k)]['fully_entangled'] for k in ks]
    fig, ax = plt.subplots(figsize=(7.2, 3.5))
    x = range(4)
    ax.bar(x, tot, width=0.55, color=LGT, edgecolor=DEEP, linewidth=1.0,
           label='maximal contexts')
    fe_show = [0] + fe[1:]
    ax.bar(x, fe_show, width=0.55, color=MID, edgecolor=DEEP, linewidth=1.0,
           label='separating across no bipartition')
    ax.bar([0], [tot[0]], width=0.55, color='none', edgecolor=GREY,
           hatch='///', linewidth=1.0)
    ax.set_yscale('log')
    ax.set_xticks(list(x))
    ax.set_xticklabels([f'$k={k}$' for k in ks])
    ax.set_ylabel('count (log scale)')
    ax.set_ylim(1, 6000)
    for i, k in enumerate(ks):
        ax.text(i, tot[i] * 1.35, f'{tot[i]}', ha='center', fontsize=9, color=DEEP)
        if k == 1:
            ax.text(i, 0.45, 'question\nundefined', ha='center', va='top',
                    fontsize=7.5, color=RED, style='italic')
        else:
            ax.text(i, fe[i] * 0.42, f'{fe[i]}', ha='center', fontsize=8.5,
                    color='white', weight='bold')
    ax.annotate('', xy=(1, 6.0), xytext=(0, 3.0),
                arrowprops=dict(arrowstyle='->', color=AMB, lw=1.2))
    ax.text(0.5, 11, 'entanglement becomes\naskable here', ha='center',
            fontsize=7.5, color=AMB)
    ax.legend(fontsize=7.5, frameon=False, loc='upper left')
    ax.set_title('Fig. 1 — the carrier ladder: nothing is put in, the question '
                 'only becomes askable', fontsize=9, color=DEEP, pad=8)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig('fig_zc206_ladder.png', bbox_inches='tight')
    plt.close(fig)


# ======================================================================
# FIG 2 --- the cascade at k=4
# ======================================================================
def fig2():
    fig, ax = plt.subplots(figsize=(7.6, 2.8))
    ax.set_xlim(0, 11.4); ax.set_ylim(0, 4.35); ax.axis('off')

    def box(x, y, w, h, txt, sub, fc, tc='white', fs=13, ss=6.6):
        ax.add_patch(FancyBboxPatch((x, y), w, h,
                                    boxstyle='round,pad=0.05,rounding_size=0.13',
                                    fc=fc, ec=fc, lw=1.0))
        ax.text(x + w / 2, y + h * 0.62, txt, ha='center', va='center',
                fontsize=fs, color=tc, weight='bold')
        ax.text(x + w / 2, y + h * 0.23, sub, ha='center', va='center',
                fontsize=ss, color=tc)

    def arrow(p, q, lab, col=GREY, dy=0.16, ha='center'):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=9,
                                     color=col, lw=1.0))
        ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + dy, lab, ha=ha,
                fontsize=6.2, color=col, style='italic')

    box(0.10, 1.42, 2.10, 0.95, '2295', r'maximal contexts, $k=4$', DEEP)
    box(3.05, 2.55, 2.25, 0.85, '1161', 'separate across some cut',
        '#B9C6E2', tc=DEEP, fs=12)
    box(3.05, 0.55, 2.25, 0.85, '1134', 'across no cut (ZC205)', MID, fs=12)
    box(6.20, 2.05, 2.15, 0.85, '972', r'$(4,4,4,4,8,8)$', AMB, fs=12)
    box(6.20, 0.15, 2.15, 0.85, '162', r'$(8,8,8,8,8,8)$', PLUM, fs=12)
    box(9.20, 1.05, 1.95, 0.90, '6', r'$S_4$-fixed knots', GRN, fs=12)

    arrow((2.20, 2.10), (3.05, 2.90), r'$n_{\rm sep}>0$', dy=0.20)
    arrow((2.20, 1.70), (3.05, 1.10), r'$n_{\rm sep}=0$', dy=-0.30)
    arrow((5.30, 1.15), (6.20, 2.35), 'some pair factors', dy=0.14)
    arrow((5.30, 0.85), (6.20, 0.62), 'no pair factors', col=PLUM, dy=-0.45)
    arrow((8.35, 0.62), (9.20, 1.35), r'$S_4$ orbit', col=GRN, dy=0.28)

    ax.text(5.7, 4.00, 'the finer question: for each of the six carrier-pairs, '
                       'does the restriction still factor?',
            ha='center', fontsize=7.0, color=AMB, style='italic')
    ax.text(5.7, 4.28, 'Fig. 2 — the cascade at four carriers',
            ha='center', fontsize=8.8, color=DEEP, weight='bold')
    fig.tight_layout()
    fig.savefig('fig_zc206_cascade.png', bbox_inches='tight')
    plt.close(fig)


# ======================================================================
# FIG 3 --- orbit spectra under three groups
# ======================================================================
def fig3():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.1))
    sets = [('162', D['S4_162']['stab_spectrum'], D['Diag96_162']['stab_spectrum'],
             D['G2304_162']['stab_spectrum']),
            ('972', D['S4_972']['stab_spectrum'], D['Diag96_972']['stab_spectrum'],
             D['G2304_972']['stab_spectrum'])]
    for ax, (name, s24, s96, s2304) in zip(axes, sets):
        groups = [(r'$S_4$  (24)', s24, MID),
                  (r'Diag  (96)', s96, AMB),
                  (r'$S_4\times$Diag  (2304)', s2304, PLUM)]
        yoff = 0
        yticks, ylabels = [], []
        for gname, spec, col in groups:
            keys = sorted((int(k) for k in spec), reverse=True)
            for k in keys:
                ax.barh(yoff, spec[str(k)], height=0.62, color=col,
                        edgecolor='white', linewidth=0.4)
                ax.text(spec[str(k)] + max(1, 0.012 * max(
                    int(v) for sp in (s24, s96, s2304) for v in sp.values())),
                    yoff, f'{spec[str(k)]}', va='center', fontsize=6.2, color=col)
                yticks.append(yoff); ylabels.append(f'{k}')
                yoff += 1
            yoff += 0.9
        ax.set_yticks(yticks)
        ax.set_yticklabels(ylabels, fontsize=6.5)
        ax.invert_yaxis()
        ax.set_xlabel('number of orbits', fontsize=7.5)
        ax.set_ylabel('stabiliser order', fontsize=7.5)
        tot = {'162': len(D['S4_162']['stab_spectrum']), '972': 0}
        ax.set_title(f'the {name}', fontsize=8.5, color=DEEP)
        ax.tick_params(labelsize=6.5)
        for s in ('top', 'right'):
            ax.spines[s].set_visible(False)
        for gname, spec, col in groups:
            pass
    # legend
    handles = [plt.Line2D([], [], color=c, lw=5) for c in (MID, AMB, PLUM)]
    fig.legend(handles, [r'$S_4$ alone (order 24)', r'Diag$(\mathbb{Z}_2\times B_3)$ alone (order 96)',
                         r'combined (order 2304)'],
               fontsize=7, frameon=False, ncol=3, loc='lower center',
               bbox_to_anchor=(0.5, -0.06))
    fig.suptitle('Fig. 3 — orbit spectra: what each group can and cannot see',
                 fontsize=9, color=DEEP, y=1.01)
    fig.tight_layout()
    fig.savefig('fig_zc206_spectra.png', bbox_inches='tight')
    plt.close(fig)


# ======================================================================
# FIG 4 --- the 3x2 grid and the 1+3+2 hub
# ======================================================================
BLADE = {0: r'$1$', 1: r'$e_0$', 2: r'$e_1$', 4: r'$e_2$',
         3: r'$e_{01}$', 5: r'$e_{02}$', 6: r'$e_{12}$', 7: r'$I_3$'}


def fig4():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.6, 3.0),
                                   gridspec_kw={'width_ratios': [1.35, 1]})

    # ---- left: the 3x2 grid (assignment taken from the probe) --------
    axL.set_xlim(-0.55, 3.35); axL.set_ylim(-0.35, 2.55); axL.axis('off')
    grid = D['grid_assignment']
    TNAME = {(0, 1, 6, 7): 'T_0', (0, 2, 5, 7): 'T_1', (0, 3, 4, 7): 'T_2'}
    for c in range(3):
        axL.text(0.53 + c * 0.92, 2.30, f'column {c+1}', ha='center',
                 fontsize=6.6, color=GREY)
    for r, row in enumerate(grid):
        y = 1.28 - r * 1.05
        col = MID if row['D_size'] == 8 else PLUM
        axL.text(-0.50, y + 0.36, r'$|D|=%d$' % row['D_size'], ha='left',
                 fontsize=7.4, color=col, weight='bold')
        for c, cell in enumerate(row['cells']):
            axL.add_patch(FancyBboxPatch((0.13 + c * 0.92, y), 0.80, 0.72,
                          boxstyle='round,pad=0.03,rounding_size=0.07',
                          fc=col, ec=col, alpha=0.93, lw=0))
            if row['D_size'] == 8:
                axL.text(0.53 + c * 0.92, y + 0.36, 'all eight\nblades',
                         ha='center', va='center', fontsize=6.6, color='white')
            else:
                axL.text(0.53 + c * 0.92, y + 0.44,
                         r'$\{$' + ', '.join(BLADE[b] for b in cell) + r'$\}$',
                         ha='center', va='center', fontsize=6.0, color='white')
                axL.text(0.53 + c * 0.92, y + 0.16,
                         '$%s$' % TNAME[tuple(cell)], ha='center', va='center',
                         fontsize=7.6, color='white', weight='bold')
    axL.add_patch(FancyArrowPatch((3.16, 0.60), (3.16, 1.62),
                  arrowstyle='<->', mutation_scale=8, color=AMB, lw=1.0))
    axL.text(3.22, 1.11, 'central\n' + r'$\mathbb{Z}_2$', fontsize=6.2,
             color=AMB, va='center')
    axL.add_patch(FancyArrowPatch((0.13, -0.16), (2.93, -0.16),
                  arrowstyle='<->', mutation_scale=8, color=AMB, lw=1.0))
    axL.text(1.53, -0.31, r'$S_3\subset B_3$', fontsize=6.4, color=AMB,
             ha='center')
    axL.set_title(r'the six $S_4$-fixed knots $\;\cong\; S_3\times\mathbb{Z}_2$',
                  fontsize=8.2, color=DEEP, pad=6)

    # ---- right: the 1+3+2 on ZC203's six -----------------------------
    axR.set_xlim(-0.15, 3.1); axR.set_ylim(-0.35, 2.55); axR.axis('off')
    ov = sorted(D['orbit_vs_containment'],
                key=lambda r: -max(r['containment_counts']))
    ypos = [1.72, 0.92, 0.12]
    cols = [GRN, AMB, RED]
    names = ['the hub', 'satellites', 'never hit']
    for (rec, y, col, nm) in zip(ov, ypos, cols, names):
        n = rec['orbit_size']
        for i in range(n):
            axR.add_patch(FancyBboxPatch((0.35 + i * 0.58, y), 0.48, 0.52,
                          boxstyle='round,pad=0.03,rounding_size=0.06',
                          fc=col, ec=col, lw=0, alpha=0.93))
            axR.text(0.59 + i * 0.58, y + 0.26,
                     f"{rec['containment_counts'][i]}", ha='center',
                     va='center', fontsize=9.5, color='white', weight='bold')
        axR.text(0.28, y + 0.26, f'{n}', ha='right', va='center',
                 fontsize=8.5, color=col, weight='bold')
        axR.text(2.20, y + 0.26, nm, ha='left', va='center', fontsize=6.8,
                 color=col)
    axR.text(0.28, 2.33, 'orbit\nsize', ha='right', va='top', fontsize=6.0,
             color=GREY)
    axR.text(1.15, 2.30, 'how many of the 162 it contains', ha='center',
             fontsize=6.2, color=GREY)
    axR.set_title(r"ZC203's six under Diag: $1+3+2$", fontsize=8.2,
                  color=DEEP, pad=6)

    fig.suptitle('Fig. 4 — the six knots (left) and the two-carrier census '
                 'they sit inside (right)', fontsize=8.8, color=DEEP, y=1.03)
    fig.tight_layout()
    fig.savefig('fig_zc206_grid.png', bbox_inches='tight')
    plt.close(fig)


def fig5():
    fig, ax = plt.subplots(figsize=(8.2, 5.0))
    ax.set_xlim(0, 12.5); ax.set_ylim(0, 8.9); ax.axis('off')

    W, H, STEP = 1.40, 0.72, 1.52
    X = [0.30 + i * STEP for i in range(8)]
    GUT = 0.06                                   # gutter between boxes

    def node(pos, y, t, s, fc, fs=7.0, ss=5.5):
        x = X[pos]
        ax.add_patch(FancyBboxPatch((x, y), W, H,
                     boxstyle='round,pad=0.04,rounding_size=0.12',
                     fc=fc, ec=fc, lw=0.9))
        ax.text(x + W / 2, y + H * 0.63, t, ha='center', va='center',
                fontsize=fs, color='white', weight='bold')
        ax.text(x + W / 2, y + H * 0.24, s, ha='center', va='center',
                fontsize=ss, color='white')

    def chain(poss, y, col):
        for a, b in zip(poss, poss[1:]):
            if a < b:
                ax.add_patch(FancyArrowPatch((X[a] + W, y + H / 2),
                             (X[b], y + H / 2), arrowstyle='-|>',
                             mutation_scale=8, color=col, lw=0.9))
            else:
                ax.add_patch(FancyArrowPatch((X[a], y + H / 2),
                             (X[b] + W, y + H / 2), arrowstyle='-|>',
                             mutation_scale=8, color=col, lw=0.9))

    def drop(pos, y0, y1, col=GREY):
        ax.add_patch(FancyArrowPatch((X[pos] + W / 2, y0),
                     (X[pos] + W / 2, y1), arrowstyle='-|>',
                     mutation_scale=8, color=col, lw=0.9))

    YI, YA, YB, YIII = 7.05, 4.85, 3.55, 1.15
    for y0, y1, lab, bg in [(6.55, 8.05, 'I.   corpus', '#F1F4FB'),
                            (3.15, 5.85, 'II.  the addendum run', '#FBF3E6'),
                            (0.70, 2.45, 'III. this paper', '#E9F5EF')]:
        ax.add_patch(Rectangle((0.05, y0), 12.4, y1 - y0, fc=bg, ec='none',
                               zorder=0))
        ax.text(0.14, y0 + 0.10, lab, fontsize=6.4, color=GREY, va='bottom',
                style='italic')

    # ---------------- lane I : left to right
    L1 = [('ZC199', r'$\beta$, signs divided out'),
          ('ZC200', r'$a(S)=0\Leftrightarrow$ commuting'),
          ('ZC201', r'signature $\mathrm{Cl}(3,0)$'),
          ('ZC202', r'$k=1$:  $T_0,T_1,T_2$'),
          ('ZC203', r'$k=2$:  $9+6$'),
          ('ZC204', 'bonds are the units'),
          ('ZC205', r'$k=3,4$: monogamy'),
          ('GAP-ZC205-01', '1134 left whole')]
    for i, (t, s) in enumerate(L1):
        node(i, YI, t, s, DEEP if i < 7 else AMB, fs=7.0 if i < 7 else 6.0)
    chain(list(range(8)), YI, GREY)

    # ---------------- lane II row A : right to left
    L2A = [(7, 'pair-refine', r'$1134=972+162$'),
           (6, r'$S_4$ orbits', '30 and 78'),
           (5, 'containment', 'refused, then sharpened'),
           (4, r'$S_3$ only', 'the test was vacuous'),
           (3, 'order 96', r'exhaustive over $8!$'),
           (2, r'$\mathbb{Z}_2\times B_3$', 'hub is a fixed point')]
    for pos, t, s in L2A:
        node(pos, YA, t, s, AMB, fs=6.9, ss=5.3)
    chain([7, 6, 5, 4, 3, 2], YA, AMB)
    drop(7, YI, YA + H)

    # ---------------- lane II row B : left to right
    L2B = [(2, 'combined 2304', r'$162\to8$ orbits'),
           (3, r'$3\times2$ grid', r'six $\cong S_3\times\mathbb{Z}_2$'),
           (4, 'stab 256', r'$D_4\times\mathrm{Syl}_2$'),
           (5, 'PM-ZC205-04', 'ZC200 recount: 6, not 9')]
    for pos, t, s in L2B:
        node(pos, YB, t, s, RED if pos == 5 else AMB,
             fs=6.2 if pos == 5 else 6.9, ss=5.2)
    chain([2, 3, 4, 5], YB, AMB)
    drop(2, YA, YB + H, AMB)

    # ---------------- lane III : right to left
    L3 = [(5, 're-verify', 'every addendum claim'),
          (4, 'diagonal read', r'$3\,(|D|{=}8)+3\,(|D|{=}4)$'),
          (3, r'$D=T_0,T_1,T_2$', 'THM-03: the loop'),
          (2, 'grade orbits', r'refused: $b=0$ vs $b=2$'),
          (1, r'$3{+}3$ = Diag-orbits', 'THM-04: the reason'),
          (0, 'GAP-ZC206-01', r'the $972$ interior')]
    for pos, t, s in L3:
        node(pos, YIII, t, s, AMB if pos == 0 else GRN,
             fs=6.1 if pos in (0, 1) else 6.9, ss=5.2)
    chain([5, 4, 3, 2, 1, 0], YIII, GRN)
    drop(5, YB, YIII + H)

    # ---------------- cross-lane, dashed
    # PM-ZC205-04 -> ZC200
    ax.add_patch(FancyArrowPatch((X[5] + W / 2, YB), (X[1] + W / 2, YI),
                 arrowstyle='-|>', mutation_scale=8, color=RED, lw=1.0,
                 linestyle=(0, (3, 2)), connectionstyle='arc3,rad=0.30'))
    ax.text(1.35, 5.98, 'a later recount corrects an earlier census',
            fontsize=5.8, color=RED, style='italic')
    # ZC202 -> D = T_i, straight down the gutter
    gx = X[3] + W + 0.06
    ax.add_patch(FancyArrowPatch((X[3] + W, YI + H / 2), (gx, YI + H / 2),
                 arrowstyle='-', color=PLUM, lw=1.0, linestyle=(0, (3, 2))))
    ax.add_patch(FancyArrowPatch((gx, YI + H / 2), (gx, YIII + H / 2),
                 arrowstyle='-', color=PLUM, lw=1.0, linestyle=(0, (3, 2))))
    ax.add_patch(FancyArrowPatch((gx, YIII + H / 2), (X[3] + W, YIII + H / 2),
                 arrowstyle='-|>', mutation_scale=8, color=PLUM, lw=1.0,
                 linestyle=(0, (3, 2))))
    ax.text(gx + 0.12, 6.22, r'$T_i$ returns, five papers later',
            fontsize=5.8, color=PLUM, style='italic', ha='left')
    # 3x2 grid -> 3+3 = Diag
    ax.add_patch(FancyArrowPatch((X[3], YB + H / 2), (X[1] + W / 2, YIII + H),
                 arrowstyle='-|>', mutation_scale=8, color=AMB, lw=1.0,
                 linestyle=(0, (3, 2)), connectionstyle='arc3,rad=0.26'))
    ax.text(0.55, 2.72, 'the grid is why the split is $3+3$', fontsize=5.8,
            color=AMB, style='italic')

    ax.text(6.25, 8.60, 'Fig. 5 — the route: what was already known, what the '
                        'addendum run found, what this paper adds',
            ha='center', fontsize=8.6, color=DEEP, weight='bold')
    ax.text(0.14, 0.28, 'solid: order of work, read along the arrows.   '
                        'dashed: a later result reaching back onto an earlier '
                        'object.', fontsize=5.8, color=GREY)
    fig.tight_layout()
    fig.savefig('fig_zc206_route.png', bbox_inches='tight')
    plt.close(fig)


for f in (fig1, fig2, fig3, fig4, fig5):
    f()
    print('ok', f.__name__)
