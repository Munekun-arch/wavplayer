import tkinter as tk
from tkinter import filedialog
import pyaudio
import wave
import threading

# 再生制御フラグ
is_playing =False

def play_wav(filename):
    global is_playing
    is_playing = True
    
    wf = wave.open(filename, 'rb')
    p = pyaudio.PyAudio()
    stream = p.open(format=p.get_format_from_width(wf.getsampwidth()),
                    channels=wf.getnchannels(),
                    rate=wf.getframerate(),
                    output=True)
                    
    data = wf.readframes(1024)
    while data and is_playing: # フラグを監視
        stream.write(data)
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
    
# GUI構築
root =tk.Tk()
root.title("WAVプレイヤー")

button = tk.Button(root, text="WAVファイルを開く", command=open_file)
button.pack(padx=20, pady=10)

button_stop = tk.Button(root, text="停止", command=stop_playback)
button_stop.pack(padx=20, pady=10)

root.mainloop()
