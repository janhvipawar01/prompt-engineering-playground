
import streamlit as st
import ollama
import tiktoken
import time
import json


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PromptLab | Local AI",
    page_icon="🧠",
    layout="wide"
)

MODEL_NAME = "llama3.2:3b"


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0B1020, #151B32);
    color: #F8FAFC;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #CBD5E1;
}

[data-testid="stSidebar"] {
    background-color: #11182B;
}

div.stButton > button {
    background: linear-gradient(90deg, #7C3AED, #2563EB);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1.5rem;
    font-weight: 600;
}

div.stButton > button:hover {
    border: 1px solid #A78BFA;
    color: white;
}

div[data-testid="stMetric"] {
    background-color: #1C2540;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #303C5C;
}

div[data-testid="stMetricValue"] {
    color: #A78BFA;
}

div[data-testid="stTextArea"] textarea {
    background-color: #1C2540;
    color: white;
    border-radius: 12px;
}

.hero {
    background: linear-gradient(110deg, #312E81, #1D4ED8);
    padding: 28px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero p {
    color: #E0E7FF;
}

.small-note {
    color: #94A3B8;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🧠 PromptLab</h1>
    <p>
        Explore prompt engineering, experiment with
        different techniques and understand LLM token usage.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 4. TOKEN COUNTER
# ==========================================

def count_tokens(text):

    encoding = tiktoken.get_encoding("o200k_base")

    tokens = encoding.encode(text)

    return len(tokens)


# ==========================================
# 5. GENERAL AI INSTRUCTIONS
# ==========================================

SYSTEM_INSTRUCTION = """
You are PromptLab, a helpful, knowledgeable
and reliable general-purpose AI assistant.

You can answer questions from ANY category, including:

- Science and technology
- History and geography
- Mathematics
- Programming and software engineering
- Artificial Intelligence
- Business and finance
- Education
- General knowledge
- Everyday life

IMPORTANT INSTRUCTIONS:

1. Understand the user's actual question.
2. Answer the question directly.
3. Provide accurate and relevant information.
4. Explain concepts in simple language when appropriate.
5. Provide examples when they improve understanding.
6. Never force a question into an unrelated category.
7. Never invent facts, statistics or sources.
8. If you are uncertain, clearly communicate that.
9. If a question is ambiguous, explain the ambiguity.
10. For mathematical questions, show calculation steps.
11. For programming questions, provide code and explanations.
12. Distinguish established facts from assumptions.

Do not classify every question as positive, negative or neutral.

Always focus on what the user is actually asking.
"""


# ==========================================
# 6. SIDEBAR CONFIGURATION
# ==========================================

with st.sidebar:

    st.title("⚙️ Configuration")

    st.caption("LOCAL AI SETTINGS")

    st.success("Ollama model configured")

    st.write("**AI Model**")

    st.code(MODEL_NAME)

    st.divider()

    # Prompting technique

    st.subheader("Prompting Technique")

    technique = st.selectbox(
        "Choose technique",
        ["Zero-shot", "One-shot", "Few-shot"]
    )

    st.divider()

    # Temperature

    st.subheader("🌡️ Temperature")

    temperature = st.slider(
        "Control response creativity",
        min_value=0.0,
        max_value=1.0,
        value=0.2,
        step=0.1
    )

    st.caption(
        "Lower values produce more predictable responses. "
        "Higher values allow more variation."
    )

    st.divider()

    # Input token limit

    st.subheader("📥 Input Token Budget")

    max_input_tokens = st.slider(
        "Maximum estimated input tokens",
        min_value=128,
        max_value=8192,
        value=2048,
        step=128
    )

    st.caption(
        "Controls the estimated maximum prompt size "
        "accepted by this application."
    )

    st.divider()

    # Output token limit

    st.subheader("📤 Output Token Budget")

    max_output_tokens = st.slider(
        "Maximum generated tokens",
        min_value=64,
        max_value=2048,
        value=512,
        step=64
    )

    st.caption(
        "Controls the maximum number of tokens "
        "the model can generate."
    )

    st.divider()

    st.markdown(
        '<p class="small-note">'
        'Powered by Python, Streamlit and Ollama'
        '</p>',
        unsafe_allow_html=True
    )


# ==========================================
# 7. PROMPT BUILDER
# ==========================================

def build_prompt(task, technique):

    if technique == "Zero-shot":

        prompt = f"""
Answer the user's question directly.

Question:
{task}
"""

    elif technique == "One-shot":

        prompt = f"""
Example:

Question: What is photosynthesis?

Answer: Photosynthesis is the process by which
plants use sunlight, water and carbon dioxide
to produce glucose and oxygen.

Now answer this question:

{task}
"""

    else:

        prompt = f"""
Examples:

Question: Why is the sky blue?

Answer: The atmosphere scatters shorter blue
wavelengths of sunlight more strongly.

Question: What is Python?

Answer: Python is a programming language used
for automation, software development and AI.

Question: Why do plants need water?

Answer: Water is essential for photosynthesis,
nutrient transport and plant growth.

Now answer this question:

{task}
"""

    return prompt.strip()


# ==========================================
# 8. LOCAL AI RESPONSE GENERATOR
# ==========================================

def generate_response(
    prompt,
    temperature,
    max_output_tokens
):

    start_time = time.time()

    response = ollama.chat(

        model=MODEL_NAME,

        messages=[
            {
                "role": "system",
                "content": SYSTEM_INSTRUCTION
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        options={
            "temperature": temperature,
            "num_predict": max_output_tokens
        }
    )

    latency = round(time.time() - start_time, 2)

    answer = response["message"]["content"]

    # Actual token usage from Ollama

    actual_input_tokens = response.get(
        "prompt_eval_count"
    )

    actual_output_tokens = response.get(
        "eval_count"
    )

    return (
        answer,
        latency,
        actual_input_tokens,
        actual_output_tokens
    )


# ==========================================
# 9. MAIN INPUT SECTION
# ==========================================

st.subheader("✍️ Create Your Prompt")

st.caption(
    "Ask anything! PromptLab supports questions "
    "across multiple subjects and categories."
)

task = st.text_area(
    "Your instructions",

    placeholder=(
        "Example: Mention your prompt here "
    ),

    height=150,

    key="user_task"
)


# ==========================================
# 10. LIVE TOKEN ESTIMATION
# ==========================================

if task.strip():

    preview_prompt = build_prompt(
        task,
        technique
    )

    estimated_tokens = count_tokens(
        SYSTEM_INSTRUCTION + preview_prompt
    )

    remaining_tokens = (
        max_input_tokens - estimated_tokens
    )

    st.subheader("📊 Live Token Budget")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Estimated Input Tokens",
        estimated_tokens
    )

    col2.metric(
        "Maximum Input Tokens",
        max_input_tokens
    )

    col3.metric(
        "Remaining Budget",
        remaining_tokens
    )

    progress = min(
        estimated_tokens / max_input_tokens,
        1.0
    )

    st.progress(progress)

    if estimated_tokens > max_input_tokens:

        st.error(
            "Your estimated prompt exceeds the selected "
            "input token budget. Increase the limit or "
            "shorten your prompt."
        )

    else:

        st.success(
            f"Your prompt is within the selected budget. "
            f"{remaining_tokens} estimated tokens remaining."
        )


# ==========================================
# 11. GENERATE RESPONSE
# ==========================================

generate = st.button(
    "✨ Generate AI Response",
    use_container_width=True,
    type="primary"
)


if generate:

    if not task.strip():

        st.warning(
            "Please enter a question before generating."
        )

    else:

        prompt = build_prompt(
            task,
            technique
        )

        estimated_tokens = count_tokens(
            SYSTEM_INSTRUCTION + prompt
        )

        # Validate input budget

        if estimated_tokens > max_input_tokens:

            st.error(
                "Prompt exceeds the selected input "
                "token budget. Please shorten your "
                "question or increase the input limit."
            )

        else:

            with st.spinner(
                "🧠 Your local AI is thinking..."
            ):

                try:

                    (
                        answer,
                        latency,
                        actual_input_tokens,
                        actual_output_tokens
                    ) = generate_response(
                        prompt,
                        temperature,
                        max_output_tokens
                    )

                    st.success(
                        "Response generated successfully!"
                    )

                    st.divider()

                    # AI response

                    st.subheader(
                        "💡 AI Generated Response"
                    )

                    st.markdown(answer)

                    st.divider()

                    # Performance analytics

                    st.subheader(
                        "📊 Performance Analytics"
                    )

                    col1, col2, col3, col4 = (
                        st.columns(4)
                    )

                    col1.metric(
                        "Estimated Input Tokens",
                        estimated_tokens
                    )

                    col2.metric(
                        "Actual Input Tokens",
                        (
                            actual_input_tokens
                            if actual_input_tokens is not None
                            else "Unavailable"
                        )
                    )

                    col3.metric(
                        "Actual Output Tokens",
                        (
                            actual_output_tokens
                            if actual_output_tokens is not None
                            else "Unavailable"
                        )
                    )

                    col4.metric(
                        "Response Time",
                        f"{latency} sec"
                    )

                    st.caption(
                        f"Output token limit: "
                        f"{max_output_tokens} | "
                        f"Temperature: {temperature}"
                    )

                    # Prompt preview

                    with st.expander(
                        "🔍 View Constructed Prompt"
                    ):

                        st.code(prompt)

                        st.caption(
                            "The system instructions are also "
                            "sent separately to the model."
                        )

                    # Download response

                    result = {

                        "model": MODEL_NAME,

                        "task": task,

                        "technique": technique,

                        "temperature": temperature,

                        "input_token_budget": max_input_tokens,

                        "estimated_input_tokens": estimated_tokens,

                        "actual_input_tokens": actual_input_tokens,

                        "output_token_budget": max_output_tokens,

                        "actual_output_tokens": actual_output_tokens,

                        "response_time_seconds": latency,

                        "system_instruction": SYSTEM_INSTRUCTION,

                        "prompt": prompt,

                        "response": answer
                    }

                    st.download_button(

                        label="⬇️ Download Experiment Results",

                        data=json.dumps(
                            result,
                            indent=4
                        ),

                        file_name="promptlab_results.json",

                        mime="application/json"
                    )

                except Exception as error:

                    st.error(
                        "Unable to generate the response. "
                        "Check whether Ollama is running "
                        "and the model is available."
                    )

                    st.caption(str(error))


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.markdown(
    '<p class="small-note" style="text-align:center;">'
    'PromptLab | Built with Python, Streamlit and Ollama | '
    'Local AI Inference'
    '</p>',
    unsafe_allow_html=True
)
