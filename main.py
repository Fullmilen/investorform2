from flask import Flask, render_template, request, jsonify, send_from_directory
import threading
import os

app = Flask(__name__, static_folder="static", template_folder="templates")

OBJETIVO = 2183500  # Total do projeto
CAPITAL_INICIAL = 900000  # Capital fictício por investidor

# investidores: {nome: {"saldo": float, "total_investido": float}}
investidores = {}
lock = threading.Lock()

@app.route('/')
def index():
    return render_template('index.html', objetivo=OBJETIVO, capital=CAPITAL_INICIAL)

@app.route('/investir', methods=['POST'])
def investir():
    data = request.get_json() or {}
    nome = (data.get('nome') or "").strip()
    try:
        valor = float(data.get('valor') or 0)
    except (TypeError, ValueError):
        return jsonify({'erro': 'valor inválido'}), 400

    if not nome:
        return jsonify({'erro': 'nome obrigatório'}), 400
    if valor <= 0:
        return jsonify({'erro': 'valor deve ser maior que zero'}), 400

    with lock:
        if nome not in investidores:
            investidores[nome] = {'saldo': float(CAPITAL_INICIAL), 'total_investido': 0.0}
        # checar saldo suficiente
        if valor > investidores[nome]['saldo']:
            return jsonify({'erro': 'saldo insuficiente', 'saldo': investidores[nome]['saldo']}), 400
        investidores[nome]['saldo'] -= valor
        investidores[nome]['total_investido'] += valor

    return jsonify({'ok': True, 'investidor': nome, 'valor': valor})

@app.route('/status', methods=['GET'])
def status():
    with lock:
        total_acumulado = sum(inv['total_investido'] for inv in investidores.values())
        aprovado = total_acumulado >= OBJETIVO
        # return a shallow copy to avoid accidental mutation
        inv_copy = {k: {'saldo': v['saldo'], 'total_investido': v['total_investido']} for k,v in investidores.items()}
    return jsonify({
        'total_acumulado': total_acumulado,
        'objetivo': OBJETIVO,
        'aprovado': aprovado,
        'investidores': inv_copy
    })

# Allow Railway to set PORT via environment; gunicorn will bind to $PORT so Flask's built-in run is not used in prod.
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
