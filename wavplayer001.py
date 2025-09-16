import pyaudio
import wave

filename = "sample.wav" #再生したいファイル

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

