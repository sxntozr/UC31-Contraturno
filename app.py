from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
@app.route('/index')
def index():
    return render_template('inicio.html')

@app.route('/cardapio')
def cardapio():
    return render_template('cardapio.html')

@app.route('/pedidos')
def pedidos():
    return render_template('pedidos.html')

@app.route('/contato')
def contato():
    return render_template('contato.html')

if __name__ == '__main__':
    app.run(debug=True)