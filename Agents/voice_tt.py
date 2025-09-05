import vosk
import wave
import json
import sys

class VTT:
    def __init__(self):
        
        # Define the path to your downloaded Vosk model
        # Replace 'path/to/vosk-model-en-us-small-0.22' with the actual path
        self.model_path = "Agents/vosk-model-small-en-us-0.15/" 


    def convert(self, audio_path):
        try:
            # Load the Vosk model
            model = vosk.Model(self.model_path)

            # Open the audio file
            wf = wave.open(audio_path, "rb")
            
            
            if wf.getnchannels() != 1 or wf.getsampwidth() != 2 or wf.getcomptype() != "NONE":
                print("Audio file must be WAV format, mono, 16-bit PCM.")
                exit(1)

            # Initialize the KaldiRecognizer with the model and audio sample rate
            recognizer = vosk.KaldiRecognizer(model, wf.getframerate())

            # Read and process audio in chunks
            while True:
                data = wf.readframes(4000) # Read 4000 frames at a time
                if len(data) == 0:
                    break
                if recognizer.AcceptWaveform(data):
                    # Process final result for a recognized segment
                    result = json.loads(recognizer.Result())
                    # print("Recognized (segment):", result.get("text", ""))
                else:
                    partial_result = json.loads(recognizer.PartialResult())
                

            final_result = json.loads(recognizer.FinalResult())
            print("\n\nRecognized (final):", final_result.get("text", ""),"\n\n")

            wf.close()

            return final_result.get("text", "")

        except Exception as e:
            print(f"An error occurred: {e}")

# cl = VTT()
# aa = cl.convert("Data/Audio-9_5_2025.wav")
