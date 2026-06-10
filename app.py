from flask import Flask, jsonify, render_template, request

from services.faq_bot import FAQBot
from services.translator import TranslatorService


app = Flask(__name__)
translator = TranslatorService()
faq_bot = FAQBot.from_json("data/faqs.json")


@app.get("/")
def index():
    return render_template(
        "index.html",
        languages=translator.supported_languages,
        topics=faq_bot.topics,
    )


@app.post("/api/translate")
def translate():
    payload = request.get_json(silent=True) or {}
    text = (payload.get("text") or "").strip()
    source = payload.get("source") or "auto"
    target = payload.get("target") or "es"

    if not text:
        return jsonify({"error": "Please enter text to translate."}), 400

    try:
        result = translator.translate(text=text, source=source, target=target)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify(result)


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    question = (payload.get("question") or "").strip()
    topic = (payload.get("topic") or "all").strip()

    if not question:
        return jsonify({"error": "Please ask a question."}), 400

    answer = faq_bot.answer(question=question, topic=topic)
    return jsonify(answer)


if __name__ == "__main__":
    app.run(debug=True)
