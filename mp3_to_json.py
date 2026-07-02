#in this code i am converting mp3 to chunks using large-v2 model of whisper and then i am storing those chunks in json files.

import whisper
import json
import os

model = whisper.load_model("large-v2")

audios = os.listdir("audios")

for audio in audios:

    if ".mp3" in audio:

        number = audio.replace(".mp3", "")
        title = "mp3"

        print(number, title)

        result = model.transcribe(
            audio=f"audios/{audio}",
            language="hi",
            task="translate",
            word_timestamps=False
        )

        chunks = []

        for segment in result["segments"]:
            chunks.append({
                "number": number,
                "title": title,
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"]
            })

        chunks_with_metadata = {
            "chunks": chunks,
            "text": result["text"]
        }

        with open(f"jsons/{audio}.json", "w") as f:
            json.dump(chunks_with_metadata, f)