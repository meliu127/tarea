from flask import Flask, request, jsonify

app = Flask(__name__)

# --- EJERCICIO 1: Conversor de Temperatura ---
@app.route('/convertir', methods=['GET'])
def convertir_temperatura():
    valor_raw = request.args.get('valor')
    escala = request.args.get('escala', '').upper()

    try:
        valor = float(valor_raw)
    except (TypeError, ValueError):
        return jsonify({"error": "El valor debe ser numérico"}), 400

    if escala == 'C':
        resultado = (valor * 9/5) + 32
        destino = 'F'
    elif escala == 'F':
        resultado = (valor - 32) * 5/9
        destino = 'C'
    else:
        return jsonify({"error": "Escala no válida. Use 'C' o 'F'"}), 400

    return jsonify({
        "valor_original": valor,
        "escala_origen": escala,
        "resultado": round(resultado, 2),
        "escala_convertida": destino
    })

# --- EJERCICIO 2: Simulador de Préstamo ---
@app.route('/prestamo', methods=['GET'])
def calcular_prestamo():
    try:
        monto = float(request.args.get('monto'))
        tasa = float(request.args.get('tasa'))
        anos = float(request.args.get('anos'))
        
        interes = monto * tasa * anos
        total = monto + interes
        
        return jsonify({
            "monto_inicial": monto,
            "interes_generado": interes,
            "total_a_pagar": total
        })
    except (TypeError, ValueError):
        return jsonify({"error": "Todos los parámetros deben ser numéricos"}), 400

# --- EJERCICIO 3: Promedio Académico ---
@app.route('/promedio', methods=['GET'])
def calcular_promedio():
    try:
        n1 = float(request.args.get('nota1'))
        n2 = float(request.args.get('nota2'))
        n3 = float(request.args.get('nota3'))
        
        promedio = (n1 + n2 + n3) / 3
        estado = "Aprobado" if promedio >= 65 else "Reprobado"
        
        return jsonify({
            "notas": [n1, n2, n3],
            "promedio": round(promedio, 2),
            "estado": estado
        })
    except (TypeError, ValueError):
        return jsonify({"error": "Las notas deben ser números"}), 400

# --- EJERCICIO 4: Clasificador de Edad ---
@app.route('/clasificar', methods=['GET'])
def clasificar_edad():
    try:
        edad = int(request.args.get('edad'))
        if edad < 0: raise ValueError
        
        if edad < 18:
            cat = "Menor de edad"
        elif edad < 65:
            cat = "Adulto"
        else:
            cat = "Adulto mayor"
            
        return jsonify({"edad": edad, "categoria": cat})
    except (TypeError, ValueError):
        return jsonify({"error": "La edad debe ser un número entero positivo"}), 400

# --- EJERCICIO 5: Contador de Palabras (POST) ---
@app.route('/analizar', methods=['POST'])
def analizar_texto():
    data = request.get_json()
    texto = data.get('texto', '')
    
    if not texto.strip():
        return jsonify({"error": "El texto está vacío"}), 400
    
    palabras = len(texto.split())
    caracteres = len(texto)
    
    return jsonify({
        "cantidad_palabras": palabras,
        "cantidad_caracteres": caracteres
    })

if __name__ == '__main__':
    app.run(debug=True)