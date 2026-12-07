# 🧠 PromptLab – GenAI Prompt Engineering Playground

An interactive, local AI-powered Prompt Engineering Playground built using **Python, Streamlit, Ollama, and Llama 3.2 3B**.

PromptLab allows users to experiment with different prompting techniques, generate AI responses, configure model parameters, and monitor token usage and response performance through an interactive dashboard.

This project demonstrates practical applications of Generative AI and Large Language Models (LLMs), with a focus on understanding how different prompting techniques influence AI-generated responses.

---

## 📸 Application Screenshots

### 1. PromptLab Dashboard

The main dashboard provides an interactive interface to configure the local AI model and experiment with prompt engineering.

![PromptLab Dashboard](screenshots/dashboard-model.png)

### 2. Model Configuration

Configure the local Ollama model and select the prompting technique.

![Model Configuration](screenshots/Dashboard-Model-Configuration.png)

### 3. Generation Settings

Adjust temperature and configure input and output token budgets to experiment with LLM generation.

![Generation Settings](screenshots/Dashboard-Generation-Settings.png)

---

## 🧪 Prompt Engineering Experiments

PromptLab demonstrates three fundamental prompt engineering techniques using the Llama 3.2 3B model.

### 1. Zero-Shot Prompting

**Concept:** The model receives an instruction or question without any examples.

**Example prompt:**

> Explain Generative AI to a 15-year-old student. Use a simple real-world example and explain how it differs from traditional AI.

**Prompt:**

![Zero-Shot Prompt](screenshots/Zero-Shot.png)

**AI-Generated Response:**

![Zero-Shot Output](screenshots/Zero-Shot-Output.png)

### 2. One-Shot Prompting

**Concept:** The model receives one example to understand the expected response format or style.

**Example prompt:**

> Explain what an API is using a simple real-world analogy.

**Prompt:**

![One-Shot Prompt](screenshots/One-Shot.png)

**AI-Generated Response:**

![One-Shot Output](screenshots/One-Shot-Output.png)

### 3. Few-Shot Prompting

**Concept:** The model receives multiple examples to guide its response toward a particular format or pattern.

**Example prompt:**

> Explain Machine Learning, Deep Learning, and Generative AI. For each, provide a definition and one real-world example.

**Prompt:**

![Few-Shot Prompt](screenshots/Few-Shot.png)

**AI-Generated Response:**

![Few-Shot Output](screenshots/Few-Shot-Output.png)

---

## 📊 Token Analytics and Model Performance

PromptLab provides token-related information and response performance metrics to help understand LLM usage.

The application displays:

- Input token count
- Output token count
- Estimated token usage
- Input token budget
- Output token budget
- Response latency
- AI-generated response
- Downloadable experiment results in JSON format

![Token Analytics](screenshots/token-analytics.png)

**Note:** Token estimates generated using tiktoken may differ from the actual tokenizer used by Llama 3.2. The input token budget is an application-level estimate, not a modification of the model's context window.

---

## ✨ Key Features

- **Local LLM Integration:** Generate responses using Ollama and Llama 3.2 3B.
- **Zero-Shot Prompting:** Generate responses without providing examples.
- **One-Shot Prompting:** Guide responses using a single example.
- **Few-Shot Prompting:** Guide responses using multiple examples.
- **Temperature Control:** Adjust response variability and creativity.
- **Token Budget Management:** Configure input and output token budgets.
- **Token Analytics:** Monitor estimated and actual token usage where available.
- **Response Latency:** Track the time taken to generate responses.
- **Experiment Export:** Download experiment results in JSON format.
- **Interactive Dashboard:** Explore prompt engineering through a Streamlit interface.
- **Local AI Inference:** Run the language model locally without depending on a hosted LLM API.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web interface |
| Ollama | Local LLM execution |
| Llama 3.2 3B | Large Language Model |
| tiktoken | Token estimation |
| Git | Version control |
| GitHub | Source code hosting |

---

## 🧠 Prompt Engineering Techniques

| Technique | Description |
|---|---|
| Zero-Shot | Generate responses without examples |
| One-Shot | Provide one example to guide the response |
| Few-Shot | Provide multiple examples to guide the response |

These techniques demonstrate how instructions and examples can influence the structure and consistency of LLM responses.

---

## 📂 Project Structure

```text
prompt-engineering-playground/
│
├── screenshots/
│   ├── dashboard-overview.png
│   ├── model-configuration.png
│   ├── generation-settings.png
│   │
│   ├── zero-shot-prompt.png
│   ├── zero-shot-output.png
│   │
│   ├── one-shot-prompt.png
│   ├── one-shot-output.png
│   │
│   ├── few-shot-prompt.png
│   ├── few-shot-output.png
│   │
│   └── token-analytics.png
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Ollama installed on your system
- Llama 3.2 3B model

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/prompt-engineering-playground.git
```

Navigate to the project directory:

```bash
cd prompt-engineering-playground
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username.

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Download the Ollama model

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running before starting the application.

### Step 6: Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

---

## 📦 Dependencies

The project uses the following Python packages:

```text
streamlit
ollama
tiktoken
```

These dependencies are listed in `requirements.txt`.

Install them using:

```bash
python -m pip install -r requirements.txt
```

---

## 🎯 Project Objectives

This project was developed to gain practical experience with:

- Generative AI and Large Language Models
- Prompt engineering strategies
- Local LLM execution using Ollama
- Tokenization and token management
- Model parameter configuration
- Building interactive AI applications
- Monitoring LLM response performance
- Experimenting with different prompting techniques

---

## 🔮 Future Enhancements

- Compare responses across multiple LLM models.
- Introduce advanced prompt templates.
- Implement conversation history.
- Add prompt evaluation and response-quality scoring.
- Integrate Retrieval-Augmented Generation (RAG).
- Support additional local language models.
- Add side-by-side comparisons of Zero-shot, One-shot, and Few-shot responses.

---

## 👩‍💻 Author

Developed as part of my hands-on learning journey in **Generative AI, Prompt Engineering, and AI Engineering**.

If you find this project useful, please consider giving the repository a ⭐.

