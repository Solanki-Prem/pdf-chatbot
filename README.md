# 📄 PDF Chatbot with Conversational Memory

An intelligent **Retrieval-Augmented Generation (RAG)** chatbot built using **LangChain** that allows users to upload PDF documents and have natural, multi-turn conversations about their content.

The application combines **Google Gemini** for reasoning, **Hugging Face embeddings** for semantic search, and **Maximum Marginal Relevance (MMR)** retrieval to provide accurate, context-aware, and diverse responses while maintaining complete conversational history.

---

## 🚀 Features

### 💬 Multi-Turn Conversations

* Maintains complete chat history using LangChain's native message schema:

  * `HumanMessage`
  * `AIMessage`
* Supports contextual follow-up questions.
* Preserves conversation flow across multiple interactions.

### 📚 Advanced PDF Processing

* Loads PDF documents dynamically from user-provided file paths.
* Uses custom text chunking strategies optimized for RAG applications.
* Handles large documents efficiently.

### 🔍 Maximum Marginal Relevance (MMR) Retrieval

* Retrieves the most relevant and diverse document chunks.
* Reduces redundancy in retrieved contexts.
* Improves response quality and factual grounding.

### ⚡ LangChain Expression Language (LCEL)

Built entirely using modern LangChain primitives:

* `RunnableParallel`
* `RunnableLambda`
* `RunnablePassthrough`
* `ChatPromptTemplate`

### 🧠 Conversational RAG

Combines:

* User query
* Retrieved document context
* Previous conversation history

to generate contextually accurate responses.

---

# 🏗️ Project Architecture

```text
                      [ Input PDF Document ]
                                │
                         ( PDF Loader )
                                │
                        ( Text Splitter )
                                │
                         ( Embeddings )
                                │
                         ( Vector Store )
                                │
      [ User Query ] ──> ( RunnableParallel ) <── [ Chat History ]
                                │
                  ( Context + History Assembly )
                                │
                       ( Prompt Template )
                                │
                      ( Google Gemini )
                                │
                       ( Output Parser )
                                │
                         [ AI Response ]
```

---

# 📂 Project Structure

```text
pdf-chatbot/
│
├── embedding_model.py     # Hugging Face embedding model
├── llm.py                 # Google Gemini model configuration
├── pdf_loader.py          # PDF document loader
├── text_splitter.py       # Document chunking logic
├── vector_store.py        # Vector database setup
├── prompts.py             # Chat prompt templates
├── main.py                # Main execution loop
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

# 🛠️ Tech Stack

* Python
* LangChain
* LangChain Expression Language (LCEL)
* Google Gemini
* Hugging Face Embeddings
* Chroma Vector Database
* PyPDF
* Retrieval-Augmented Generation (RAG)

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/pdf-chatbot.git

cd pdf-chatbot
```

---

## 2. Create a Virtual Environment

### macOS/Linux

```bash
python -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Export your API keys before running the application.

### macOS/Linux

```bash
export GOOGLE_API_KEY="your_google_api_key"
export HUGGINGFACEHUB_API_TOKEN="your_huggingface_token"
```

### Windows

```cmd
set GOOGLE_API_KEY=your_google_api_key
set HUGGINGFACEHUB_API_TOKEN=your_huggingface_token
```

Alternatively, create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
HUGGINGFACEHUB_API_TOKEN=your_huggingface_token
```

* `GOOGLE_API_KEY` is used for accessing Google Gemini models.
* `HUGGINGFACEHUB_API_TOKEN` is used for accessing Hugging Face embedding models and services.

---

# 🤖 Model Configuration

This project uses:

### Large Language Model

```python
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)
```

### Embedding Model

```python
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
```

---

# ▶️ Running the Application

Run the chatbot using:

```bash
python main.py
```

---

# 💻 Example Usage

```text
Enter the pdf path...
> /path/to/document.pdf

You:
> What is the main thesis of this paper?

AI:
The document proposes a scalable strategy for model deployment by...

You:
> Who wrote the paper?

AI:
The paper was authored by Jane Doe and John Smith in 2024.

You:
> Summarize chapter 3.

AI:
Chapter 3 discusses the evaluation methodology and experimental setup.

You:
> quit
```

---

# 🔄 Pipeline Flow

```text
User Question
      │
      ▼
Chat History
      │
      ▼
RunnableParallel
      │
      ▼
MMR Retriever
      │
      ▼
Context + History Assembly
      │
      ▼
ChatPromptTemplate
      │
      ▼
Google Gemini
      │
      ▼
StrOutputParser
      │
      ▼
Final Response
```

---

# 🎯 Concepts Demonstrated

* Retrieval-Augmented Generation (RAG)
* Conversational Memory
* LangChain Expression Language (LCEL)
* RunnableParallel
* RunnableLambda
* RunnablePassthrough
* Vector Databases
* Maximum Marginal Relevance (MMR)
* Prompt Engineering
* Semantic Search
* PDF Processing
* Embedding Models

---

# 🔮 Future Improvements

* Streamlit Web Interface
* Persistent Chat History
* Multiple PDF Support
* Hybrid Search (Dense + Sparse Retrieval)
* Citation-Based Responses
* Streaming Token Output
* Agentic RAG Workflows
* Document Comparison

---

