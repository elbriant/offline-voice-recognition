from vosk import Model, KaldiRecognizer
import pyaudio
import tkinter as tk
import threading
import queue

colita = queue.Queue()


def create_w():
    w = tk.Tk()
    w.title("Cambiar color de ventana con reconocimiento de voz")
    w.geometry("300x200")
    w.configure(bg="white")

    def change():
        try:
            datatext = colita.get_nowait().lower()
            if "rojo" in datatext:
                w.configure(bg="red")
            elif "verde" in datatext:
                w.configure(bg="green")
            elif "azul" in datatext:
                w.configure(bg="blue")
            elif "amarillo" in datatext:
                w.configure(bg="yellow")
            elif "naranja" in datatext:
                w.configure(bg="orange")
            elif "marron" in datatext:
                w.configure(bg="brown")
            elif "salir" in datatext and "no" in datatext:
                w.quit()
                return
            else:
                w.configure(bg="white")
        except queue.Empty:
            pass
        w.after(100, change)

    w.after(100, change)
    w.mainloop()


model = Model(r"./vosk-model-small-es-0.42")
recognizer = KaldiRecognizer(model, 16000)

mic = pyaudio.PyAudio()
stream = mic.open(
    format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8192
)
stream.start_stream()

hilo_ventana = threading.Thread(target=create_w)
hilo_ventana.start()

print("RECONOCIMIENTO INICIADO")
while True:
    data = stream.read(4096)
    if recognizer.AcceptWaveform(data):
        text = recognizer.Result()[14:-3]
        print(text)
        colita.put(text)
        if "salir" in text:
            break

print("RECONOCIMIENTO TERMINADO")
