from flask import Flask, request, jsonify

# Instância da aplicação (igual ao FastAPI)
app = Flask(__name__)

# Rota raiz (Health Check)
@app.route("/")
def home():
    return "<h1>Sistema de Notificações Ativo 📡</h1>"

# Endpoint que recebe o pedido do Django
@app.route("/enviar_email", methods=['POST'])
def enviar_email():
    # 1. Pega os dados enviados (JSON)
    dados = request.json
    
    # 2. Simula o envio (apenas imprime no terminal por enquanto)
    paciente = dados.get('paciente', 'Desconhecido')
    mensagem = dados.get('mensagem', 'Sem conteúdo')
    
    print(f"\n==========================================")
    print(f"📧 ENVIANDO EMAIL SIMULADO")
    print(f"PARA: {paciente}")
    print(f"CORPO: {mensagem}")
    print(f"==========================================\n")

    # 3. Responde para quem chamou (Django) que deu tudo certo
    return jsonify({"status": "sucesso", "mensagem": "Email enviado para a fila"})

# Se rodar direto pelo Python
if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=True, port=5000)