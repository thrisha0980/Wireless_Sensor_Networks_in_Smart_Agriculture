from energy_model import *
from config import *

def transmit(nodes):
    packets = 0
    CH = [n for n in nodes if n.type == 'C' and n.energy > 0]

    for n in nodes:
        if n.energy <= 0:
            continue

        if n.type == 'C':
            d = n.distance(SINK_X, SINK_Y)
            n.energy -= tx_energy(d)
            packets += 1   # CH → Sink
        else:
            if not CH:
                continue
            ch = min(CH, key=lambda c: n.distance(c.x, c.y))
            d = n.distance(ch.x, ch.y)
            n.energy -= tx_energy(d)
            ch.energy -= rx_energy()

    return packets
