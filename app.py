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
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Угадай число</title>

<style>
body {{
    margin: 0;
    font-family: Arial;
    background: #1e1e1e;
    color: white;
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
}}

.container {{
    text-align: center;
    width: 90%;
    max-width: 400px;
}}

h1 {{
    font-size: 28px;
}}

input {{
    width: 100%;
    padding: 15px;
    font-size: 18px;
    border-radius: 10px;
    border: none;
    margin-top: 10px;
}}

button {{
    width: 100%;
    padding: 15px;
    font-size: 18px;
    margin-top: 10px;
    background: #4CAF50;
    color: white;
    border: none;
    border-radius: 10px;
}}

button:active {{
    transform: scale(0.98);
}}

.msg {{
    margin-top: 20px;
    font-size: 20px;
    min-height: 30px;
}}
</style>

</head>

<body>

<div class="container">

<h1>🎮 Угадай число</h1>

<div class="msg">{message}</div>

<form method="POST">
    <input name="guess" type="number" placeholder="Введите число" required>
    <button type="submit">Проверить</button>
</form>

</div>

</body>
</html>
"""


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)