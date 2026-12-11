# Define libraries
from math import log, pi

#Define variables
r_pipe = 0.025        # m, outer radius of the bare pipe
L = 1.0               # m, length being modeled
k = 0.04              # W/(m K), insulation
h = 10.0              # W/(m^2 K), outside convection
T_pipe = 80.0         # deg C, bare-pipe outer surface
T_air = 20.0          # deg C, far from the pipe
Q_target = 12.0       # W, over length L
delta_T = T_pipe - T_air

#Create functions for resistance, heat loss, residual, slope, and main (solve_radius)
def resistance(r):
    R_cond = log(r / r_pipe) / (2 * pi * k * L)
    R_conv = 1 / (h * 2 * pi * r * L)
    return R_cond + R_conv

def heat_loss(r):
    return delta_T / resistance(r)

def residual(r):
    return heat_loss(r) - Q_target

def slope(r):
    dR_dr = (1 / (2 * pi * k * L * r)
             - 1 / (2 * pi * h * L * r**2))
    return -delta_T * dR_dr / resistance(r)**2

def solve_radius(lo, hi, r, tol_W=1e-6, max_iter=30):
    if not r_pipe <= lo < r < hi or lo < k / h:
        raise ValueError("Use a physical bracket on the cooling branch.")

    f_lo, f_hi = residual(lo), residual(hi)
    if abs(f_lo) <= tol_W:
        return lo
    if abs(f_hi) <= tol_W:
        return hi
    if not (f_lo > 0 > f_hi):
        raise ValueError("Choose bounds on opposite sides of the target.")

    for i in range(max_iter):
        error = residual(r)
        print(f"{i:2d}  {(r-r_pipe)*1000:9.3f}  {heat_loss(r):10.6f}")
        if abs(error) <= tol_W:
            return r

        if error > 0:
            lo = r        # still losing too much heat
        else:
            hi = r        # losing less than the target

        gradient = slope(r)
        trial = r - error / gradient if abs(gradient) > 1e-12 else r
        r = trial if lo < trial < hi else (lo + hi) / 2

    raise RuntimeError("Solver did not converge.")

    print(" i  thickness_mm      Q_W")
r_outer = solve_radius(lo=r_pipe, hi=0.125, r=0.036)
thickness_mm = 1000 * (r_outer - r_pipe)

print(f"Required insulation: {thickness_mm:.3f} mm")
print(f"Heat loss: {heat_loss(r_outer):.6f} W over {L:g} m")