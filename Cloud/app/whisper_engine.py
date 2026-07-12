import whisper
import os
from tempfile import NamedTemporaryFile

model = whisper.load_model("small")  # 実際のモデル配置に合わせて調整

def transcribe_audio(file_storage):
    with NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        file_storage.save(tmp.name)
        result = model.transcribe(tmp.name, language="ja")
        os.remove(tmp.name)
        return result["text"]
