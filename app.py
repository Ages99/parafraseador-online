from flask import Flask, render_template_string, request
from sinonimos_grande import SINONIMOS
import re
import random

app = Flask(__name__)

def parafrasear_texto(texto):
    tokens = re.findall(r'\w+|[^\w\s]', texto, re.UNICODE)
    nuevo_texto = []
    for token in tokens:
        clave = token.lower()
        if clave in SINONIMOS and SINONIMOS[clave]:
            nuevo_texto.append(random.choice(SINONIMOS[clave]))
        else:
            nuevo_texto.append(token)
    return " ".join(nuevo_texto).replace(" ,", ",").replace(" .", ".")

HTML = """
<!doctype html>
<title>Parafraseador Online</title>
<h1>Parafraseador Online</h1>
<form method="post">
  <textarea name="texto" rows="5" cols="50" placeholder="Escribe tu texto aquí..."></textarea><br><br>
  <button type="submit">Parafrasear</button>
</form>
<h2>Resultado:</h2>
<p>{{ resultado }}</p>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = ""
    if request.method == "POST":
        texto = request.form.get("texto", "")
        resultado = parafrasear_texto(texto)
    return render_template_string(HTML, resultado=resultado)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
