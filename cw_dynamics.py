import numpy as np

def cw_dynamics(t, state,n):

    #gather state variables
    x, y,z, vx,vy,vz = state

    #CW equations (no control yet)
    ax = 2*n*vy + 3*n**2*x
    ay = -2*n*vx
    az = -n**2*z

    #return the state derivatives
    return [vx, vy, vz, ax, ay, az]


