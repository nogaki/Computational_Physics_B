from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

out = Path(__file__).parent / "figures"
out.mkdir(exist_ok=True)
plt.rcParams.update({"font.size": 10, "axes.labelsize": 10, "axes.titlesize": 11})
rng = np.random.default_rng(2026)

# Use the same seed, sample sizes, and generation order as week8.ipynb.
N_max = 1_000_000
x = rng.uniform(0.0, np.pi, size=N_max)
samples = np.pi * np.sin(x)
cumulative = np.cumsum(samples)
N_values = np.array([100, 1_000, 10_000, 100_000, 1_000_000])
estimates = cumulative[N_values - 1] / N_values
exact = 2.0
variance = np.pi**2 / 2 - exact**2
standard_errors = np.sqrt(variance / N_values)
fig, ax = plt.subplots(figsize=(6.7, 3.5))
ax.errorbar(N_values, estimates, yerr=3*standard_errors, fmt="o", capsize=3, label="estimate with $\\pm3$ standard errors")
ax.axhline(exact, color="#C0504D", linestyle="--", label="exact value: 2")
ax.set_xscale("log")
ax.set(xlabel="number of samples $N$", ylabel="integral estimate", title="$\\int_0^\\pi \\sin x\\,dx$")
ax.grid(alpha=.2)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(out / "sin_monte_carlo.pdf")
plt.close(fig)

N_plot = 1_000
points = rng.random((N_plot, 2))
inside = np.sum(points**2, axis=1) <= 1.0
angle = np.linspace(0, np.pi/2, 300)
fig, ax = plt.subplots(figsize=(5.5, 4.4))
ax.plot(np.cos(angle), np.sin(angle), color="black", label="quarter circle")
ax.scatter(points[inside, 0], points[inside, 1], s=8, color="#C0504D", label="inside")
ax.scatter(points[~inside, 0], points[~inside, 1], s=8, color="#4472C4", label="outside")
ax.set(xlabel="$x$", ylabel="$y$", xlim=(0, 1), ylim=(0, 1))
ax.set_aspect("equal")
ax.legend(frameon=False, markerscale=1.5)
fig.tight_layout()
fig.savefig(out / "circle_points.pdf")
plt.close(fig)

N_pi = 500_000
points_pi = rng.random((N_pi, 2))
inside_pi = np.sum(points_pi**2, axis=1) <= 1.0
cum_hits = np.cumsum(inside_pi)
checkpoints = np.array([100, 1_000, 10_000, 100_000, 500_000])
pi_estimates = 4*cum_hits[checkpoints-1]/checkpoints
pi_se = 4*np.sqrt((np.pi/4)*(1-np.pi/4)/checkpoints)
fig, ax = plt.subplots(figsize=(6.7, 3.5))
ax.errorbar(checkpoints, pi_estimates, yerr=3*pi_se, fmt="o", capsize=3, label="estimate with $\\pm3$ standard errors")
ax.axhline(np.pi, color="#C0504D", linestyle="--", label="$\\pi$")
ax.set_xscale("log")
ax.set(xlabel="number of samples $N$", ylabel="estimate of $\\pi$", title="Monte Carlo estimate of circle area")
ax.grid(alpha=.2)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(out / "pi_convergence.pdf")
plt.close(fig)

def action(x):
    return 0.5*x**2

def metropolis(steps, x_initial, random_generator):
    x = float(x_initial)
    chain = np.empty(steps + 1)
    chain[0] = x
    for i in range(steps):
        proposal = x + random_generator.uniform(-1.0, 1.0)
        probability = min(1.0, np.exp(action(x)-action(proposal)))
        if random_generator.random() < probability:
            x = proposal
        chain[i+1] = x
    return chain

chain = metropolis(50_000, 0.0, rng)
grid = np.linspace(-5, 5, 500)
normal = np.exp(-0.5*grid**2)/np.sqrt(2*np.pi)
fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.2), sharey=True)
for ax, count, bins in zip(axes, [100, 1_000, 50_000], [10, 25, 60]):
    ax.hist(chain[1:count+1], bins=bins, density=True, alpha=.55, label="MCMC")
    ax.plot(grid, normal, color="#C0504D", label="standard normal")
    ax.set_title(f"$N={count:,}$")
    ax.set_xlabel("$x$")
axes[0].set_ylabel("probability density")
axes[-1].legend(frameon=False)
fig.tight_layout()
fig.savefig(out / "metropolis_gaussian.pdf")
plt.close(fig)

with plt.rc_context({"font.size": 10, "axes.labelsize": 10, "axes.titlesize": 10.5}):
    fig, (ax_trace, ax_hist) = plt.subplots(
        1, 2, figsize=(8.2, 2.55), sharey=True,
        gridspec_kw={"width_ratios": [2.7, 1.15], "wspace": 0.16},
    )
    k_show = 250
    steps_show = np.arange(1, k_show + 1)
    ax_trace.plot(steps_show, chain[1:k_show + 1], color="#4472C4", linewidth=0.9, alpha=0.9)
    ax_trace.set(xlim=(1, k_show), ylim=(-3.6, 3.6), xlabel="step $k$", ylabel="state $x_k$",
                 title=r"Markov chain history: $x_1 \to x_2 \to \cdots$")
    ax_trace.grid(alpha=0.22)
    for side in ("top", "right"):
        ax_trace.spines[side].set_visible(False)

    ax_hist.hist(chain[1:], bins=36, density=True, orientation="horizontal",
                 color="#8FAADC", edgecolor="#4472C4", linewidth=0.45, alpha=0.85,
                 label="history")
    ax_hist.plot(normal, grid, color="#C0504D", linewidth=1.8, label="$P(x)$")
    ax_hist.set(xlabel="density", xlim=(0, 0.48), title=r"frequency $\approx P(x)$")
    ax_hist.tick_params(labelleft=False)
    ax_hist.grid(alpha=0.22, axis="y")
    for side in ("top", "right"):
        ax_hist.spines[side].set_visible(False)
    ax_hist.legend(frameon=False, loc="upper right", fontsize=8.5, handlelength=1.4)

    ax_trace.annotate(
        "", xy=(1.075, 0.5), xytext=(1.015, 0.5),
        xycoords="axes fraction", textcoords="axes fraction",
        arrowprops=dict(arrowstyle="-|>", color="#2F5597", lw=1.6, mutation_scale=13),
        annotation_clip=False,
    )
    fig.subplots_adjust(left=0.09, right=0.985, bottom=0.19, top=0.86)
    fig.savefig(out / "mcmc_history_concept.pdf")
    plt.close(fig)
