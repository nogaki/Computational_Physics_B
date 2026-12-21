"""Reproduce the numerical ODE figures used in the lecture."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Rectangle


OUT = Path(__file__).parent / "figures"


def euler(f, x, t, h):
    return x + h * f(x, t)


def rk2(f, x, t, h):
    k1 = h * f(x, t)
    k2 = h * f(x + k1 / 2, t + h / 2)
    return x + k2


def rk4(f, x, t, h):
    k1 = h * f(x, t)
    k2 = h * f(x + k1 / 2, t + h / 2)
    k3 = h * f(x + k2 / 2, t + h / 2)
    k4 = h * f(x + k3, t + h)
    return x + (k1 + 2 * k2 + 2 * k3 + k4) / 6


def integrate(step, f, x0, t0, h, nsteps):
    t = t0 + h * np.arange(nsteps + 1)
    x = np.empty(nsteps + 1)
    x[0] = x0
    for n in range(nsteps):
        x[n + 1] = step(f, x[n], t[n], h)
    return t, x


def adaptive_rk4(f, x0, t0, t_end, h0, tol):
    t, x, h = float(t0), float(x0), h0
    ts, xs, steps = [t], [x], []
    while t < t_end:
        h = min(h, t_end - t)
        full = rk4(f, x, t, h)
        half = rk4(f, rk4(f, x, t, h / 2), t + h / 2, h / 2)
        error = abs(half - full) / 15
        if not np.isfinite(error) or not np.isfinite(h):
            raise RuntimeError("non-finite RK4 step; reduce initial step size h0")
        factor = 2.0 if error == 0 else np.clip(
            0.9 * (tol / error) ** 0.2, 0.2, 2.0
        )
        if error <= tol:
            t += h
            x = half
            ts.append(t)
            xs.append(x)
            steps.append(h)
        h *= factor
        if t < t_end and h <= np.finfo(float).eps * max(1, abs(t)):
            raise RuntimeError("step size underflow")
    return np.asarray(ts), np.asarray(xs), np.asarray(steps)


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)

    def f(x, t):
        return -x**3 + np.sin(t)

    tref, xref = integrate(rk4, f, 0.0, 0.0, 10 / 2000, 2000)
    with plt.rc_context({"text.usetex": True, "font.family": "serif"}):
        fig, ax = plt.subplots(figsize=(5.0, 2.9), constrained_layout=True)
        ax.plot(tref, xref, color="0.6", lw=3, label=r"RK4, $N=2000$ (reference)")
        for (name, method), style in zip(
            (("Euler", euler), ("RK2", rk2), ("RK4", rk4)), ("s--", "^--", "o--")
        ):
            t, x = integrate(method, f, 0.0, 0.0, 10 / 15, 15)
            ax.plot(t, x, style, ms=7, lw=1.2, label=f"{name}, $N=15$")
        ax.set_xlabel(r"$t$", fontsize=14)
        ax.set_ylabel(r"$x(t)$", fontsize=14)
        ax.tick_params(labelsize=12)
        ax.legend(frameon=False, ncol=2, fontsize=11, loc="lower center",
                  bbox_to_anchor=(0.5, 1.0))
        ax.grid(alpha=0.3)
        save(fig, "ode_methods.pdf")

    exact = np.exp(-1)
    hs = np.array([1 / 10, 1 / 20, 1 / 40, 1 / 80])
    with plt.rc_context({"text.usetex": True, "font.family": "serif"}):
        fig, ax = plt.subplots(figsize=(5.0, 2.9), constrained_layout=True)
        for name, method, style in (
            (r"Euler ($\propto h$)", euler, "s-"),
            (r"RK2 ($\propto h^2$)", rk2, "^-"),
            (r"RK4 ($\propto h^4$)", rk4, "o-"),
        ):
            errors = []
            for h in hs:
                _, x = integrate(method, lambda x, t: -x, 1.0, 0.0, h, round(1 / h))
                errors.append(abs(x[-1] - exact))
            ax.loglog(hs, errors, style, ms=7, lw=1.2, label=name)
        ax.set_xticks(hs, [rf"$1/{round(1 / h)}$" for h in hs])
        ax.set_xticks([], minor=True)
        ax.set_xlabel(r"$h$", fontsize=14)
        ax.set_ylabel(r"$|x_N-x(1)|$", fontsize=14)
        ax.tick_params(labelsize=12)
        ax.legend(frameon=False, ncol=3, fontsize=11, loc="lower center",
                  bbox_to_anchor=(0.5, 1.0))
        ax.grid(which="both", alpha=0.3)
        save(fig, "ode_order.pdf")

    c = 15.0

    def stiff(x, t):
        return -c * x

    t_exact = np.linspace(0, 1, 300)
    x_exact = np.exp(-c * t_exact)
    methods = (
        ("Euler", euler, "stiff_euler.pdf"),
        ("RK4", rk4, "stiff_rk4.pdf"),
    )
    with plt.rc_context({"text.usetex": True, "font.family": "serif"}):
        for name, method, filename in methods:
            fig, ax = plt.subplots(figsize=(5.0, 2.9), constrained_layout=True)
            ax.plot(t_exact, x_exact, color="0.6", lw=3, label="exact")
            for n, style in ((4, "s--"), (8, "^--"), (16, "o--")):
                t, x = integrate(method, stiff, 1.0, 0.0, 1 / n, n)
                ax.plot(t, x, style, ms=6, lw=1.2, label=f"{name}, $h=1/{n}$")
            ax.set_xlabel(r"$t$", fontsize=14)
            ax.set_ylabel(r"$x(t)$", fontsize=14)
            ax.tick_params(labelsize=12)
            ax.legend(frameon=False, ncol=2, fontsize=11, loc="lower center",
                      bbox_to_anchor=(0.5, 1.0))
            ax.grid(alpha=0.3)
            save(fig, filename)

    with plt.rc_context({"text.usetex": True, "font.family": "serif"}):
        fig, ax = plt.subplots(figsize=(5.0, 2.9), constrained_layout=True)
        ax.plot(t_exact, x_exact, color="0.6", lw=3, label="exact")
        for n, style in ((4, "s--"), (8, "^--"), (16, "o--")):
            t = np.arange(n + 1) / n
            x = (1 + c / n) ** -np.arange(n + 1.0)
            ax.plot(t, x, style, ms=6, lw=1.2, label=f"backward Euler, $h=1/{n}$")
        ax.set_xlabel(r"$t$", fontsize=14)
        ax.set_ylabel(r"$x(t)$", fontsize=14)
        ax.tick_params(labelsize=12)
        ax.legend(frameon=False, ncol=2, fontsize=11, loc="lower center",
                  bbox_to_anchor=(0.5, 1.0))
        ax.grid(alpha=0.3)
        save(fig, "stiff_backward.pdf")

    ta, xa, steps = adaptive_rk4(f, 0.0, 0.0, 10.0, 1.0, 1e-5)
    assert np.isfinite(ta).all() and ta[-1] == 10.0
    with np.errstate(over="ignore", invalid="ignore"):
        try:
            adaptive_rk4(f, 1.0, 0.0, 10.0, 10.0, 1e-5)
        except RuntimeError as exc:
            assert "reduce initial step size" in str(exc)
        else:
            raise AssertionError("non-finite adaptive step did not stop")
    with plt.rc_context({"text.usetex": True, "font.family": "serif"}):
        fig, axes = plt.subplots(1, 2, figsize=(6.0, 2.9), constrained_layout=True)
        axes[0].plot(tref, xref, color="0.6", lw=3, label=r"RK4, $N=2000$")
        axes[0].plot(ta, xa, "o", ms=4, label="adaptive steps")
        axes[0].set_ylabel(r"$x(t)$", fontsize=14)
        fig.legend(frameon=False, ncol=2, fontsize=11, loc="outside upper center")
        axes[1].plot(ta[1:], steps, "o-", ms=4, lw=1.2)
        axes[1].set_ylabel(r"$h$", fontsize=14)
        for ax in axes:
            ax.set_xlabel(r"$t$", fontsize=14)
            ax.tick_params(labelsize=12)
            ax.grid(alpha=0.3)
        save(fig, "adaptive_rk4.pdf")

    with plt.rc_context({"text.usetex": True, "font.family": "serif"}):
        fig, ax = plt.subplots(figsize=(2.6, 3.0), constrained_layout=True)
        theta = np.deg2rad(35)
        bob = np.array([np.sin(theta), -np.cos(theta)])
        ax.add_patch(Rectangle((-0.4, 0), 0.8, 0.08, fill=False, hatch="////",
                               edgecolor="0.4", lw=0))
        ax.plot([-0.4, 0.4], [0, 0], color="0.2", lw=1.5)
        ax.plot([0, 0], [0, -1.15], "--", color="0.5", lw=1)
        ax.plot([0, bob[0]], [0, bob[1]], color="#245a9b", lw=2)
        ax.plot(0, 0, "o", color="black", ms=4)
        ax.plot(*bob, "o", color="#c53b3b", ms=14)
        ax.add_patch(Arc((0, 0), 0.6, 0.6, theta1=270,
                         theta2=270 + np.rad2deg(theta), color="#d17a00", lw=1.5))
        ax.text(0.09, -0.4, r"$\theta$", color="#d17a00", fontsize=16)
        ax.text(bob[0] / 2 + 0.06, bob[1] / 2 + 0.04, r"$L$", fontsize=16)
        ax.text(bob[0] + 0.1, bob[1] + 0.04, r"$m$", fontsize=16, color="#c53b3b")
        ax.annotate("", bob + np.array([0, -0.4]), bob,
                    arrowprops=dict(arrowstyle="-|>", color="#c53b3b", lw=1.5))
        ax.text(bob[0] + 0.07, bob[1] - 0.36, r"$mg$", fontsize=16, color="#c53b3b")
        ax.set(xlim=(-0.45, 0.85), ylim=(-1.3, 0.12))
        ax.set_aspect("equal")
        ax.axis("off")
        save(fig, "pendulum_scheme.pdf")


if __name__ == "__main__":
    main()
