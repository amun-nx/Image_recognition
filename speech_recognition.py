import whisper

# Charger le modèle (plus le modèle est grand, plus il est précis mais lent)
model = whisper.load_model("base")  # tiny, base, small, medium, large

# Transcrire un fichier audio
result = model.transcribe("patate.mp3")

# Afficher le texte
print(result["text"])
 