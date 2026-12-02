from flask import Flask, render_template

app = Flask(__name__)

# ---  ESTA ES LA RUTA PRINCIPAL / ACTUALES ---

@app.route('/')
def home():
    # SE CAMBIARON LOS MOMBRSS DE LAS DIRECCIONES DE CADA INDEX 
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
def HUMA3():
    return render_template('huma.html')

@app.route('/ingles')
def ingles():
    return render_template('ingles.html')

if __name__ == '__main__':
    # 'debug=True' recarga el servidor automáticamente al hacer cambios
    app.run(debug=True)