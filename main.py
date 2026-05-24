from node import Node
from config import *
from ch_selection import select_cluster_heads
from routing import transmit
from visualize import plot_network
from metrics import Metrics
import matplotlib.pyplot as plt

nodes = [Node(i, X_AXIS, Y_AXIS, INIT_ENERGY) for i in range(NUM_NODES)]
metrics = Metrics()

plt.figure(1)

for r in range(1, MAX_ROUNDS + 1):

    if sum(n.energy > 0 for n in nodes) == 0:
        print("All nodes dead at round", r)
        break

    select_cluster_heads(nodes)
    packets = transmit(nodes)
    metrics.update(nodes, packets)

    plot_network(nodes, r)

# 🔥 TURN OFF INTERACTIVE MODE
plt.ioff()

# ---------- MATLAB STYLE GRAPHS ----------

plt.figure()
plt.plot(metrics.residual_energy, 'b-o')
plt.xlabel("Rounds")
plt.ylabel("Residual Energy (J)")
plt.title("Residual Energy vs Rounds (Hybrid LEACH + LSTM)")
plt.grid(True)

plt.figure()
plt.plot(metrics.alive_nodes, 'r-o')
plt.xlabel("Rounds")
plt.ylabel("Alive Nodes")
plt.title("Network Lifetime vs Rounds")
plt.grid(True)

plt.figure()
plt.plot(metrics.packets_to_bs, 'g-o')
plt.xlabel("Rounds")
plt.ylabel("Packets to Sink")
plt.title("Packets Delivered to Sink")
plt.grid(True)

# ✅ ONE SINGLE SHOW
plt.show()
