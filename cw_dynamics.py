import numpy as np

def cw_dynamics(t, state,n, u=np.zeros(3)):

    #gather state variables
    x, y,z, vx,vy,vz = state
    ux, uy, uz = u

    #CW equations (no control yet)
    ax = 2*n*vy + 3*n**2*x + ux
    ay = -2*n*vx + uy
    az = -n**2*z + uz

    #return the state derivatives
    return [vx, vy, vz, ax, ay, az]


