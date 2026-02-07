import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.cm as cm

# ---------- Parametry Lorenza ----------
sigma = 10.0
rho = 28.0
beta = 8.0 / 3.0

dt = 0.01
steps = 8000

# ---------- Warunki początkowe ----------
x, y, z = 1.0, 1.0, 1.0
xs, ys, zs = [], [], []

for _ in range(steps):
    dx = sigma * (y - x)
    dy = x * (rho - z) - y
    dz = x * y - beta * z

    x += dx * dt
    y += dy * dt
    z += dz * dt

    xs.append(x)
    ys.append(y)
    zs.append(z)

# ---------- Wykres ----------
fig = plt.figure(figsize=(7, 7), facecolor='black')
ax = fig.add_subplot(projection='3d', facecolor='black')

ax.xaxis.set_pane_color((0, 0, 0, 1))
ax.yaxis.set_pane_color((0, 0, 0, 1))
ax.zaxis.set_pane_color((0, 0, 0, 1))

ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.zaxis.label.set_color('white')
ax.grid(False)


ax.set_xlim(-20, 20)
ax.set_ylim(-30, 30)
ax.set_zlim(0, 50)
ax.set_title("Atraktor Lorenza – kolor = czas")

cmap = cm.plasma  # <- możesz zmienić!

lines = []

line, = ax.plot([], [], [], lw=1)

def update(frame):
    line.set_data(xs[:frame], ys[:frame])
    line.set_3d_properties(zs[:frame])
    line.set_color(cm.plasma(frame / steps))
    return line,


ani = FuncAnimation(fig, update, frames=steps, interval=20, blit=True)


plt.show()
