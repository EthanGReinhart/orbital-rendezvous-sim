from cw_dynamics import cw_dynamics
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

#----------------
#  USER INPUTS
#----------------
n=0.001 #mean motion (rad/s)

#initial state
#Note this is the state of the chaser RELATIVE to the RSO
state0 = [10, 15, 0, 0, 0, 0 ]

#sim run time
t0 = 0
tf = 5000

#save the solution at these points
t_eval = np.linspace(t0, tf, 1000)

sol = solve_ivp(lambda t, y: cw_dynamics(t, y, n), (t0,tf), state0, t_eval=t_eval)

# -----------------------------
# 3. EXTRACT RESULTS
# -----------------------------
x = sol.y[0]
y = sol.y[1]
z = sol.y[2]


# -----------------------------
# 4. PLOT RESULTS
# -----------------------------
plt.figure()
plt.plot(x, y)
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Relative Trajectory (CW)")
plt.grid()
plt.axis("equal")
plt.show()

plt.plot(sol.t, sol.y[0], label="x")
plt.plot(sol.t, sol.y[1], label="y")
plt.plot(sol.t, sol.y[2], label="z")

plt.xlabel("Time (s)")
plt.ylabel("Position (m)")
plt.legend()
plt.title("Position vs Time")
plt.show()