import requests
import os
import json
import pandas as pd
import joblib

def create_embedding(text_list):

    r = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "bge-m3",
            "input": text_list
        }
    )

    print(r.json())
    return r.json()["embeddings"]


all_chunks = []
chunk_id = 0


# ------------------------
# VIDEO JSONS
# ------------------------

video_jsons = os.listdir("jsons")

for json_file in video_jsons:

    with open(
        f"jsons/{json_file}",
        encoding="utf-8"
    ) as f:

        content = json.load(f)

    print(f"Video: {json_file}")

    embeddings = create_embedding(
        [c["text"] for c in content["chunks"]]
    )

    for i, chunk in enumerate(content["chunks"]):

        chunk["chunk_id"] = chunk_id
        chunk["embedding"] = embeddings[i]

        chunk_id += 1

        all_chunks.append(chunk)


# ------------------------
# PDF JSONS
# ------------------------

pdf_jsons = os.listdir("pdf_jsons")

for json_file in pdf_jsons:

    with open(
        f"pdf_jsons/{json_file}",
        encoding="utf-8"
    ) as f:

        content = json.load(f)

    print(f"PDF: {json_file}")

    embeddings = create_embedding(
        [c["text"] for c in content["chunks"]]
    )

    for i, chunk in enumerate(content["chunks"]):

        chunk["chunk_id"] = chunk_id
        chunk["embedding"] = embeddings[i]

        chunk_id += 1

        all_chunks.append(chunk)


df = pd.DataFrame.from_records(all_chunks)

print("Total Chunks =", len(df))

joblib.dump(
    df,
    "embeddings_new.joblib"
)

print("Done")