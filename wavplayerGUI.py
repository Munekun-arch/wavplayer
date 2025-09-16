import tkinter as tk
from tkinter import filedialog
import pyaudio
import wave
import threading
import numpy as np

def play_wav(filename):
    wf = wave.open(filename, 'rb')
    p = pyaudio.PyAudio()
    stream = p.open(format=p.get_format_from_width(wf.getsampwidth()),
                    channels=wf.getnchannels(),
                    rate=wf.getframerate(),
                    output=True)
    data = wf.readframes(1024)
    while data:
        stream.write(data)
        data = wf.readframes(1024)
    stream.close()
    p.terminate()
    
def open_file():
    file = filedialog.askopenfilename(filetypes=[("WAV files", "*.wav")])
    if file:
        threading.Thread(target=play_wav, args=(file,)).start()
        
root =tk.Tk()
root.title("WAVプレイヤー")

button = tk.Button(root, text="WAVファイルを開く", command=open_file)
button.pack(padx=20, pady=20)

root.mainloop()
