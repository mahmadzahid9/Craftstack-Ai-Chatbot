# CraftStack AI Chatbot

A modern AI chatbot built using Flask, Hugging Face Inference API, and live web search integration.

## Features

- Modern responsive chat interface
- Flask backend
- Hugging Face Inference API
- Qwen 2.5 language model
- DuckDuckGo live web search
- Live Gold Price API
- REST API architecture
- Environment variable support
- Easy deployment

## Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask
- Hugging Face Hub
- DuckDuckGo Search
- Requests

## Project Structure

```
CraftStack-AI-Chatbot/
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── app.py
├── search.py
├── tools.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/CraftStack-AI-Chatbot.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
HF_TOKEN=your_huggingface_token
```

Run the application

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| HF_TOKEN | Hugging Face API Token |

## APIs Used

- Hugging Face Inference API
- DuckDuckGo Search
- Gold API

## Future Improvements

- Conversation memory
- Authentication
- Chat history
- Multiple AI models
- Voice assistant
- Image generation

## License

This project is licensed under the MIT License.