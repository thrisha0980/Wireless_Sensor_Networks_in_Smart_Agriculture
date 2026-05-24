import numpy as np
from tensorflow.keras.models import load_model
m=load_model('lstm_ch_model.h5')
def predict_CH(f): return m.predict(np.array(f).reshape(1,1,-1))[0][0]
