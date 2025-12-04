import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import butter, lfilter

input_signal = np.random.randn(1000)
win_size = 256
step_size = win_size // 2

b, a = butter(4, 0.1, 'lowpass')

filtered_signal = np.zeros_like(input_signal)

fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, figsize=(10, 8))
ax1.plot(input_signal)
ax1.set_xlim([0, 1000])
ax1.set_title('Original Signal')

# Process and filter each frame
for i in range(0, len(input_signal) - step_size, step_size):
    frame = input_signal[i:i+win_size]
    if len(frame) < win_size:
        pad_len = win_size - len(frame)
        frame = np.pad(frame, (0, pad_len))

    ax2.plot(range(i, i+win_size), frame)
    ax2.set_xlim([0, 1000])
    ax2.set_title('Frames')

    windowed_frame = frame * np.hanning(win_size)
    ax3.plot(range(i, i+win_size), windowed_frame)
    ax3.set_xlim([0, 1000])
    ax3.set_title('Windowed Frames')

    filtered_frame = lfilter(b, a, windowed_frame)
    ax4.plot(range(i, i+win_size), filtered_frame)
    ax4.set_xlim([0, 1000])
    ax4.set_title('Filtered Windowed Frames')

    # Overlap-Add
    end_idx = i + win_size
    if end_idx > len(filtered_signal):
        valid_length = len(filtered_signal) - i
        filtered_signal[i:end_idx] = filtered_frame[:valid_length]
    else:
        filtered_signal[i:end_idx] += filtered_frame

plt.tight_layout()
plt.show()
