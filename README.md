
# 🤖 Advanced AI Assistant – Version 8

An intelligent, multi-functional AI assistant built using Python, Streamlit, and Ollama. This project integrates local Large Language Models (LLMs), Natural Language Processing (NLP), Retrieval-Augmented Generation (RAG), voice recognition, persistent memory, and web search into a single application.

The assistant runs its language model locally using Ollama, eliminating the need for paid OpenAI API credits or external LLM API keys.

---

## 🚀 Features

### 1. Generative AI Chat
- Conversational AI powered by Ollama.
- Natural language question answering.
- Context-aware conversations.
- Python code generation and explanation.
- Technical concept explanations.

### 2. PDF Question Answering (RAG)
- Upload PDF documents.
- Extract text from PDF files.
- Split documents into smaller chunks.
- Generate semantic embeddings.
- Retrieve relevant document content.
- Ask questions about uploaded documents.

### 3. Voice Assistant
- Record voice through the microphone.
- Convert speech into text using Faster-Whisper.
- Generate spoken responses using pyttsx3.
- Local speech processing.

### 4. Persistent Memory
- Save important personal facts.
- Store memories using SQLite.
- Retrieve saved information in future conversations.
- View and delete saved memories.

### 5. Web Search
- Search the internet using DuckDuckGo.
- Retrieve relevant search results.
- Summarize information using the local LLM.
- Include source URLs in responses.

### 6. AI Calculator
- Perform mathematical calculations.
- Supports addition, subtraction, multiplication, division, powers and modulo.
- Uses safe expression evaluation.

### 7. Conversation Management
- Save conversation history.
- Retrieve previous conversations.
- Start new conversations.
- Delete saved conversations.
- Download conversations as text files.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Ollama | Local LLM runtime |
| Qwen 2.5 3B | Generative AI model |
| Nomic Embed Text | Text embedding model |
| SQLite | Persistent database |
| PyMuPDF | PDF text extraction |
| NumPy | Vector similarity calculations |
| Faster-Whisper | Speech recognition |
| pyttsx3 | Text-to-speech |
| DuckDuckGo Search | Web search |
| Requests | Ollama API communication |

---

## 🧠 AI Models

This project uses two local models through Ollama.

| Model | Purpose |
|---|---|
| qwen2.5:3b | AI text generation |
| nomic-embed-text | Semantic embeddings for RAG |

Download the models:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

---

## 📁 Project Structure

```text
Advanced_AI_Assistant/
│
├── app.py
├── assistant_core.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── assistant.db
│
└── documents/
    └── uploaded PDFs
```

### File Description

| File | Description |
|---|---|
| app.py | Main Streamlit application |
| assistant_core.py | Backend AI functionality |
| requirements.txt | Python dependencies |
| README.md | Project documentation |
| .gitignore | Files excluded from Git |
| data/ | SQLite database storage |
| documents/ | Uploaded PDF storage |

The database is created automatically when the application starts.

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Ollama installed on your computer.
- Internet connection for initial installation, model downloads and web search.
- Recommended: 16 GB RAM for the selected local model configuration.

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate into the project directory:

```bash
cd Advanced_AI_Assistant
```

### Step 2: Install Ollama

Download Ollama:

https://ollama.com/download

Install Ollama for Windows.

### Step 3: Download AI Models

Open PowerShell or Command Prompt:

```bash
ollama pull qwen2.5:3b
```

Download the embedding model:

```bash
ollama pull nomic-embed-text
```

Verify the installed models:

```bash
ollama list
```

### Step 4: Create a Python Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
python -m pip install --upgrade pip
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### Step 6: Start Ollama

If Ollama is not already running:

```bash
ollama serve
```

### Step 7: Run the Application

Open another terminal, activate the virtual environment and execute:

```bash
streamlit run app.py
```

The application will open in your browser:

http://localhost:8501

---

## 💻 How to Use

### AI Chat
1. Open the AI Chat section.
2. Enter a question.
3. Receive a response from the local LLM.

### PDF Assistant
1. Navigate to PDF Assistant.
2. Upload a PDF document.
3. Wait for document indexing.
4. Enter a question about the document.
5. Receive an answer based on retrieved content.

### Voice Assistant
1. Navigate to Voice Assistant.
2. Record a message using your microphone.
3. Select Convert Speech to Text.
4. The assistant processes the recognized text.
5. Receive an AI response.

### Persistent Memory
1. Open the Memory section.
2. Enter an important fact.
3. Select Save Memory.
4. The assistant can use the saved fact in future conversations.

### Web Search
1. Open Web Search.
2. Enter a search query.
3. Select Search Internet.
4. View the AI-generated summary and source URLs.

### Calculator
1. Open Calculator.
2. Enter a mathematical expression.
3. Select Calculate.
4. View the result.

### Chat History
1. Navigate to Chat History.
2. Select a saved conversation.
3. Review previous messages.
4. Download or delete the conversation.

---

## 🔧 Troubleshooting

### 1. Ollama Connection Error

Error:

```text
Ollama is not running.
```

Solution:

```bash
ollama serve
```

Ensure Ollama is accessible at:

```text
http://localhost:11434
```

### 2. Model Not Found

Check installed models:

```bash
ollama list
```

Download missing models:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

### 3. Module Not Found

Install project dependencies:

```bash
pip install -r requirements.txt
```

### 4. PDF Extraction Error

Ensure:
- The uploaded file is a valid PDF.
- The PDF contains selectable text.
- The PDF is not corrupted.

Scanned PDFs require OCR before text extraction.

### 5. Microphone Not Working

- Allow microphone access in your browser.
- Check your system microphone settings.
- Try recording again.
- Ensure the required audio dependencies are installed.

### 6. Slow AI Responses

- Use a smaller Ollama model if necessary.
- Close unnecessary applications.
- Reduce the amount of conversation history.
- Check available RAM and GPU resources.

---

## 🔐 Privacy and Security

- The language model runs locally through Ollama.
- Conversation history and memories are stored in a local SQLite database.
- Uploaded PDFs are processed locally.
- Web search requires an internet connection and sends search queries to an external search provider.
- The project does not require an OpenAI API key.

Avoid storing passwords, API keys, or other sensitive information in assistant memory.

---

## 🔮 Future Enhancements

- Automatic memory extraction.
- Advanced PDF RAG with page-level citations.
- Multiple document collections.
- Image understanding using vision models.
- Streaming AI responses.
- Continuous voice conversations.
- User authentication.
- Advanced conversation search.
- Improved dashboard and themes.
- More local AI models.

---

## 👩‍💻 Project Information

**Project Name:** Advanced AI Assistant

**Version:** 8.0

**Category:** Artificial Intelligence / NLP / Generative AI

**Framework:** Python + Streamlit

**LLM Runtime:** Ollama

**Primary Model:** Qwen 2.5 3B

---

## 📜 License

This project is intended for educational and personal development purposes.

You may modify and extend the project according to your requirements.
