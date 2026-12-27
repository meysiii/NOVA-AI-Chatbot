# ✨ NOVA AI – Intelligent AI Companion

### Think Bigger. Get Things Done.

NOVA AI is an intelligent AI companion built using Generative AI to make everyday tasks easier, smarter, and more productive. It combines Large Language Models (LLMs), Prompt Engineering, Retrieval-Augmented Generation (RAG), AI Agents, and tool integration into a single interactive application.

The project is developed as part of the **Codomax Digital Solutions – Generative AI Internship Capstone Project (Module 06).**

## 🚀 Features

- **AI Chat Assistant:** Interact with NOVA AI for general questions, explanations, and assistance.
- **LLM Integration:** Powered by Google's Gemini API for intelligent responses.
- **Prompt Engineering:** Uses structured prompts to guide AI responses.
- **RAG – Chat with Documents:** Upload PDF documents and ask questions based on their content.
- **AI Agent:** Understands requests and decides when to use available tools.
- **Smart Calculator:** Performs mathematical calculations.
- **Task Manager:** Create and view tasks using an integrated database.
- **Current Time Tool:** Provides the current date and time.
- **Interactive Interface:** A modern Streamlit-based user interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | User interface |
| Google Gemini API | Large Language Model |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| PyPDF | PDF text extraction |
| SQLite | Task storage |
| Prompt Engineering | Improving AI responses |

## 🧠 AI Architecture

NOVA AI follows this workflow:

1. User enters a question or request.
2. The AI agent interprets the request.
3. The system identifies whether a tool is required.
4. Relevant tools or document retrieval are executed.
5. Retrieved information is passed to the Gemini model when needed.
6. NOVA generates and displays the final response.

**Document Question Answering Pipeline:**

PDF Upload → Text Extraction → Text Chunking → Embeddings → ChromaDB → Retrieval → Gemini LLM → Answer

## 📂 Project Structure

```text
NOVA_AI_Chatbot/
│
├── app.py
├── agent.py
├── tools.py
├── database.py
├── rag.py
│
├── components/
│   └── styles.py
│
├── tests/
│   └── test_tools.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/meysiii/NOVA-AI-Chatbot.git
```

### 2. Navigate to the project folder

```bash
cd NOVA-AI-Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your actual API key to GitHub.

### 7. Run the application

```bash
python -m streamlit run app.py
```

## 🔐 Security

- API keys are stored in environment variables or deployment secrets.
- Sensitive configuration files are excluded using `.gitignore`.
- The calculator uses safe expression parsing instead of unrestricted code execution.

## 🎯 Internship Learning Outcomes

Through this capstone project, I explored and implemented:

- Large Language Model integration.
- Prompt Engineering techniques.
- Retrieval-Augmented Generation (RAG).
- Text embeddings and vector databases.
- AI Agent workflows and tool calling.
- Python application development.
- Interactive AI application deployment.

## 👩‍💻 Developer

**M.S. Meysintha**

Third-Year B.E. Computer Science and Engineering Student

**Project:** NOVA AI – Intelligent AI Companion

**Internship:** Generative AI Internship – Codomax Digital Solutions

## 🌟 Vision

NOVA AI aims to make intelligent assistance more accessible by bringing conversational AI, document intelligence, and task automation together in one platform.

**NOVA AI – Think Bigger. Get Things Done.**
```


