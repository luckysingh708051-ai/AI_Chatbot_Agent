# 🤖 AI Chatbot Agent

An interactive Streamlit AI chatbot powered by **Groq** and **Google Gemini**, supporting text chat, PDF Q&A, image analysis, YouTube transcript summarization, voice input, and text-to-speech output.

## 🌐 Live Demo

**Live App:** [https://ai-chatbot-agent-je6f.onrender.com](https://ai-chatbot-agent-je6f.onrender.com)

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/luckysingh708051-ai/AI_Chatbot_Agent)

## ✨ Features

- **AI Chat (Groq):** Fast responses using `openai/gpt-oss-120b`
- **PDF Chat:** Upload a PDF and ask questions answered strictly from its content
- **Image Analysis (Gemini):** Upload `.png`, `.jpg`, or `.jpeg` images and ask questions about them
- **YouTube Summarizer:** Paste a YouTube link (`youtube.com` or `youtu.be`) to summarize its transcript
- **Voice Input & Output:** Record voice prompts and listen to spoken responses (`gTTS`)
- **Chat Management:** Message counter, clear chat, and download chat history as `.txt`

## 🛠️ Local Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/luckysingh708051-ai/AI_Chatbot_Agent.git
   cd AI_Chatbot_Agent
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables:**  
   Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key
   GEMINI_API_KEY=your_gemini_api_key
   ```

5. **Run the app:**
   ```bash
   streamlit run app.py
   ```

## 🔐 Environment Variables

| Variable | Description |
| :--- | :--- |
| `GROQ_API_KEY` | API key for Groq chat, PDF Q&A, and YouTube summarization |
| `GEMINI_API_KEY` | API key for Gemini image analysis |

When deploying on Render via [render.yaml](render.yaml), add both keys under **Environment** in your Render service dashboard.

## 📁 Project Structure

```text
AI_Chatbot_Agent/
├── app.py                  # Main Streamlit app
├── render.yaml             # Render Blueprint configuration
├── requirements.txt        # Python dependencies
├── assets/
│   └── style.css           # Custom UI styling
└── modules/
    ├── chatbot.py          # Groq chat & PDF Q&A
    ├── image_chat.py       # Gemini image analysis
    ├── pdf_chat.py         # PDF text extraction
    ├── text_to_speech.py   # gTTS voice output
    ├── voice.py            # Speech-to-text input
    └── youtube.py          # YouTube transcript fetcher
```
