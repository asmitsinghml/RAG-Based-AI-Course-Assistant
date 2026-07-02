import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
import requests


def create_embedding(text_list):
    r = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "bge-m3",
            "input": text_list
        }
    )

    embedding = r.json()["embeddings"]
    return embedding


def inference(prompt):
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    return r.json()


# Load embeddings only once
df = joblib.load("embeddings.joblib")


def ask_question(incoming_query):

    question_embedding = create_embedding([incoming_query])[0]

    similarities = cosine_similarity(
        np.vstack(df["embedding"]),
        [question_embedding]
    ).flatten()

    top_results = 15

    max_indx = similarities.argsort()[::-1][:top_results]

    new_df = df.loc[max_indx]

    prompt = f"""
I am teaching a Machine Learning course.

Here are the retrieved video transcript chunks.

{new_df[['title','number','start','end','text']].to_json(orient='records')}

--------------------------------------------------

Question:
{incoming_query}

Instructions:

1. Answer ONLY from the retrieved course videos.
2. Mention the Video Number.
3. Mention the Timestamp.
4. Explain naturally.
5. If the answer is not available in the course, say:
"I could not find this topic in the uploaded course videos."
"""

    response = inference(prompt)["response"]

    return response


if __name__ == "__main__":

    while True:

        query = input("Ask a Question : ")

        if query.lower() == "exit":
            break

        print()
        print(ask_question(query))
        print()