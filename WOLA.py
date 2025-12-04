import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import butter, lfilter

input_signal = np.random.randn(500)
len_signal = len(input_signal)

win_size = 256
step_size = win_size // 2

b, a = butter(1, 0.1, 'lowpass')

filtered_signal = np.zeros_like(input_signal)
print(len(filtered_signal))


fig, (ax1, ax2, ax3, ax4, ax5) = plt.subplots(5, figsize=(10,8))
ax1.plot(input_signal)
ax1.set_title('Original Signal')

for i in range(0, len_signal-step_size, step_size):

    # Cutting frames
    end_idx = i + win_size
    frame = input_signal[i:end_idx]

    if len(frame) < win_size:
        difference = win_size - len(frame)
        frame = np.pad(frame, (0, difference))

    ax2.plot(range(i, end_idx), frame)
    ax2.set_title('Frames')
    print(len(frame))


    # Windowing with von Hann
    windowed_frame = frame *np.hanning(win_size)
    ax3.plot(range(i, end_idx), windowed_frame)
    ax3.set_title('Windowed Frames')


    # Filtering withh Lowpass
    filtered_frame = lfilter(b, a, frame)
    ax4.plot(range(i, end_idx), filtered_frame)
    ax4.set_title('Filtered Windowed Frames')


    # Overlap add
    if end_idx > len(filtered_signal):
        valid_length = len(filtered_signal) - i
        filtered_signal[i:end_idx] = filtered_frame[:valid_length]
    else:
        filtered_signal[i:end_idx] += filtered_frame



ax5.plot(filtered_signal)
ax5.set_title('Filtered Signal')

plt.tight_layout()
plt.show()
