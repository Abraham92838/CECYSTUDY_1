from flask import Flask, render_template
import os

app = Flask(__name__)

# --- RUTA PRINCIPAL ---
@app.route('/')
def home():
    return render_template('index1.html')

@app.route('/inglihs2')
def inglihs2():
    return render_template('inglihs2.html')

@app.route('/tac-matematicas')
def tac_matematicas():
    return render_template('tac_matematicas.html')

@app.route('/tecnicas')
def tecnicas():
    return render_template('tecnicas.html')

@app.route('/Ingles_principal')
def ingles_principal():
    return render_template('Ingles_principal.html')

@app.route('/mate')
def mate():
    return render_template('mate.html')

@app.route('/index(1)')
def tecnicas2():
    return render_template('index(1).html')

@app.route('/huma')
def huma():
    return render_template('huma.html')

@app.route('/ingles')
def ingles():
    return render_template('ingles.html')

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)