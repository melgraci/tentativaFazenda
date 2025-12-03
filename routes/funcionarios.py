from flask import Blueprint, render_template, request, redirect, url_for
from database.connection import db
from models.funcionario import Funcionario

funcionario_route = Blueprint('funcionarios', __name__)


@funcionario_route.route('/dashboard')
def lista_funcionarios():
    funcionarios = Funcionario.query.all()
    return render_template('funcionario.html', funcionarios=funcionarios)



@funcionario_route.route('/novo', methods=['POST'])
def inserir_funcionario():
    novo = Funcionario(
        nome=request.form['nome'],
        cargo=request.form['cargo'],
        cultura=request.form['cultura'],
        salario=float(request.form['salario']),
        atribuicoes=request.form['atribuicoes']
    )

    db.session.add(novo)
    db.session.commit()

    return redirect(url_for('funcionarios.lista_funcionarios'))



@funcionario_route.route('/new')
def form_funcionario():
    return render_template('funcionario.html')



@funcionario_route.route('/<int:funcionario_id>')
def detalhe_funcionario(funcionario_id):
    funcionario = Funcionario.query.get_or_404(funcionario_id)
    return render_template('funcionario.html', funcionario=funcionario)



@funcionario_route.route('/<int:funcionario_id>/edit')
def edit_funcionario(funcionario_id):
    funcionario = Funcionario.query.get_or_404(funcionario_id)
    return render_template('form_edit_funcionario.html', funcionario=funcionario)


@funcionario_route.route('/<int:funcionario_id>/update', methods=['POST'])
def atualizar_funcionario(funcionario_id):
    funcionario = Funcionario.query.get_or_404(funcionario_id)

    funcionario.nome = request.form['nome']
    funcionario.cargo = request.form['cargo']
    funcionario.cultura = request.form['cultura']
    funcionario.salario = float(request.form['salario'])
    funcionario.atribuicoes = request.form['atribuicoes']

    db.session.commit()

    return redirect(url_for('funcionarios.lista_funcionarios'))



@funcionario_route.route('/<int:funcionario_id>/delete', methods=['POST'])
def deletar_funcionario(funcionario_id):
    funcionario = Funcionario.query.get_or_404(funcionario_id)

    db.session.delete(funcionario)
    db.session.commit()

    return redirect(url_for('funcionarios.lista_funcionarios'))
