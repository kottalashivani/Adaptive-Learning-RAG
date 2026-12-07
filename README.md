# Adaptive Learning RAG – Personalized Study Assistant

## Project Overview
Adaptive Learning RAG is a personalized study assistant that helps students understand concepts based on their learning level. It uses uploaded study materials to generate explanations, quizzes, and revision recommendations.

## Features
- Upload PDF textbooks and study materials.
- Extract and split PDF content into chunks.
- Store document embeddings in an SQLite vector database.
- Ask questions and receive answers based on uploaded documents.
- Generate multiple-choice quizzes from selected topics.
- Submit quizzes and view scores with explanations.
- Track quiz history and learning performance.
- Identify weak topics based on quiz results.
- Recommend topics for revision.

## Technologies Used
- Python
- Streamlit
- LangChain
- Ollama
- SQLite
- `nomic-embed-text` for embeddings
- `qwen2.5:1.5b` for response and quiz generation

## Project Structure
```text
Adaptive_Learning_RAG/
│
├── app.py
├── ingest.py
├── document_processing/
├── rag/
├── data/
│   └── uploads/
├── requirements.txt
└── README.md
```

## Setup and Run

1. Clone or download this project.
2. Open the project folder in the terminal.
3. Create and activate a virtual environment.
4. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

5. Install Ollama and download the required models:

```bash
ollama pull nomic-embed-text
ollama pull qwen2.5:1.5b
```

6. Start the application:

```bash
python -m streamlit run app.py
```

## How to Use
1. Open the application in your browser.
2. Upload a PDF study material.
3. Process the document.
4. Ask questions about the uploaded content.
5. Generate and complete quizzes.
6. View your quiz history, performance, weak topics, and revision recommendations.

## Future Improvements
- Recommend exact textbook chapters and page numbers.
- Support additional document formats.
- Improve personalization using more student performance data.

## Project Status
Core features implemented and tested locally.