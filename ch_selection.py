from lstm_predict import predict_CH
from config import *
import numpy as np
def select_cluster_heads(nodes):
 s=[]
 for n in nodes:
  if n.energy<=0: s.append(0); continue
  d=n.distance(SINK_X,SINK_Y); e=n.energy/INIT_ENERGY
  l=predict_CH([n.energy,d,n.was_CH])
  s.append(0.5*l+0.3*e+0.2*(1/(1+d)))
 t=np.mean(s)
 for i,n in enumerate(nodes):
  n.type='C' if s[i]>t else 'N'; n.was_CH=1 if n.type=='C' else 0