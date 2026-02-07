import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def lorenz(t, state, sigma=10, rho=28, beta=8/3):
    x, y, z = state
    return [
        sigma * (y - x),
        x * (rho - z) - y,
        x * y - beta * z
    ]

t_span = (0, 40)
t_eval = np.linspace(*t_span, 10000)
initial_state = [1, 1, 1]

sol = solve_ivp(lorenz, t_span, initial_state, t_eval=t_eval)

fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.plot(sol.y[0], sol.y[1], sol.y[2])
plt.show()
