from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Polygon

out = Path(__file__).parent / "figures"
out.mkdir(exist_ok=True)
plt.rcParams.update({"font.size": 10, "axes.labelsize": 10, "axes.titlesize": 11})

def f(x):
    return x**4 - 2*x + 2

a, b, n = 0.0, 2.0, 4
h = (b - a) / n
x = np.linspace(a, b, 500)

fig, ax = plt.subplots(figsize=(6.7, 3.5))
ax.plot(x, f(x), color="#C0504D", label="$f(x)$")
for i in range(n):
    mid = a + (i + 0.5) * h
    ax.add_patch(Rectangle((a + i*h, 0), h, f(mid), facecolor="#8FAADC", edgecolor="#4472C4", alpha=.72))
ax.set(xlim=(a, b), xlabel="$x$", ylabel="$f(x)$", title="Composite midpoint rule ($N=4$)")
ax.legend(frameon=False)
ax.grid(alpha=.2)
fig.tight_layout()
fig.savefig(out / "midpoint_rule.pdf")
plt.close(fig)

fig, ax = plt.subplots(figsize=(6.7, 3.5))
ax.plot(x, f(x), color="#C0504D", label="$f(x)$")
for i in range(n):
    x0, x1 = a + i*h, a + (i+1)*h
    y0, y1 = f(x0), f(x1)
    ax.fill([x0, x0, x1, x1], [0, y0, y1, 0], color="#8FAADC", alpha=.55)
    ax.plot([x0, x1], [y0, y1], color="#4472C4", linewidth=1.5, label="linear interpolation" if i == 0 else None)
ax.set(xlim=(a, b), xlabel="$x$", ylabel="$f(x)$", title="Composite trapezoidal rule ($N=4$)")
ax.legend(frameon=False)
ax.grid(alpha=.2)
fig.tight_layout()
fig.savefig(out / "trapezoid_rule.pdf")
plt.close(fig)

# Single-interval figures for the definitions of I, M and T.
g = lambda t: t**2 + 1
xs = np.linspace(a, b, 400)
mid = (a + b) / 2
with plt.rc_context({"font.size": 12, "axes.labelsize": 12,
                     "xtick.labelsize": 12, "ytick.labelsize": 12}):
    fig, ax = plt.subplots(figsize=(3.6, 1.7))
    ax.fill_between(xs, 0, g(xs), color="#F4CCCC", alpha=.75, linewidth=0)
    ax.add_patch(Rectangle((a, 0), b-a, g(mid), facecolor="#8FAADC",
                           edgecolor="#4472C4", alpha=.40, linewidth=1.3))
    ax.plot(xs, g(xs), color="#C0504D", linewidth=1.8)
    ax.plot([mid, mid], [0, g(mid)], color="#4472C4",
            linestyle=(0, (3, 2)), linewidth=1.0)
    ax.plot([mid], [g(mid)], "o", color="#C0504D", markersize=3.5)
    ax.text(0.50, 1.45, "$M$", fontsize=16, color="#2F5597", ha="center")
    ax.text(1.55, 2.55, "$I$", fontsize=16, color="#C0504D", ha="center")
    ax.set_xlim(a, b)
    ax.set_ylim(0, 5.6)
    ax.set_xticks([a, mid, b])
    ax.set_xticklabels(["$a$", "$(a+b)/2$", "$b$"])
    ax.set_yticks([])
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    ax.grid(alpha=.2, axis="x")
    fig.tight_layout(pad=.12)
    fig.savefig(out / "midpoint_single.pdf")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(3.6, 1.7))
    ax.fill_between(xs, 0, g(xs), color="#F4CCCC", alpha=.75, linewidth=0)
    ax.add_patch(Polygon([[a, 0], [a, g(a)], [b, g(b)], [b, 0]], closed=True,
                         facecolor="#8FAADC", edgecolor="#4472C4",
                         alpha=.40, linewidth=1.3))
    ax.plot(xs, g(xs), color="#C0504D", linewidth=1.8)
    ax.plot([a, b], [g(a), g(b)], color="#4472C4", linewidth=1.3)
    ax.plot([a, b], [g(a), g(b)], "o", color="#C0504D", markersize=3.5)
    ax.text(1.58, 3.95, "$T$", fontsize=16, color="#2F5597", ha="center")
    ax.text(1.00, 1.00, "$I$", fontsize=16, color="#C0504D", ha="center")
    ax.set_xlim(a, b)
    ax.set_ylim(0, 5.6)
    ax.set_xticks([a, b])
    ax.set_xticklabels(["$a$", "$b$"])
    ax.set_yticks([g(a), g(b)])
    ax.set_yticklabels(["$f(a)$", "$f(b)$"])
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    ax.grid(alpha=.2, axis="x")
    fig.tight_layout(pad=.12)
    fig.savefig(out / "trapezoid_single.pdf")
    plt.close(fig)

# Low-density concept figures for the composite midpoint and trapezoid rules.
nodes = [a, (a+b)/2, b]
mids = [(nodes[0]+nodes[1])/2, (nodes[1]+nodes[2])/2]
with plt.rc_context({"font.size": 11, "xtick.labelsize": 12,
                     "ytick.labelsize": 12}):
    fig, ax = plt.subplots(figsize=(3.6, 1.7))
    for k in range(2):
        ax.add_patch(Rectangle((nodes[k], 0), nodes[k+1]-nodes[k], g(mids[k]),
                               facecolor="#8FAADC", edgecolor="#4472C4",
                               alpha=.40, linewidth=1.2))
    for xn in nodes:
        ax.plot([xn, xn], [0, 5.4], color="#888888",
                linestyle=(0, (2, 2)), linewidth=.7, zorder=0)
    ax.plot(xs, g(xs), color="#C0504D", linewidth=1.7, zorder=3)
    ax.plot(mids, [g(m) for m in mids], "o", color="#C0504D",
            markersize=3.5, zorder=4)
    ax.annotate("", xy=(nodes[2], .18), xytext=(nodes[1], .18),
                arrowprops=dict(arrowstyle="<->", color="#2F5597", lw=.9))
    ax.text((nodes[1]+nodes[2])/2, .28, "$h$", color="#2F5597",
            ha="center", va="bottom", fontsize=12)
    ax.annotate("", xy=(mids[0], g(mids[0])), xytext=(mids[0], 0),
                arrowprops=dict(arrowstyle="<->", color="#2F5597", lw=.9))
    ax.text(mids[0]+.05, .95, "$f(x_{1/2})$", color="#2F5597",
            fontsize=11, ha="left", va="center")
    ax.text(mids[0], g(mids[0])+.22, "$x_{1/2}$", ha="center",
            va="bottom", fontsize=13)
    ax.annotate("$x_{3/2}$", xy=(mids[1], g(mids[1])), xytext=(1.22, 3.55),
                ha="center", va="bottom", fontsize=13,
                arrowprops=dict(arrowstyle="-", color="#888888", lw=.7,
                                shrinkA=2, shrinkB=2))
    ax.set_xlim(a, b)
    ax.set_ylim(0, 5.4)
    ax.set_xticks(nodes)
    ax.set_xticklabels(["$a=x_0$", "$x_1$", "$b=x_2$"])
    ax.set_yticks([])
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    fig.tight_layout(pad=.08)
    fig.savefig(out / "midpoint_composite_concept.pdf")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(3.6, 1.7))
    for k in range(2):
        x0, x1 = nodes[k], nodes[k+1]
        ax.add_patch(Polygon([[x0, 0], [x0, g(x0)], [x1, g(x1)], [x1, 0]],
                             closed=True, facecolor="#8FAADC",
                             edgecolor="#4472C4", alpha=.35, linewidth=1.2))
    for xn in nodes:
        ax.plot([xn, xn], [0, 5.4], color="#888888",
                linestyle=(0, (2, 2)), linewidth=.7, zorder=0)
    ax.plot(nodes, [g(xn) for xn in nodes], color="#4472C4",
            linewidth=1.5, zorder=3)
    ax.plot(xs, g(xs), color="#C0504D", linewidth=1.7, zorder=4)
    ax.plot(nodes, [g(xn) for xn in nodes], "o", color="#C0504D",
            markersize=3.5, zorder=5)
    ax.annotate("", xy=(nodes[1], .18), xytext=(nodes[0], .18),
                arrowprops=dict(arrowstyle="<->", color="#2F5597", lw=.9))
    ax.text((nodes[0]+nodes[1])/2, .28, "$h$", color="#2F5597",
            ha="center", va="bottom", fontsize=12)
    ax.annotate("$1/2$", xy=(nodes[0], g(nodes[0])), xytext=(0.10, 1.55),
                ha="left", va="bottom", fontsize=12.5, color="#2F5597",
                arrowprops=dict(arrowstyle="-", color="#888888", lw=.7,
                                shrinkA=2, shrinkB=2))
    ax.text(nodes[1], g(nodes[1])+.22, "$1$", ha="center", va="bottom",
            fontsize=12.5, color="#2F5597")
    ax.annotate("$1/2$", xy=(nodes[2], g(nodes[2])), xytext=(1.78, 4.95),
                ha="right", va="bottom", fontsize=12.5, color="#2F5597",
                arrowprops=dict(arrowstyle="-", color="#888888", lw=.7,
                                shrinkA=2, shrinkB=2))
    ax.set_xlim(a, b)
    ax.set_ylim(0, 5.4)
    ax.set_xticks(nodes)
    ax.set_xticklabels(["$a=x_0$", "$x_1$", "$b=x_2$"])
    ax.set_yticks([])
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    fig.tight_layout(pad=.08)
    fig.savefig(out / "trapezoid_composite_concept.pdf")
    plt.close(fig)

fig, ax = plt.subplots(figsize=(6.7, 3.5))
ax.plot(x, f(x), color="#C0504D", label="$f(x)$")
for i in range(0, n, 2):
    x0, xm, x1 = a + i*h, a + (i+1)*h, a + (i+2)*h
    coeff = np.polyfit([x0, xm, x1], [f(x0), f(xm), f(x1)], 2)
    xx = np.linspace(x0, x1, 80)
    ax.plot(xx, np.polyval(coeff, xx), color="#4472C4",
            label="quadratic interpolation" if i == 0 else None)
    ax.plot([x0, x1], [f(x0), f(x1)], "o", color="#2F5597",
            markersize=4, clip_on=False)
    ax.plot([xm], [f(xm)], "D", color="#ED7D31", markersize=4,
            clip_on=False)
ax.axvline(a + 2*h, color="#888888", linestyle=(0, (2, 2)),
           linewidth=.8, alpha=.75, zorder=0)
ax.text(a + h, 12.5, "$[0,1]$", color="#666666",
        ha="center", va="center", fontsize=9)
ax.text(a + 3*h, 12.5, "$[1,2]$", color="#666666",
        ha="center", va="center", fontsize=9)
ax.set(xlim=(a-.04, b+.04), xlabel="$x$", ylabel="$f(x)$",
       title="Composite Simpson rule ($N=4$)")
ax.legend(frameon=False)
ax.grid(alpha=.2)
fig.tight_layout()
fig.savefig(out / "simpson_rule.pdf")
plt.close(fig)

exact = 6.4
ns = 2**np.arange(1, 8)
mid_errors, trap_errors, simpson_errors = [], [], []
for count in ns:
    step = (b-a)/count
    mids = a + (np.arange(count)+.5)*step
    nodes = np.linspace(a,b,count+1)
    mid_value = step*np.sum(f(mids))
    trap_value = step*(.5*f(a) + np.sum(f(nodes[1:-1])) + .5*f(b))
    weights = np.ones(count+1); weights[1:-1:2] = 4; weights[2:-1:2] = 2
    simpson_value = step/3*np.sum(weights*f(nodes))
    mid_errors.append(abs(mid_value-exact))
    trap_errors.append(abs(trap_value-exact))
    simpson_errors.append(abs(simpson_value-exact))
fig, ax = plt.subplots(figsize=(6.7, 3.5))
ax.loglog(ns, mid_errors, "o-", label="midpoint: $O(N^{-2})$")
ax.loglog(ns, trap_errors, "s-", label="trapezoid: $O(N^{-2})$")
ax.loglog(ns, simpson_errors, "^-", label="Simpson: $O(N^{-4})$")
ax.set(xlabel="number of subintervals $N$", ylabel="absolute error", title="$\\int_0^2 (x^4-2x+2)\\,dx=6.4$")
ax.grid(True, which="both", alpha=.2)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(out / "quadrature_convergence.pdf")
plt.close(fig)

runge = lambda x: 1 / (1 + 25*x**2)
nodes = np.linspace(-1, 1, 17)
coeff = np.polynomial.polynomial.polyfit(nodes, runge(nodes), deg=16)
xx = np.linspace(-1, 1, 600)
fig, ax = plt.subplots(figsize=(6.7, 3.5))
ax.plot(xx, runge(xx), color="#C0504D", label="Runge function")
ax.plot(xx, np.polynomial.polynomial.polyval(xx, coeff), color="#4472C4", label="degree-16 interpolation")
ax.plot(nodes, runge(nodes), "o", color="#70AD47", markersize=3, label="equally spaced nodes")
ax.set(xlabel="$x$", ylabel="$f(x)$", title="Oscillation near the interval ends")
ax.set_ylim(-.5, 1.15)
ax.grid(alpha=.2)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(out / "runge_interpolation.pdf")
plt.close(fig)
