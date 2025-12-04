# WOLA Filter Demo - Weighted Overlap-Add Filtering 🔊

Demonstration of Weighted Overlap-Add (WOLA) technique for efficient real-time filtering.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![NumPy](https://img.shields.io/badge/NumPy-scientific-blue.svg)](https://numpy.org)
[![SciPy](https://img.shields.io/badge/SciPy-signal-orange.svg)](https://scipy.org)

## About

This project demonstrates the Weighted Overlap-Add (WOLA) technique, a fundamental method in digital signal processing for efficiently applying filters to continuous audio streams. It's the basis for many real-time audio processing applications like equalizers, vocoders, and hearing aids.

## How WOLA Works

```
Input Signal
    │
    ▼
┌───────────────────────────────────────────────────┐
│  Frame 1    Frame 2    Frame 3    Frame 4  ...    │  ← Overlapping frames
│  [----]     [----]     [----]     [----]          │
│       [----]     [----]     [----]                │
└───────────────────────────────────────────────────┘
    │           │           │           │
    ▼           ▼           ▼           ▼
┌───────┐   ┌───────┐   ┌───────┐   ┌───────┐
│Window │   │Window │   │Window │   │Window │       ← Apply window (Hann)
└───────┘   └───────┘   └───────┘   └───────┘
    │           │           │           │
    ▼           ▼           ▼           ▼
┌───────┐   ┌───────┐   ┌───────┐   ┌───────┐
│Filter │   │Filter │   │Filter │   │Filter │       ← Apply filter
└───────┘   └───────┘   └───────┘   └───────┘
    │           │           │           │
    └───────────┴───────────┴───────────┘
                    │
                    ▼
            ┌─────────────┐
            │ Overlap-Add │                         ← Sum overlapping frames
            └─────────────┘
                    │
                    ▼
            Output Signal
```

## Files

| File | Description |
|------|-------------|
| `WOLA.py` | Main WOLA implementation with visualization |
| `Overlap_save.py` | Alternative overlap-save method |
| `wola_plot.py` | Plotting utilities |

## Installation

```bash
pip install numpy scipy matplotlib
```

## Usage

```python
python WOLA.py
```

This will display a 5-panel visualization showing:
1. Original signal
2. Extracted frames
3. Windowed frames
4. Filtered frames
5. Reconstructed (filtered) signal

## Implementation Details

### Parameters
```python
win_size = 256      # Window size in samples
step_size = 128     # Hop size (50% overlap)
```

### Window Function
Using the Hann (von Hann) window for smooth transitions:
```python
windowed_frame = frame * np.hanning(win_size)
```

### Filter
Example uses a simple lowpass Butterworth filter:
```python
b, a = butter(1, 0.1, 'lowpass')
filtered_frame = lfilter(b, a, frame)
```

## Key Concepts

### Why Overlap-Add?
- **Continuous Processing**: Process infinite streams with finite memory
- **No Edge Effects**: Windowing eliminates discontinuities
- **Efficient**: Can use FFT for fast convolution

### Perfect Reconstruction
With 50% overlap and Hann window, the overlapped windows sum to unity:
```
w[n] + w[n + N/2] = 1  (for all n)
```

## Applications

- 🎧 Real-time audio effects
- 🔊 Hearing aids
- 📡 Software-defined radio
- 🎤 Voice processing
- 🎵 Music production (EQ, compressors)

## Related Topics

- Overlap-Save method
- Short-Time Fourier Transform (STFT)
- Filter banks
- Frequency-domain processing

## License

MIT License

## Author

**Tudor Ionescu**  
Jade University of Applied Sciences  
Audiotechnik / Signal Processing
