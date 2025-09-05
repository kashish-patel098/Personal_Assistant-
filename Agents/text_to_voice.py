import pyttsx3

class TTVoice:
    def __init__(self):
        self.engine = pyttsx3.init()

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def speak_to_file(self, text, filename):
        self.engine.save_to_file(text, filename)
        self.engine.runAndWait()