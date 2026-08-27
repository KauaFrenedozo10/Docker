from flask import Flask, jsonify, render_template

# Cria a aplicação Flask.
app = Flask(__name__)

# Define a rota principal da aplicação.
@app.route("/")
def home():
    # Renderiza o arquivo templates/index.html.
    return render_template("index.html")


# Define um endpoint simples de API.
@app.route("/api/status")
def status():
    # Retorna vários dados no formato JSON.
    return jsonify([
        {
            "status": "online",
            "aplicacao": "Flask Docker App"
        },
        {
            "status": "offline",
            "aplicacao": "Back-end"
        },
        {
            "status": "Pendente",
            "aplicacao": "Front-end"
        },
        {
            "status": "online",
            "aplicacao": "Banco de dados"
        },
        {
            "status": "online",
            "aplicacao": "API"
        },
        {
            "status": "offline",
            "aplicacao": "Servidor"
        },
        {
            "status": "online",
            "aplicacao": "Docker"
        },
        {
            "status": "Pendente",
            "aplicacao": "Testes"
        },
        {
            "aplicacao" : "Servidor de Impressão",
            "status" : "Online"
        }
    ])


# Executa o servidor somente quando este arquivo é iniciado diretamente.
if __name__ == "__main__":
    # 0.0.0.0 permite que o servidor seja alcançado pela interface do container.
    # A porta 5000 será publicada no host pelo Docker.
    # debug=True é usado apenas para desenvolvimento nesta aula.
    app.run(host="0.0.0.0", port=5000, debug=True)