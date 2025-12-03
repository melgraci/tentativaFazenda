from flask import Flask, redirect, render_template, request, url_for
from routes.estoque import estoque_route
from routes.funcionarios import funcionario_route
from routes.maquinarios import maquinario_route
from database.connection import db
from models.dono import Dono

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:1234@localhost/fazendinha'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


app.register_blueprint(estoque_route, url_prefix='/estoque')
app.register_blueprint(funcionario_route, url_prefix='/funcionarios')
app.register_blueprint(maquinario_route, url_prefix='/maquinarios')

#ajuste das rotas 
@app.route('/')
def index():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form['username']
        senha = request.form['password']

        dono = Dono.query.filter_by(username=usuario).first()

        if dono and dono.senha == senha:
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', erro="Usuário ou senha incorretos!")

    return render_template('login.html')


@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


if __name__ == '__main__':
    app.run(debug=True)
