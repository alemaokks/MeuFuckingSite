from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def calculadora():
    resultado = ""

    if "numero1" in request.args:
        numero1 = float(request.args.get("numero1"))
        numero2 = float(request.args.get("numero2"))
        operacao = request.args.get("operacao")

        if operacao == "+":
            resultado = numero1 + numero2

        elif operacao == "-":
            resultado = numero1 - numero2

        elif operacao == "*":
            resultado = numero1 * numero2

        elif operacao == "/":
            if numero2 == 0:
                resultado = "Erro: divisão por zero."
            else:
                resultado = numero1 / numero2

        elif operacao == "**":
            resultado = numero1 ** numero2

        elif operacao == "%":
            if numero2 == 0:
                resultado = "Erro: divisão por zero."
            else:
                resultado = numero1 % numero2

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Calculadora em Python putiferos</title>
        <style>
            body {{
                font-family: Arial;
                background: #202020;
                color: white;
                text-align: center;
                margin-top: 100px;
            }}

            input, select, button {{
                padding:10px;
                margin:5px;
                font-size:18px;
            }}

            .caixa {{
                background:#333;
                width:400px;
                margin:auto;
                padding:30px;
                border-radius:10px;
            }}
        </style>
    </head>

    <body>

        <div class="caixa">

        <h1>Calculadora em Python putiferos</h1>

        <form>

            <input type="number" step="any" name="numero1" placeholder="Primeiro número" required>

            <select name="operacao">
                <option value="+">+</option>
                <option value="-">-</option>
                <option value="*">*</option>
                <option value="/">/</option>
                <option value="**">**</option>
                <option value="%">%</option>
            </select>

            <input type="number" step="any" name="numero2" placeholder="Segundo número" required>

            <br><br>

            <button type="submit">Calcular</button>

        </form>

        <h2>Resultado: {resultado}</h2>

        </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
