from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Estructuras globales
cola = []
entregados = []
no_recibidos = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/pedir', methods=['POST'])
def pedir():
    global cola
    datos = request.json
    cola.append(datos)
    # Ordenar por prioridad (1 es más importante)
    cola.sort(key=lambda x: int(x['prioridad']))
    print(f"DEBUG: Nuevo pedido de {datos['nombre']}. Cola actual: {len(cola)}")
    return jsonify({"status": "ok"})

@app.route('/api/cajero_data')
def cajero_data():
    return jsonify({
        "cola": cola,
        "entregados": entregados,
        "no_recibidos": no_recibidos
    })

@app.route('/api/procesar', methods=['POST'])
def procesar():
    global cola, entregados, no_recibidos
    datos = request.json
    idx = datos.get('index')
    ok = datos.get('ok')

    if 0 <= idx < len(cola):
        pedido = cola.pop(idx)
        if ok:
            entregados.append(pedido)
        else:
            no_recibidos.append(pedido)
        return jsonify({"status": "ok"})
    return jsonify({"status": "error"}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)