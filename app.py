from process_incoming import ask_question

import streamlit as st
import subprocess
import os

st.set_page_config(
    page_title="Course RAG Assistant",
    layout="wide"
)

st.title("🎓 Course RAG Assistant")

# ==========================
# VIDEO UPLOAD
# ==========================

video_files = st.file_uploader(
    "📹 Upload Videos",
    type=["mp4", "avi", "mkv"],
    accept_multiple_files=True
)

if video_files:

    os.makedirs("videos", exist_ok=True)

    for file in video_files:

        with open(
            os.path.join("videos", file.name),
            "wb"
        ) as f:

            f.write(file.getbuffer())

    st.success("Videos Uploaded Successfully")


# ==========================
# PROCESS VIDEOS
# ==========================

if st.button("🚀 Process Videos"):

    with st.spinner("Converting Videos to Audio..."):

        subprocess.run(
            ["python", "video_to_mp3.py"]
        )

    with st.spinner("Creating Video Transcripts..."):

        subprocess.run(
            ["python", "mp3_to_json.py"]
        )

    st.success(
        "Videos Processed Successfully"
    )

    st.warning(
        "Embedding creation is handled separately."
    )


# ==========================
# QUESTION ANSWERING
# ==========================

st.divider()

st.subheader("💬 Ask a Question")

question = st.text_input(
    "Enter your question"
)

if st.button("Ask"):

    if question.strip() == "":

        st.warning(
            "Please enter a question"
        )

    else:

        with st.spinner("Thinking..."):

            answer = ask_question(
                question
            )

        st.subheader("Answer")

        st.write(answer)


# ==========================
# FOOTER
# ==========================

st.divider()

st.caption(
    "Video RAG using Whisper, BGE-M3 and Llama 3.2"
)