from flask import Flask
import os

app = Flask(__name__)

# 🐾 Головна сторінка
@app.route("/")
def home():
    return """
    <h1>🐾 Pet Market</h1>
    <p>Магазин прикрас для тварин працює ✅</p>

    <h2>Товари:</h2>
    <ul>
        <li>💎 VIP нашийник — 799 грн</li>
        <li>🐾 Золотий жетон — 299 грн</li>
        <li>🎀 Бантик для кота — 199 грн</li>
        <li>✨ Нашийник зі стразами — 449 грн</li>
    </ul>
    """

# 🌐 ОБОВʼЯЗКОВО для Render
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
