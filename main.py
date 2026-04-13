import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp

from cw_dynamics import cw_dynamics
#----------------
#  USER INPUTS
#----------------
n=0.001 #mean motion (rad/s)

#initial state
#Note this is the state of the chaser RELATIVE to the RSO
state0 = [30, -20, 0, 0, 0, 0]

#sim run time
t0 = 0
tf = 1500

#save the solution at these points
t_eval = np.linspace(t0, tf, 100)

#PD controller
def PD_controller(state):
    x, y, z, vx, vy, vz = state

    #set gains
    kpx, kpy, kpz = 0.00005, 0.00005, 0.00005
    kdx, kdy, kdz = 0.015, 0.015, 0.015

    ux=-kpx*x-kdx*vx
    uy=-kpy*y-kdy*vy
    uz=-kpz*z-kdz*vz
    return np.array([ux, uy, uz])

def controlled_dynamics(t, state):
    u = PD_controller(state)
    return cw_dynamics(t, state, n, u)

sol = solve_ivp(controlled_dynamics, [0, tf], state0, t_eval=t_eval)

# -----------------------------
#EXTRACT RESULTS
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

plt.plot(sol.t, sol.y[3], label="vx")
plt.plot(sol.t, sol.y[4], label="vy")
plt.plot(sol.t, sol.y[5], label="vz")

plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.legend()
plt.title("Velocity vs Time")
plt.show()

# -----------------------------
# X vs Time
# -----------------------------
plt.figure()
plt.plot(sol.t, sol.y[0])
plt.xlabel("Time (s)")
plt.ylabel("x (m)")
plt.title("x vs Time")
plt.grid()
plt.show()


# -----------------------------
# Y vs Time
# -----------------------------
plt.figure()
plt.plot(sol.t, sol.y[1])
plt.xlabel("Time (s)")
plt.ylabel("y (m)")
plt.title("y vs Time")
plt.grid()
plt.show()

# -----------------------------
# 5. 3D animation
# -----------------------------


