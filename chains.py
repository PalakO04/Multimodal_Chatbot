from langchain_core.prompts import PromptTemplate
from langchain_community.llms import Ollama

def build_prompt(caption, question, tone):
    tone_map = {
        "Formal": "Respond professionally and clearly.",
        "Casual": "Respond in a friendly and relaxed tone.",
        "Bullet Points": "Respond using concise bullet points."
    }

    prompt = f"""
You are a helpful AI assistant. Here's the image description: "{caption}"
The user asked: "{question}"

{tone_map[tone]}
Avoid repetition. Be clear, relevant, and insightful.
"""
    return prompt

def get_response(prompt, model_name="llama3"):
    llm = Ollama(model=model_name)
    return llm.invoke(prompt)
