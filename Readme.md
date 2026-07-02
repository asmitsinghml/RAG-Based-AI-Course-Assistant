# 🎓 RAG Based AI Course Assistant

A local Retrieval-Augmented Generation (RAG) application that allows users to ask questions from Machine Learning course videos. The application converts videos into transcripts, creates semantic embeddings, retrieves the most relevant content, and generates answers using a local LLM.

---

# 🚀 Features

- 📹 Upload Machine Learning course videos
- 🎤 Automatic speech-to-text using Whisper
- ✂️ Transcript chunking
- 🧠 Semantic embeddings using BGE-M3 (Ollama)
- 🔍 Semantic retrieval using Cosine Similarity
- 🤖 Answer generation using Llama 3.2
- 💻 Interactive Streamlit interface
- 🔒 Completely Local (No OpenAI API required)

---

# 🏗️ Project Architecture

```
User
   │
   ▼
Streamlit UI
   │
   ▼
Upload Video
   │
   ▼
FFmpeg
(Video → Audio)
   │
   ▼
Whisper
(Audio → Transcript)
   │
   ▼
Chunking
   │
   ▼
BGE-M3 Embeddings
   │
   ▼
embeddings.joblib
   │
   ▼
Question Embedding
   │
   ▼
Cosine Similarity
   │
   ▼
Top Relevant Chunks
   │
   ▼
Llama 3.2
   │
   ▼
Final Answer
```

---

# 📂 Project Structure

```
RAG_Based_AI/

│── app.py
│── process_incoming.py
│── preprocess_json.py
│── video_to_mp3.py
│── mp3_to_json.py
│── format_json.py
│── embeddings.joblib

│── videos/
│── audios/
│── jsons/

│── README.md
```

---

# ⚙️ Tech Stack

- Python
- Streamlit
- Whisper
- FFmpeg
- Ollama
- BGE-M3
- Llama 3.2
- Pandas
- NumPy
- Joblib
- Scikit-learn

---

# 🔄 Workflow

### Step 1

Upload videos through the Streamlit interface.

---

### Step 2

Convert uploaded videos into MP3 audio using FFmpeg.

---

### Step 3

Generate timestamped transcripts using Whisper.

---

### Step 4

Split transcripts into smaller chunks.

---

### Step 5

Generate vector embeddings using BGE-M3.

---

### Step 6

Store all embeddings inside `embeddings.joblib`.

---

### Step 7

Convert the user query into an embedding.

---

### Step 8

Retrieve the Top-K most relevant chunks using Cosine Similarity.

---

### Step 9

Send retrieved chunks along with the question to Llama 3.2.

---

### Step 10

Display the generated answer along with the relevant video number and timestamps.

---

# ▶️ How to Run

## Clone Repository

```bash
git clone <repository-url>
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Start Ollama

```bash
ollama serve
```

## Run Application

```bash
streamlit run app.py
```

---

# 📸 Demo

(Add screenshots here)

---

# 🔮 Future Improvements

- PDF Support
- Automatic Embedding Generation
- Hybrid Search
- FAISS Integration
- Multi-document RAG
- Better Prompt Engineering

---

# 👨‍💻 Author

**Asmit Singh**

B.Tech (Computer Science Engineering)

Machine Learning | Generative AI | Data Science