# NaiveRag - Local Document Q&A System

A simple, privacy-focused document question-answering system that runs entirely on your local machine. Index your documents and ask questions about them using Ollama's local AI models.

## Features

- **100% Local**: All processing happens on your machine - no data leaves your computer
- **Multiple Format Support**: PDF, TXT, and other document formats (via PyMUPdF or Docling)
- **Vector Search**: Uses ChromaDB for efficient document retrieval
- **Ollama Integration**: Leverages local Ollama models for embeddings and chat
- **Simple Interface**: Easy-to-use command-line interface

## Prerequisites

Before installing, make sure you have:

1. **Python 3.8+** installed
2. **Ollama** installed and running ([Download here](https://ollama.ai))
3. Required Ollama models:
   ```bash
   ollama pull granite-embedding:30m
   ollama pull gemma3:4b
   ```

## Installation

1. Clone or download this repository

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:

   **On macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

   **On Windows:**
   ```bash
   venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Quick Start

Run the main program:

```bash
python main.py
```

You'll see a menu with three options:

1. Index a document
2. Chat with your documents
3. Exit

### Indexing Documents

1. Select option `[1]` from the main menu
2. Enter the full path to your document (e.g., `/path/to/document.pdf`)
3. Wait for the indexing process to complete

The system will:

- Extract text from your document
- Split it into chunks
- Generate embeddings using Ollama
- Store everything in ChromaDB

### Asking Questions

1. Select option `[2]` from the main menu
2. Type your question about the indexed documents
3. The system will:
   - Search for relevant document chunks
   - Generate an answer using the local AI model
4. Type `exit`, `quit`, or `back` to return to the main menu

### Standalone Scripts

You can also use the scripts directly:

**Index a document:**

```bash
python index.py /path/to/document.pdf
```

**Ask a question:**

```bash
python query.py "What is the main topic of the document?"
```

## Configuration

You can modify these settings in `index.py` and `query.py`:

- `OLLAMA_API_BASE`: Ollama API endpoint (default: `http://localhost:11434`)
- `EMBEDDING_MODEL`: Model for embeddings (default: `granite-embedding:30m`)
- `GENERATION_MODEL`: Model for chat/generation (default: `gemma3:4b`)
- `CHROMA_DB_PATH`: Database storage location (default: `./chromadb_storage`)

## How It Works

This is a Retrieval-Augmented Generation (RAG) system:

1. **Indexing Pipeline**:

   - Document → Text Extraction (PyMuPDF/Docling) → Text Chunking → Embeddings (Ollama) → ChromaDB Storage

2. **Query Pipeline**:
   - Question → Embedding (Ollama) → Vector Search (ChromaDB) → Context Retrieval → Answer Generation (Ollama)

## Project Structure

```
NaiveRag/
├── main.py           # Main interactive interface
├── index.py          # Document indexing pipeline
├── query.py          # Question-answering pipeline
├── my_agent/         # Google ADK agent (optional)
│   ├── __init__.py
│   └── agent.py
├── requirements.txt  # Python dependencies
└── chromadb_storage/ # Vector database (created automatically)
```

## Troubleshooting

**"Model not found" error:**

- Make sure Ollama is running: `ollama serve`
- Pull the required models (see Prerequisites)

**"No relevant information found":**

- Index some documents first using option [1]
- Try rephrasing your question

**Import errors:**

- Make sure your virtual environment is activated (see Installation step 3)
- Install dependencies: `pip install -r requirements.txt`

**"Command not found" or module errors:**

- Activate the virtual environment before running any scripts

## Privacy & Security

- All data processing happens locally on your machine
- Documents are stored in the local ChromaDB database
- No internet connection required (except for initial model downloads)
- No data is sent to external services

## License

This project is provided as-is for educational and personal use.
