from flask import Flask, render_template, request, jsonify
from gtts import gTTS
import os
import uuid

app = Flask(__name__)

AUDIO_FOLDER = "static/audio"

if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    data = request.get_json()
    text = data.get("text")

    if not text or text.strip() == "":
        return jsonify({"error": "Text cannot be empty"}), 400

    filename = f"{uuid.uuid4()}.mp3"
    file_path = os.path.join(AUDIO_FOLDER, filename)

    tts = gTTS(text=text, lang='en')
    tts.save(file_path)

    return jsonify({"audio_url": f"/static/audio/{filename}"})

if __name__ == "__main__":
    app.run()
