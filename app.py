from flask import Flask, render_template, request
from openai import OpenAI

app = Flask(__name__)


client = OpenAI(api_key="SUA_CHAVE_NOVA_AQUI")

@app.route("/", methods=["GET", "POST"])
def index():
    resposta = ""

    if request.method == "POST":
        mensagem = request.form["mensagem"]

        chat = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Você é um atendente virtual educado de uma loja."},
                {"role": "user", "content": mensagem}
            ]
        )

        resposta = chat.choices[0].message.content

    return render_template("index.html", resposta=resposta)

if __name__ == "__main__":
    app.run(debug=True)
