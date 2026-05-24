import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM,Dense
X=np.random.rand(200,1,3); y=(X[:,:,0]>0.25).astype(int)
m=Sequential([LSTM(32,input_shape=(1,3)),Dense(1,activation='sigmoid')])
m.compile('adam','binary_crossentropy'); m.fit(X,y,epochs=20)
m.save('lstm_ch_model.h5'); print('LSTM trained')
