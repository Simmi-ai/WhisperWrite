import speech_recognition as sr

recognizer = sr.Recognizer()

audio_file = "audio.wav"   

with sr.AudioFile(audio_file) as source:
    print("Listening to audio...")
    audio_data = recognizer.record(source)

try:
    print("Converting speech to text...")
    text = recognizer.recognize_google(audio_data)
    print("Transcription:")
    print(text)

except sr.UnknownValueError:
    print("Could not understand the audio")

except sr.RequestError:
    print("Error connecting to the recognition service")