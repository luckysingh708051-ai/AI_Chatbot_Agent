import os
import streamlit as st
from streamlit_mic_recorder import mic_recorder
from modules.youtube import get_transcript
from modules.chatbot import get_response
from modules.pdf_chat import extract_pdf_text
from modules.image_chat import analyze_image
from modules.text_to_speech import text_to_speech
from modules.voice import speech_to_text

# ---------------- Page Config ---------------- #

st.set_page_config(
    page_title="AI Chatbot Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)
with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )
st.markdown("""
<h1 style='text-align:center;'>
🤖 AI Chatbot Agent
</h1>

<p style='text-align:center;color:#94a3b8;'>
Powered by Groq AI • PDF Chat • Image Upload • Voice
</p>
""", unsafe_allow_html=True)

# ---------------- Session State ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

if "image_path" not in st.session_state:
    st.session_state.image_path = None

# ---------------- Sidebar ---------------- #

with st.sidebar:
    pdf = st.file_uploader(
        "📄 Upload PDF",
        type=["pdf"],
        key="pdf_upload"
    )
 # ---------------- PDF Upload ---------------- #
    if pdf:

        os.makedirs("uploads", exist_ok=True)

        pdf_path = os.path.join("uploads", pdf.name)

        with open(pdf_path, "wb") as f:
            f.write(pdf.getbuffer())

        with st.spinner("Reading PDF..."):
            st.session_state.pdf_text = extract_pdf_text(pdf_path)

        st.success(f"📄 {pdf.name} loaded successfully")

    # ---------------- Voice Recorder ---------------- #

    st.markdown("### 🎤 Voice Input")

    audio = mic_recorder(
        start_prompt="🎙 Start Recording",
        stop_prompt="⏹ Stop Recording",
        just_once=True,
        use_container_width=True,
        key="voice_recorder"
    )

    voice_prompt = ""

    if audio:

        voice_prompt = speech_to_text(audio)

        if voice_prompt:
            st.success(f"🎤 {voice_prompt}")
   # ---------------- Image Upload ---------------- #

    image = st.file_uploader(
        "🖼 Upload Image",
        type=["png", "jpg", "jpeg"],
        key="image_uploader"
    )

    if image:

        os.makedirs("uploads", exist_ok=True)

        image_path = os.path.join("uploads", image.name)

        with open(image_path, "wb") as f:
            f.write(image.getbuffer())

        st.session_state.image_path = image_path

        st.image(image, caption="Uploaded Image", use_container_width=True)

        st.success(f"🖼 {image.name} uploaded successfully")

    # ---------------- Clear Chat ---------------- #

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []
        st.session_state.pdf_text = ""
        st.session_state.image_path = None

        st.rerun()
    st.divider()

    st.metric(
    "💬 Total Messages",
    len(st.session_state.messages)
    )

    history = ""

    for msg in st.session_state.messages:

      history += f"{msg['role'].upper()}:\n"

      history += msg["content"]

      history += "\n\n"

    st.download_button(
        "📥 Download Chat",
        history,
        file_name="chat_history.txt"
    )
# ---------------- Display Chat ---------------- #

# ---------------- Welcome Screen & Chat Container ---------------- #

welcome_placeholder = st.empty()

if len(st.session_state.messages) == 0:
    welcome_placeholder.markdown("""
    <div style='text-align:center;padding:70px;'>

    <h2>👋 Welcome to AI Chatbot Agent</h2>

    <p style='color:#94a3b8;font-size:18px;'>
    Ask questions • Upload PDFs • Upload Images • Voice Chat
    </p>

    </div>
    """, unsafe_allow_html=True)
else:
    welcome_placeholder.empty()

chat_container = st.container()

with chat_container:
    for msg in st.session_state.messages:
        avatar = "👤" if msg["role"] == "user" else "🤖"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])
            audio_path = msg.get("audio")
            if audio_path and os.path.exists(audio_path):
                st.audio(audio_path, format="audio/mp3")
        st.empty()

# ---------------- Chat Input ---------------- #

typed_prompt = st.chat_input("Ask anything...")

prompt = voice_prompt if voice_prompt else typed_prompt

if prompt:
    # Avoid duplicating the same user message if a rerun replays it
    if not (
        st.session_state.messages
        and st.session_state.messages[-1]["role"] == "user"
        and st.session_state.messages[-1]["content"] == prompt
    ):
        welcome_placeholder.empty()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with chat_container:
            with st.chat_message("user", avatar="👤"):
                st.markdown(prompt)

            with st.chat_message("assistant", avatar="🤖"):
                with st.spinner("🤖 AI is thinking..."):

                    # Image
                    if st.session_state.image_path:

                        answer = analyze_image(
                            st.session_state.image_path,
                            prompt
                        )

                    # PDF
                    elif st.session_state.pdf_text.strip():

                        answer = get_response(
                            prompt,
                            st.session_state.pdf_text
                        )

                    # YouTube / Normal Chat
                    else:

                        if "youtube.com" in prompt or "youtu.be" in prompt:
                            transcript = get_transcript(prompt)

                            if transcript and not transcript.startswith("Error"):

                                answer = get_response(
                                    f"Summarize this YouTube transcript:\n\n{transcript}"
                                )

                            else:

                                answer = transcript or "❌ Could not fetch YouTube transcript."

                        else:

                            answer = get_response(prompt)

                # Save reply BEFORE slow TTS so it is never lost on rerun
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

                st.markdown(answer)

                if not answer.startswith("❌"):
                    try:
                        audio_file = text_to_speech(answer[:500])
                        st.session_state.messages[-1]["audio"] = audio_file
                    except Exception as e:
                        st.warning(f"Voice Output Error: {e}")

        st.rerun()