import tkinter as tk
from tkinter import filedialog
import pyaudio
import wave
import threading
import numpy as np

# 再生制御用フラグと音量
is_playing = False
volume = 1.0 # デフォルト音量（１００％）

def play_wav(filename):
    global is_playing, volume
    is_playing = True
    
    wf = wave.open(filename, 'rb')
    p = pyaudio.PyAudio()
    stream = p.open(format=p.get_format_from_width(wf.getsampwidth()),
                    channels=wf.getnchannels(),
                    rate=wf.getframerate(),
                    output=True)
                    
    data = wf.readframes(1024)
    while data and is_playing:
        raw_value = volume_slider.get()
        volume = raw_value /100.0
        # バイト列をnumpy配列に変換して音量調節
        audio_data = np.frombuffer(data, dtype=np.int16).astype(np.float32)
        audio_data *= volume #  音量調整(0.0~1.0)
        audio_data = np.clip(audio_data, -32768, 32767).astype(np.int16)
        stream.write(audio_data.tobytes())
        
        data = wf.readframes(1024)
        
    stream.close()
    p.terminate()
    
def open_file():
    file = filedialog.askopenfilename(filetypes=[("WAV files", "*.wav")])
    if file:
        threading.Thread(target=play_wav, args=(file,)).start()
        
def stop_playback():
    global is_playing
    is_playing = False
    
def set_volume(val):
    global volume
    volume = volume_slider.get() / 100.0  # スライダーの値を０.０〜１.０に変換
    print("Slider raw:", volume_slider.get(), "Volume factor", volume)
    
# GUI構築        
root =tk.Tk()
root.title("WAVプレイヤー")

button_open = tk.Button(root, text="WAVファイルを開く", command=open_file)
button_open.pack(padx=20, pady=10)

button_stop = tk.Button(root, text="停止", command=stop_playback)
button_stop.pack(padx=20, pady=10)

#  音量スライダー
volume_slider = tk.Scale(root, from_=0, to=100, orient="horizontal",
                         label="音量", command=set_volume)
volume_slider.set(100)  #  デフォルト100％
volume_slider.pack(padx=20, pady=10)

root.mainloop()
