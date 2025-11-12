# 🧠 Multimodal Chatbot (Image + Text)

A lightweight, locally hosted chatbot that combines image understanding with natural language responses. Built with Streamlit, BLIP for image captioning, and LLaMA3 via Ollama for fluent text generation.

## 🚀 Features

- 📷 Upload an image and ask questions about it
- 🖼️ Automatic image captioning using BLIP
- 🧠 Context-aware responses using LLaMA3 (via Ollama)
- 🎨 Tone control: Formal, Casual, Bullet Points
- 🧪 Debug prompt viewer for transparency
- 🛠️ Fully offline and modular design

## 🧩 Workflow

1. User uploads an image and enters a question
2. BLIP generates a caption describing the image
3. LangChain constructs a prompt using caption, question, and tone
4. Prompt is sent to LLaMA3 via Ollama for response
5. Streamlit displays the image, caption, and chatbot reply

## 📦 Installation

```bash
git clone https://github.com/your-username/multimodal-chatbot
cd multimodal-chatbot
pip install -r requirements.txt
