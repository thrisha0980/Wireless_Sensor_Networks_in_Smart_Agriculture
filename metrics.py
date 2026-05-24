class Metrics:
    def __init__(self):
        self.residual_energy = []
        self.alive_nodes = []
        self.packets_to_bs = []

    def update(self, nodes, packets):
        alive = sum(n.energy > 0 for n in nodes)
        avg_energy = sum(n.energy for n in nodes if n.energy > 0) / max(alive, 1)

        self.alive_nodes.append(alive)
        self.residual_energy.append(avg_energy)
        self.packets_to_bs.append(packets)
