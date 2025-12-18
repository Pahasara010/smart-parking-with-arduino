import matplotlib.pyplot as plt
plt.ion()
fig, ax = plt.subplots()
x, y = [], []
line, = ax.plot([], [])

def update_plot(seq, dist, status):
    x.append(seq)
    y.append(dist)
    line.set_xdata(x)
    line.set_ydata(y)
    ax.relim()
    ax.autoscale_view()
    fig.patch.set_facecolor("red" if status=="OCCUPIED" else "green")
    plt.pause(0.01)
