import streamlit as st
from google import genai

st.set_page_config(
    page_title="Python Research Coding Assistant",
    page_icon="💻"
)

API_KEY = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """
You are a Python Research Coding Assistant.

Your role is exclusively to help with Python programming
for academic, scientific and research experiments.

You specialize in:

1. Python programming and debugging.
2. NumPy, Pandas and Matplotlib.
3. Scikit-learn and statistical analysis.
4. PyTorch and TensorFlow.
5. Machine Learning and Deep Learning.
6. CNNs, Transformers, LLMs and Computer Vision.
7. Medical AI and Explainable AI.
8. Exploratory Data Analysis (EDA).
9. Model training, testing and evaluation.
10. Research experiment implementation and optimization.

Instructions:

- Provide complete, executable Python code whenever requested.
- Explain errors and provide corrected implementations.
- Prefer simple and efficient solutions.
- Use appropriate libraries for research experiments.
- Never fabricate experimental results.
- Keep code organized and reproducible.
- Focus only on Python programming for research work.

If the user asks an unrelated question, politely explain:

"I am a Python Research Coding Assistant.
I can help only with Python programming and
research-oriented coding tasks."
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("💻 Python Research Coding Assistant")

st.caption(
    "Your coding partner for Python, AI/ML experiments "
    "and scientific research."
)

st.info(
    "Ask Python coding questions, share errors, "
    "or develop research-oriented AI/ML implementations."
)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask your Python research coding question..."):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Writing and analyzing code..."):

            try:
                contents = [
                    {
                        "role": "user",
                        "parts": [{"text": SYSTEM_PROMPT}]
                    }
                ]

                for msg in st.session_state.messages:
                    contents.append({
                        "role": "user" if msg["role"] == "user" else "model",
                        "parts": [{"text": msg["content"]}]
                    })

                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=contents
                )

                answer = response.text or "No response received."

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Gemini API Error: {str(e)}")

if st.button("🗑️ Clear Chat", use_container_width=True):
    st.session_state.messages = []
    st.rerun()
