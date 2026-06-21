from flask import Flask, request
import random

app = Flask(__name__)

secret = random.randint(1, 10)
attempts = 0


@app.route("/", methods=["GET", "POST"])
def game():
    global secret, attempts
    message = ""

    if request.method == "POST":
        guess = int(request.form["guess"])
        attempts += 1

        if guess < secret:
            message = "📈 Больше"
        elif guess > secret:
            message = "📉 Меньше"
        else:
            message = f"🎉 Победа! Попыток: {attempts}"
            secret = random.randint(1, 10)
            attempts = 0

    return f"""
    <html>
    <head>
        <title>Угадай число</title>
        <style>
            body {{
                background: #1e1e1e;
                color: white;
                font-family: Arial;
                text-align: center;
                margin-top: 100px;
            }}

            input {{
                padding: 10px;
                font-size: 18px;
                border-radius: 8px;
                border: none;
            }}

            button {{
                padding: 10px 20px;
                font-size: 18px;
                margin-left: 10px;
                background: #4CAF50;
                color: white;
                border: none;
                border-radius: 8px;
                cursor: pointer;
            }}

            button:hover {{
                background: #45a049;
            }}

            .msg {{
                margin: 20px;
                font-size: 22px;
            }}
        </style>
    </head>

    <body>
        <h1>🎮 Угадай число</h1>

        <div class="msg">{message}</div>

        <form method="POST">
            <input name="guess" type="number" placeholder="1-10" />
            <button type="submit">Проверить</button>
        </form>
    </body>
    </html>
    """


if __name__ == "__main__":
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)