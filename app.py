from flask import Flask, render_template, Response, request
from ollama import chat

app = Flask(__name__)
# NB DO NOT DELETE!!
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_prompt = request.form.get('prompt', '')

    def generate():
        stream = chat(
            model="gemma3:1b",
            messages=[{"role": "user", "content": f"{user_prompt}\n\nFormat the answer in Markdown only. Do not say anything else."}],
            stream=True,
        )

        for chunk in stream:
            if "message" in chunk and "content" in chunk["message"]:
                yield chunk["message"]["content"]

    return Response(generate(), mimetype='text/plain')


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

