import random
from binance import Client
import pandas as pd
import numpy as np
import math
import talib
"""
RSI_BTC = 0.0
RSI_USDT = 1000.0

MA_BTC = 0.0
MA_USDT = 1000.0

MA_PERIOD = 3
EMA_PERIOD = 4
RSI_PERIOD = 16
OVERBOUGHT = 26
OVERSOLD = 68

"""
client = Client('client_id', 'client_secret')
PLAY_TIME = 7*24*60


frame = pd.DataFrame(client.get_historical_klines("BTCUSDT",'1m', ' 8 days ago UTC'))
frame = frame.iloc[:,1:5]
frame = pd.DataFrame(frame)
frame.columns = ['O', 'H','L','C']
frame = frame.astype(float)


frame1 = []
row = []
for i in range(PLAY_TIME):
    frame1.append(float(frame['C'][i]))
np.save("frame", frame1)


frame = np.load("frame.npy")
MAX_MA = 0
MAX_EMA_PERIOD = 0
MAX_MA_PERIOD = 0

EMA_PERIOD = 0
MA_PERIOD = 0
MAX_RSI_PERIOD = 0
MAX_RSI = 0.0
"""
#RSI
print("start rsi")
for n in range(25):
    print(n)
    for m in range(25):
        for k in range(25):
            RSI_BTC = 0.0
            RSI_USDT = 1000.0
            RSI_PERIOD = 5+k

            closes = []

            for i in range(max(RSI_PERIOD, EMA_PERIOD, MA_PERIOD) + 1):
                closes.append(frame[i])

            for i in range(max(RSI_PERIOD, EMA_PERIOD, MA_PERIOD) + 1, len(frame)):
                np_closes = np.array(closes)
                rsi = talib.RSI(np_closes, RSI_PERIOD)
                last_rsi = rsi[-1]
                if last_rsi > 50+m:
                        #selling rsi
                    RSI_USDT += RSI_BTC*closes[-1]
                    RSI_BTC = 0.0
                if last_rsi < 50-n:
                        #buying rsi
                    RSI_BTC += RSI_USDT/closes[-1]
                    RSI_USDT = 0.0


                del closes[0]
                closes.append(frame[i])

            if RSI_BTC > 0:
                RSI_USDT = RSI_BTC*frame[-1]
                    
            if MAX_RSI < (RSI_USDT/1000.0):
                MAX_RSI = RSI_USDT/1000.0
                MAX_RSI_PERIOD = 5+k
                n_m = m
                n_n = n


print(MAX_RSI, MAX_RSI_PERIOD, n_m, n_n)
"""

for m in range(5):
    print(m)
    EMA_PERIOD = m+3
    for k in range(5):
        MA_BTC = 0.0
        MA_USDT = 1000.0
        MA_PERIOD = k+3

        closes = []

        for i in range(max(EMA_PERIOD, MA_PERIOD) + 1):
            closes.append(frame[i])

        for i in range(max(EMA_PERIOD, MA_PERIOD) + 1, len(frame)):
            np_closes = np.array(closes)
            ma = talib.MA(np_closes, MA_PERIOD)
            ema = talib.EMA(np_closes, EMA_PERIOD)
            last_ma = ma[-1]
            last_ema = ema[-1]
            if last_ma > last_ema:
                #selling rsi
                MA_USDT += MA_BTC*closes[-1]
                MA_BTC = 0.0
            if last_ma < last_ema:
                #buying rsi
                MA_BTC += MA_USDT/closes[-1]
                MA_USDT = 0.0


            del closes[0]
            closes.append(frame[i])

        if MA_BTC > 0:
            MA_USDT = MA_BTC*frame[-1]

        if MAX_MA < (MA_USDT/1000.0):
            MAX_MA = MA_USDT/1000.0
            MAX_MA_PERIOD = MA_PERIOD
            MAX_EMA_PERIOD = EMA_PERIOD


print(MAX_MA, MAX_EMA_PERIOD, MAX_EMA_PERIOD)
