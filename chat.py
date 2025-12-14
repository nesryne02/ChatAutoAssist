from flask import Flask, request, jsonify, render_template_string
import unicodedata

app = Flask(__name__)

# =========================
# Normalisation du texte
# =========================
def normalize(text):
    text = text.lower()
    return ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    )

# =========================
# Base de diagnostic
# =========================
DIAGNOSTICS = {
    "demarre pas": "🔋 La voiture ne démarre pas : vérifiez la batterie, le démarreur ou les bougies.",
    "batterie": "🔌 Batterie faible ou déchargée. Essayez un rechargement.",
    "frein": "🛑 Vérifiez les plaquettes et le niveau du liquide de frein.",
    "bruit": "🔊 Bruit anormal : possible problème mécanique ou manque d’huile.",
    "fumee": "💨 Fumée détectée : problème d’injection ou de combustion.",
    "surchauffe": "🌡️ Surchauffe moteur : vérifiez le radiateur et le liquide de refroidissement."
}

# =========================
# Interface HTML colorée
# =========================
HTML_PAGE = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta cpython chat.py
harset="UTF-8">
<title>ChatAutoAssist</title>

<style>
body {
    font-family: 'Segoe UI', Arial;
    background: linear-gradient(120deg, #667eea, #764ba2);
    height: 100vh;
    margin: 0;
    display: flex;
    justify-content: center;
    align-items: center;
}

.chat-container {
    width: 430px;
    background: #ffffff;
    border-radius: 18px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.25);
    overflow: hidden;
    display: flex;
    flex-direction: column;
}

.chat-header {
    background: linear-gradient(90deg, #ff512f, #dd2476);
    color: white;
    padding: 15px;
    text-align: center;
    font-size: 18px;
    font-weight: bold;
}

.chat-body {
    flex: 1;
    padding: 15px;
    overflow-y: auto;
    background: #f7f8fc;
}

.message {
    margin-bottom: 10px;
    padding: 10px 14px;
    border-radius: 12px;
    max-width: 80%;
    font-size: 14px;
}

.user {
    background: #4facfe;
    color: white;
    margin-left: auto;
    text-align: right;
}

.bot {
    background: #e0e0e0;
    color: #333;
}

.chat-footer {
    display: flex;
    padding: 10px;
    background: #ffffff;
    border-top: 1px solid #ddd;
}

.chat-footer input {
    flex: 1;
    padding: 10px;
    border-radius: 20px;
    border: 1px solid #ccc;
    outline: none;
}

.chat-footer button {
    margin-left: 8px;
    background: #ff512f;
    border: none;
    color: white;
    padding: 10px 18px;
    border-radius: 20px;
    cursor: pointer;
    font-weight: bold;
}

.chat-footer button:hover {
    background: #dd2476;
}
</style>
</head>

<body>

<div class="chat-container">
    <div class="chat-header">
        🚗 ChatAutoAssist – Diagnostic Automobile
    </div>

    <div class="chat-body" id="chat"></div>

    <div class="chat-footer">
        <input id="msg" placeholder="Décrivez votre problème...">
        <button onclick="sendMessage()">Envoyer</button>
    </div>
</div>

<script>
function sendMessage() {
    let msgInput = document.getElementById("msg");
    let msg = msgInput.value.trim();
    if(msg === "") return;

    let chat = document.getElementById("chat");

    chat.innerHTML += "<div class='message user'>" + msg + "</div>";
    msgInput.value = "";

    fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: msg})
    })
    .then(res => res.json())
    .then(data => {
        chat.innerHTML += "<div class='message bot'>" + data.response + "</div>";
        chat.scrollTop = chat.scrollHeight;
    });
}
</script>

</body>
</html>
"""

# =========================
# Routes Flask
# =========================
@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

@app.route("/chat", methods=["POST"])
def chat():
    user_message = normalize(request.json["message"])

    for key in DIAGNOSTICS:
        if key in user_message:
            return jsonify({"response": DIAGNOSTICS[key]})

    return jsonify({
        "response": "❓ Pouvez-vous préciser le symptôme (batterie, frein, bruit, fumée, surchauffe) ?"
    })

# =========================
# Lancement de l'app
# =========================
if __name__ == "__main__":
    app.run(debug=True)

