
import matplotlib.pyplot as plt
from insulation import heat_loss, solve_radius, r_pipe, Q_target

# x is thickness in mm. The solver takes outer radius in m.
thickness_mm = list(range(101))
loss_W = [heat_loss(r_pipe + t / 1000) for t in thickness_mm]

r_solution = solve_radius(r_pipe, 0.125, 0.036)
solution_mm = 1000 * (r_solution - r_pipe)

fig, ax = plt.subplots()
ax.plot(thickness_mm, loss_W, label="Predicted heat loss")
ax.axhline(Q_target, color="gray", linestyle="--", label="12 W target")
ax.scatter(solution_mm, heat_loss(r_solution), color="red", zorder=3,
           label=f"Newton solution: {solution_mm:.1f} mm")
ax.set(xlabel="Insulation thickness (mm)", ylabel="Heat loss over 1 m (W)")
ax.legend()
fig.savefig("insulation_plot.png", dpi=150, bbox_inches="tight")