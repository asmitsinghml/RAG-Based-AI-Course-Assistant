import os
import json
import joblib
import requests
import pandas as pd

OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL = "bge-m3"


def create_embedding(text_list):

    r = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "input": text_list
        },
        timeout=1800
    )

    print("Status Code :", r.status_code)

    if r.status_code != 200:
        print(r.text)
        raise Exception("Embedding API Failed")

    data = r.json()

    if "embeddings" not in data:
        print(data)
        raise Exception("Embeddings key not found")

    return data["embeddings"]


json_files = sorted(os.listdir("jsons"))

all_chunks = []
chunk_id = 0

BATCH_SIZE = 20

for json_file in json_files:

    if not json_file.endswith(".json"):
        continue

    print(f"\nProcessing : {json_file}")

    with open(
        os.path.join("jsons", json_file),
        "r",
        encoding="utf-8"
    ) as f:

        content = json.load(f)

    texts = [c["text"] for c in content["chunks"]]

    embeddings = []

    for i in range(0, len(texts), BATCH_SIZE):

        batch = texts[i:i+BATCH_SIZE]

        print(
            f"Embedding {i+1} to {min(i+BATCH_SIZE, len(texts))}"
        )

        batch_embeddings = create_embedding(batch)

        embeddings.extend(batch_embeddings)

    for i, chunk in enumerate(content["chunks"]):

        chunk["chunk_id"] = chunk_id
        chunk["embedding"] = embeddings[i]

        chunk_id += 1

        all_chunks.append(chunk)


df = pd.DataFrame(all_chunks)

print("\n====================================")
print("Total Chunks :", len(df))
print("====================================")

joblib.dump(
    df,
    "embeddings.joblib"
)

print("\nEmbeddings Saved Successfully")