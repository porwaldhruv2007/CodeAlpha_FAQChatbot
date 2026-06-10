# CodeAlpha Language Translator and FAQ Chatbot

This repository contains two CodeAlpha AI/NLP projects in one Flask application:

1. Language Translation Tool
2. Chatbot for FAQs

The project is prepared for a GitHub repository named `CodeAlpha_LanguageTranslator_FAQChatbot`.

## Why These Two Tasks Were Selected

The translator and FAQ chatbot are the easiest two tasks from the provided list because they can be completed with lightweight NLP/API logic and a web interface. The music generation task requires dataset collection, model training, and MIDI generation. Object detection and tracking needs real-time video processing and heavier model setup.

## Features

### Language Translation Tool

- Text input area
- Source and target language selectors
- Translation through the MyMemory Translation API
- Local fallback dictionary for common demo phrases when the API is unavailable
- Copy translated text button

### FAQ Chatbot

- Topic-based FAQ dataset
- Text preprocessing with TF-IDF vectorization
- Cosine similarity matching
- Chat-style web interface
- Confidence score for the matched answer

## Project Structure

```text
CodeAlpha_LanguageTranslator_FAQChatbot/
├── app.py
├── data/
│   └── faqs.json
├── docs/
│   └── step_by_step.md
├── requirements.txt
├── services/
│   ├── __init__.py
│   ├── faq_bot.py
│   └── translator.py
├── static/
│   ├── app.js
│   └── styles.css
├── templates/
│   └── index.html
└── tests/
    └── test_services.py
```

## Setup

Use the Python environment mentioned in `dependencies.txt`:

```powershell
D:\Users\Ajay\anaconda3\envs\PY39\python.exe -m pip install -r requirements.txt
```

Most required packages are already available in that environment.

## Run

```powershell
D:\Users\Ajay\anaconda3\envs\PY39\python.exe app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Test

```powershell
D:\Users\Ajay\anaconda3\envs\PY39\python.exe -m unittest discover -s tests
```

## GitHub Upload

Suggested repository name:

```text
CodeAlpha_LanguageTranslator_FAQChatbot
```

Commands:

```powershell
git init
git add .
git commit -m "Initial CodeAlpha AI projects"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/CodeAlpha_LanguageTranslator_FAQChatbot.git
git push -u origin main
```
