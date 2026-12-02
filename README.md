# 🧠 PromptLab – Local AI Prompt Engineering Playground

PromptLab is a local AI-powered prompt engineering playground built using Python, Streamlit and Ollama.

It allows users to experiment with different prompting techniques, control model temperature, monitor token usage and generate responses using a locally hosted Large Language Model (LLM).

## 🚀 Features

- **General-purpose AI assistant:** Ask questions across different subjects and categories.
- **Prompt Engineering:** Experiment with Zero-shot, One-shot and Few-shot prompting.
- **Temperature Control:** Adjust response creativity and variation.
- **Input Token Budget:** Set an estimated maximum input token budget.
- **Output Token Budget:** Control the maximum number of generated tokens.
- **Token Analytics:** View estimated and actual token usage reported by Ollama.
- **Response Time Tracking:** Measure AI response generation time.
- **Experiment Export:** Download prompt and response details as JSON.
- **Local AI Inference:** Run the model locally using Ollama.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | User interface |
| Ollama | Local LLM integration |
| Llama 3.2 (3B) | Language model |
| Tiktoken | Token estimation |

## 📁 Project Structure

```text
prompt-engineering-playground/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd prompt-engineering-playground
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama

Download and install Ollama:

https://ollama.com/

### 6. Download the language model

```bash
ollama pull llama3.2:3b
```

Make sure the Ollama service is running.

### 7. Run PromptLab

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🧪 Prompting Techniques

| Technique | Description |
|---|---|
| Zero-shot | Generate a response without providing examples |
| One-shot | Provide one example to guide the response |
| Few-shot | Provide multiple examples to guide the response |

## 📊 Performance Monitoring

PromptLab tracks:

- Estimated input tokens
- Actual input tokens reported by Ollama
- Actual output tokens reported by Ollama
- Response generation time
- Configured input and output token budgets

**Note:** Tiktoken uses the `o200k_base` encoding for estimation. It does not exactly match the Llama 3.2 tokenizer.

## 🎯 Project Objective

The objective of PromptLab is to understand and practically explore:

- Prompt engineering fundamentals
- Large Language Models
- Local model inference
- Tokenization and context windows
- Temperature and generation parameters
- LLM performance monitoring
- Building AI applications with Python

## 🔮 Future Enhancements

- Support for multiple local LLMs
- Conversation history and memory
- Retrieval-Augmented Generation (RAG)
- Web search integration
- Response quality evaluation
- AI response comparison across models

## 👩‍💻 Author

Developed as a hands-on Generative AI learning project to explore prompt engineering and local LLM applications.