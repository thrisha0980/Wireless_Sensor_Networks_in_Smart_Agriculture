from config import *
def tx_energy(d): return (E_TX*PACKET_SIZE)+(E_AMP*PACKET_SIZE*(d**2))
def rx_energy(): return (E_RX*PACKET_SIZE)+E_DA
