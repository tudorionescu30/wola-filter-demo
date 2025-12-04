import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import butter, lfilter

input_signal = np.random.randn(1000)
len_signal = len(input_signal)

win_size = 128

fig, (ax1, ax2) = plt.subplots(2)
ax1.plot(input_signal)



for i in range(0, len_signal-win_size, win_size):

    # Cutting out frames
    end_idx = i







plt.show()