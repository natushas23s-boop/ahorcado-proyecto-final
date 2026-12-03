from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Categorías de palabras
CATEGORIAS = {
    "animales": ["ELEFANTE", "JIRAFA", "TIGRE", "LEON", "PINGUINO", "DELFIN", "CANGURO", "COCODRILO", "MARIPOSA", "COLIBRI"],
    "frutas": ["MANZANA", "BANANO", "FRESA", "NARANJA", "MANGO", "UVA", "PINA", "SANDIA", "PAPAYA", "MORA"],
    "paises": ["COLOMBIA", "BRASIL", "ARGENTINA", "CHILE", "PERU", "MEXICO", "ESPANA", "FRANCIA", "ITALIA", "JAPON"],
    "tecnologia": ["PYTHON", "JAVA", "GOLANG", "INTERNET", "COMPUTADOR", "ALGORITMO", "PROGRAMA", "SERVIDOR", "BASEDATOS", "INTELIGENCIA"]
}

# Estado del juego (en memoria - para varios jugadores se usaría sesiones)
juego = {
    "palabra": "",
    "letras_correctas": set(),
    "letras_erradas": set(),
    "intentos": 6,
    "categoria": ""
}

def nueva_palabra(categoria):
    palabras = CATEGORIAS.get(categoria, CATEGORIAS["animales"])
    return random.choice(palabras)

def obtener_palabra_oculta():
    return " ".join(c if c in juego["letras_correctas"] else "_" for c in juego["palabra"])

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/nueva", methods=["POST"])
def nueva_partida():
    data = request.json
    categoria = data.get("categoria", "animales")
    
    juego["palabra"] = nueva_palabra(categoria)
    juego["letras_correctas"] = set()
    juego["letras_erradas"] = set()
    juego["intentos"] = 6
    juego["categoria"] = categoria
    
    return jsonify({
        "palabra": obtener_palabra_oculta(),
        "intentos": 6,
        "erradas": "",
        "ganado": False,
        "perdido": False
    })

@app.route("/adivinar", methods=["POST"])
def adivinar():
    data = request.json
    letra = data.get("letra", "").upper()
    
    if not letra or len(letra) != 1:
        return jsonify({"error": "Letra inválida"}), 400
    
    if letra in juego["letras_correctas"] or letra in juego["letras_erradas"]:
        return jsonify({"mensaje": "Ya usaste esa letra"})
    
    if letra in juego["palabra"]:
        juego["letras_correctas"].add(letra)
        resultado = "correcta"
    else:
        juego["letras_erradas"].add(letra)
        juego["intentos"] -= 1
        resultado = "incorrecta"
    
    ganado = all(c in juego["letras_correctas"] for c in juego["palabra"])
    perdido = juego["intentos"] <= 0
    
    return jsonify({
        "palabra": obtener_palabra_oculta(),
        "intentos": juego["intentos"],
        "erradas": ",".join(sorted(juego["letras_erradas"])),
        "ganado": ganado,
        "perdido": perdido,
        "resultado": resultado,
        "palabra_completa": juego["palabra"] if (ganado or perdido) else ""
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
