import numpy as np
import sounddevice as sd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

duration = 60
sample_rate = 44100
chunk_size = 1024
num_bars = 50

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(range(num_bars), np.zeros(num_bars), color='cyan', alpha=0.7)
ax.set_ylim(0, 50)
ax.set_xlim(-1, num_bars)
ax.set_xticks([])
ax.set_yticks([])
ax.set_facecolor("black")
fig.patch.set_facecolor("black")

def audio_callback(indata, frames, time, status):
    global audio_data
    if status:
        print(status)
    audio_data = np.copy(indata[:, 0])

audio_data = np.zeros(chunk_size)
stream = sd.InputStream(callback=audio_callback, channels=1, samplerate=sample_rate, blocksize=chunk_size)
stream.start()

def update(frame):
    global audio_data
    fft_data = np.abs(np.fft.rfft(audio_data))[:num_bars]
    fft_data = np.log(fft_data + 1) * 5
    for bar, height in zip(bars, fft_data):
        bar.set_height(height)
        bar.set_color(plt.cm.plasma(np.random.rand()))
    return bars

ani = FuncAnimation(fig, update, interval=30, blit=False)
plt.show()

stream.stop()
