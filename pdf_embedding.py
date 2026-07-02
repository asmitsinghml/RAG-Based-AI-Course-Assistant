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

    return r.json()["embeddings"]


# Load existing video embeddings
old_df = joblib.load("embeddings.joblib")

print(f"Old embeddings count = {len(old_df)}")

pdf_jsons = os.listdir("pdf_jsons")

new_chunks = []

chunk_id = old_df["chunk_id"].max() + 1

for json_file in pdf_jsons:

    with open(f"pdf_jsons/{json_file}", encoding="utf-8") as f:

        content = json.load(f)

    print(f"Embedding PDF: {json_file}")

    embeddings = create_embedding(
        [c["text"] for c in content["chunks"]]
    )

    for i, chunk in enumerate(content["chunks"]):

        chunk["chunk_id"] = int(chunk_id)

        chunk["embedding"] = embeddings[i]

        chunk_id += 1

        new_chunks.append(chunk)


pdf_df = pd.DataFrame.from_records(new_chunks)

combined_df = pd.concat(
    [old_df, pdf_df],
    ignore_index=True
)

print(
    f"New Total Chunks = {len(combined_df)}"
)

joblib.dump(
    combined_df,
    "embeddings.joblib"
)

print("PDF Embeddings Added Successfully")