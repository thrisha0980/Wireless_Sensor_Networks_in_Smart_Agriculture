import matplotlib.pyplot as plt
from config import *

plt.ion()   # 🔥 INTERACTIVE MODE (CRITICAL)

def plot_network(nodes, r):
    plt.figure(1)
    plt.clf()

    for n in nodes:
        if n.energy <= 0:
            plt.plot(n.x, n.y, 'ro')
        elif n.type == 'C':
            plt.plot(n.x, n.y, 'k*', markersize=12)
        else:
            plt.plot(n.x, n.y, 'go')

    plt.plot(SINK_X, SINK_Y, 'bx', markersize=12)
    plt.title(f"Hybrid LEACH + LSTM | Round {r}")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.pause(0.05)   # MATLAB-like animation speed
