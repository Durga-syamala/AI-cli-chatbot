# 🤖 AI CLI Chatbot

A Python-based command-line chatbot that integrates multiple Large Language Models (LLMs), allowing users to interact with different AI providers through a single terminal application.

## 🚀 Features

- Supports multiple LLM providers.
- Real-time streaming AI responses.
- Conversation history and memory.
- Configurable temperature and maximum tokens.
- Token usage and API cost tracking.
- Interactive command-line interface.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Ollama** – Run LLMs locally.
- **Groq API** – Fast AI inference.
- **Google Gemini API** – AI-powered responses.
- **OpenRouter API** – Access multiple AI models.
- **Rich** – Enhanced terminal interface.
- **Python-dotenv** – Environment variable management.

## 📂 Project Structure

```text
AI-cli-chatbot/
├── config/
├── core/
├── providers/
├── storage/
├── tests/
├── app.py
└── requirements.txt
```

## ⚙️ Installation and Setup

**1. Install Python**

Install Python 3.10 or later.

**2. Create a virtual environment**

```bash
python -m venv venv
```

Activate it:

Windows:
```bash
venv\Scripts\activate
```

Linux/macOS:
```bash
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure API keys**

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_api_key
GEMINI_API_KEY=your_api_key
OPENROUTER_API_KEY=your_api_key
```

Add only the API keys for the providers you want to use.

For Ollama, install Ollama separately and download a model:

```bash
ollama pull qwen2.5:1.5b
```

## ▶️ Run the Application

Start the chatbot:

```bash
python app.py
```

Select an AI provider and configure the model parameters, such as temperature and maximum output tokens.

You can then start interacting with the chatbot directly through your terminal.

## 💬 Available Commands

| Command | Description |
|---|---|
| `/help` | Display available commands |
| `/clear` | Clear conversation history |
| `/usage` | View token usage and cost |
| `/exit` | Exit the chatbot |

## 🔮 Future Improvements

- Persistent chat history.
- Additional AI provider integrations.
- Custom system prompts.
- Advanced conversation management.

---

**Built with Python ❤️ and powered by Multiple LLMs.**
