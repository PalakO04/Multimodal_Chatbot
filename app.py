import streamlit as st
from PIL import Image
from image_captioning import load_blip, generate_caption
from chains import build_prompt, get_response

st.set_page_config(page_title="Multimodal Chatbot", layout="centered")
st.title("🧠 Multimodal Chatbot with BLIP + LLaMA3")

processor, blip_model = load_blip()

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
user_query = st.text_input("Enter your question about the image")
tone = st.selectbox("Choose response tone", ["Formal", "Casual", "Bullet Points"])

if uploaded_file and user_query:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_container_width=True)

    with st.spinner("Generating caption and response..."):
        try:
            caption = generate_caption(image, processor, blip_model)
            prompt = build_prompt(caption, user_query, tone)
            response = get_response(prompt)

            st.markdown("### 🖼️ Image Caption")
            st.success(f"**{caption}**")

            st.markdown("### 🤖 Chatbot Response")
            st.markdown(f"""
            <div style='background-color:#000000;color:#ffffff;padding:15px;border-radius:5px;white-space:pre-wrap'>
            {response}
            </div>
            """, unsafe_allow_html=True)

            st.markdown("### 🧪 Debug Prompt")
            st.code(prompt)

        except Exception as e:
            st.error(f"Error: {str(e)}")
else:
    st.info("Upload an image and enter a question to begin.")
