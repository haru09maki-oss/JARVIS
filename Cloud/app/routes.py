from flask import Blueprint, request, jsonify, render_template
from whisper_engine import transcribe_audio
from jarvis_core import generate_reply
from tts_engine import synthesize_voice
import os

routes = Blueprint('routes', __name__)

@routes.route('/')
def index():
    return render_template('index.html')

@routes.route('/upload_audio', methods=['POST'])
def upload_audio():
    audio_file = request.files.get('audio')

    if audio_file is None:
        return jsonify({'error': '音声ファイルがありません'}), 400

    user_text = transcribe_audio(audio_file)
    reply_text = generate_reply(user_text)

    return jsonify({
        'user_text': user_text,
        'reply': reply_text
    })

@routes.route('/get_voice', methods=['POST'])
def get_voice():
    reply_text = request.json.get('reply')
    audio_path = synthesize_voice(reply_text)

    return jsonify({
        'audio_url': f"/static/audio/{os.path.basename(audio_path)}"
    })
