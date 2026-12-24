# 🎓 AI Teaching Assistant

An AI-powered teaching assistant that helps students understand lecture videos by retrieving the most relevant lecture segments for a given question and generating an answer along with the corresponding **video title and timestamp**.

The system combines **Whisper speech-to-text, BGE-M3 embeddings, semantic similarity search, and a locally hosted LLM using Ollama**.

---

## 🚀 Project Overview

Instead of manually searching through long lecture videos, the user can simply ask a question.

The system:

1. Extracts audio from lecture videos.
2. Converts speech into text using Whisper.
3. Splits the transcript into timestamped chunks.
4. Generates semantic embeddings using BGE-M3.
5. Converts the user's question into an embedding.
6. Finds the most relevant lecture chunks using cosine similarity.
7. Sends the retrieved context to a local LLM.
8. Returns the most relevant lecture section, timestamp, and answer.

### Example

**User Question**

> What does "lifer" mean?

**AI Teaching Assistant**

> A lifer is someone who stays at the same job for their whole life, particularly in a dead-end job.
>
> **Recommended Lecture:** Lecture 2
> **Timestamp:** 00:26 – 00:51

---

## 🧠 System Architecture

```text
                    Lecture Videos
                          │
                          ▼
                    ┌──────────┐
                    │  FFmpeg  │
                    └────┬─────┘
                         │
                         ▼
                    Audio Files
                         │
                         ▼
                ┌─────────────────┐
                │ Whisper Large-v2│
                │ Speech → Text   │
                └────────┬────────┘
                         │
                         ▼
              Timestamped Transcript
                         │
                         ▼
                 Chunk Generation
                         │
                         ▼
                ┌─────────────────┐
                │     BGE-M3      │
                │   Embeddings    │
                └────────┬────────┘
                         │
                         ▼
                  Lecture Database
                         │
                         │
            ┌────────────┘
            │
            ▼
       User Question
            │
            ▼
       BGE-M3 Embedding
            │
            ▼
    Cosine Similarity Search
            │
            ▼
     Top Relevant Chunks
            │
            ▼
   ┌─────────────────────┐
   │  Local LLM via      │
   │      Ollama         │
   └──────────┬──────────┘
              │
              ▼
       Answer + Timestamp
```

---

## 🔑 Key Features

* 🎥 **Lecture Video Processing**
* 🎙️ **Automatic Speech Recognition using Whisper**
* ⏱️ **Timestamp-based transcript chunks**
* 🧠 **Semantic embeddings using BGE-M3**
* 🔎 **Semantic search using cosine similarity**
* 🤖 **Local LLM inference using Ollama**
* 📚 **Lecture-specific question answering**
* 📍 **Relevant lecture timestamp retrieval**
* 🔒 **Local inference without sending lecture content to an external LLM API**

---

## 🛠️ Tech Stack

| Technology         | Purpose                           |
| ------------------ | --------------------------------- |
| Python             | Core development                  |
| FFmpeg             | Extract audio from videos         |
| OpenAI Whisper     | Speech-to-text transcription      |
| BGE-M3             | Text embeddings                   |
| NumPy              | Numerical operations              |
| Pandas             | Data processing                   |
| Scikit-learn       | Cosine similarity                 |
| Joblib             | Saving/loading processed data     |
| Requests           | Communication with Ollama         |
| Ollama             | Local LLM and embedding inference |
| Dolphin Llama 3 8B | Answer generation                 |

---

## 🔄 Project Pipeline

### 1. Video → Audio

FFmpeg is used to extract the audio track from lecture videos.

```text
MP4 Video
   ↓
FFmpeg
   ↓
MP3 Audio
```

---

### 2. Audio → Transcript

Whisper is used to transcribe the lecture audio.

Each transcript segment contains:

* Lecture number
* Lecture title
* Start time
* End time
* Transcript text

Example:

```json
{
    "number": "2",
    "title": "Lecture 2",
    "start": 26.36,
    "end": 29.80,
    "text": "A lifer is somebody who stays at the same job"
}
```

---

### 3. Transcript Chunking

Individual transcript segments are combined into larger chunks.

This creates meaningful sections of the lecture while preserving their timestamps.

```text
Transcript
     ↓
Small Segments
     ↓
Chunking
     ↓
Larger Semantic Chunks
```

---

### 4. Generate Embeddings

Each lecture chunk is converted into a numerical vector using **BGE-M3**.

```text
Lecture Chunk
      ↓
   BGE-M3
      ↓
Embedding Vector
```

These embeddings allow the system to compare the semantic meaning of different pieces of text.

---

### 5. Question Retrieval

When the user asks a question, the question is also converted into an embedding.

The system calculates cosine similarity between:

```text
Question Embedding
        │
        ▼
 ┌────────────────────┐
 │ Cosine Similarity  │
 └─────────┬──────────┘
           │
           ▼
Lecture Chunk Embeddings
```

The top **5 most similar chunks** are retrieved.

---

### 6. LLM Response Generation

The retrieved chunks are passed to the local LLM along with the user's question.

The LLM uses the retrieved lecture context to generate the final response.

```text
User Question
      +
Retrieved Chunks
      ↓
 Local LLM
      ↓
Final Answer
      +
Relevant Lecture Timestamp
```

---

# 📁 Project Structure

```text
AI-Teaching-Assistant/
│
├── src/
│   ├── mp4_to_mp3.py
│   ├── chunking.py
│   ├── merge_chunks.py
│   ├── process_on_df.py
│   └── read_chunks.py
│
├── data/
│   └── sample.json
│
├── examples/
│   └── example.txt
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/Barindersingh-iit/PROJECTS.git
cd PROJECTS/AI-Teaching-Assistant
```

---

## 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Install FFmpeg

FFmpeg is required for extracting audio from lecture videos.

### macOS

```bash
brew install ffmpeg
```

Verify:

```bash
ffmpeg -version
```

---

# 🤖 Ollama Setup

This project uses Ollama for local model inference.

Install Ollama and download the required models.

### Embedding Model

```bash
ollama pull bge-m3
```

### Language Model

```bash
ollama pull dolphin-llama3:8b
```

Check installed models:

```bash
ollama list
```

Make sure the Ollama service is running before executing the Python scripts.

---

# ▶️ Usage

Run all commands from the project root folder, in this order. The scripts create their own output folders.

## Step 1 — Extract Audio

Create a folder named `vidos/`, put the lecture videos in it and run:

```bash
python src/mp4_to_mp3.py
```

Video filenames must contain `Lec ` followed by the lecture number just before `.mp4`, for example:

```text
My Course Title 360P Lec 2.mp4
```

The text before ` 360P` becomes the lecture title. The audio is saved as `audioss/2_My Course Title.mp3`.

---

## Step 2 — Transcribe Audio

```bash
python src/chunking.py
```

Whisper (`large-v2`) translates the Hindi speech into English and saves timestamped segments in `jsons/`. To use lectures in another language, change `language="hi"` in `src/chunking.py`.

---

## Step 3 — Merge Transcript Chunks

```bash
python src/merge_chunks.py
```

This combines every 3 segments into one larger chunk, saved in `new_jsons/`. See `data/sample.json` for the format.

---

## Step 4 — Generate Embeddings

```bash
python src/read_chunks.py
```

This generates BGE-M3 embeddings for the merged chunks and stores them in `data_fram.joblib`.

---

## Step 5 — Ask Questions

```bash
python src/process_on_df.py
```

The program will ask:

```text
Ask a Question:
```

Enter a question related to the lecture series. The answer is printed and also saved to `response.txt`.

---

# 💡 Example

### Input

```text
Ask a Question:
What is a lifer?
```

### Retrieval

The system searches through the lecture embeddings and identifies the most semantically relevant chunks.

### Output

```text
Relevant Lecture:
Lecture 2

Timestamp:
00:26 - 00:51

Answer:
A lifer is someone who stays at the same job for their whole life,
particularly in a dead-end job.
```

---

# 🧩 Core Components

## Speech Recognition

Whisper converts lecture audio into text while preserving the start and end timestamps of individual speech segments.

## Semantic Retrieval

BGE-M3 converts both lecture chunks and user questions into embeddings.

Cosine similarity is then used to identify the chunks that are most semantically related to the question.

## Local LLM

The retrieved context is passed to a locally running LLM through Ollama to generate the final response.

This creates a simple **Retrieval-Augmented Generation (RAG)** style pipeline.

---

# 📊 Why Semantic Search?

Traditional keyword search may fail when the user asks a question using words that are different from the words used in the lecture.

For example:

```text
Lecture:
"A lifer is someone who stays at the same job for their whole life."

User:
"What do you call a person who remains in one job forever?"
```

Although the wording is different, the semantic meaning is similar.

Embedding-based retrieval can identify this relationship.

---

# 🔐 Local AI

The project is designed around local inference.

The lecture data is processed locally, embeddings are generated locally using Ollama, and the response is generated using a locally hosted LLM.

This can be useful when working with private or restricted lecture material.

---

# 📈 Future Improvements

Planned improvements include:

* [ ] Streamlit-based web interface
* [ ] Clickable lecture timestamps
* [ ] Direct video playback from the retrieved timestamp
* [ ] Chat history
* [ ] Improved RAG prompting
* [ ] Better chunking strategy
* [ ] Similarity score display
* [ ] Support for multiple courses
* [ ] Course/lecture filtering
* [ ] Vector database integration
* [ ] Evaluation of retrieval accuracy
* [ ] Deployment of the teaching assistant

---

# 🎯 Learning Outcomes

Through this project, the following concepts were explored:

* Speech-to-text processing
* Natural Language Processing
* Text embeddings
* Semantic similarity
* Information retrieval
* Retrieval-Augmented Generation
* Local LLM inference
* Vector-based search
* Data preprocessing
* AI pipeline development

---

# 👨‍💻 Author

**Barinder Singh**

**Suyog Bewle**

Mechanical Engineering
IIT Ropar

---

## ⭐ Project Summary

> **AI Teaching Assistant** is a local RAG-based system that transforms lecture videos into searchable knowledge. It uses Whisper for transcription, BGE-M3 for semantic embeddings, cosine similarity for retrieval, and a local LLM through Ollama to answer student questions and identify the most relevant lecture timestamps.
