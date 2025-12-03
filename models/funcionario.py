from database import db 

class Funcionario(db.Model):
    __tablename__ = 'funcionario'   

    id_funcionario = db.Column(db.Integer, primary_key=True)
    cpf = db.Column(db.String(11))
    nome = db.Column(db.String(100))
    endereco = db.Column(db.String(255))
    telefone = db.Column(db.String(13))
    email = db.Column(db.String(100))
    cargo = db.Column(db.String(100), nullable=False)
    cultura = db.Column(db.String(50), nullable=False)
    salario = db.Column(db.Numeric(10,2), nullable=False)
    atribuicoes = db.Column(db.Text, nullable=False)
    data_cadastro = db.Column(db.DateTime)

    def __repr__(self):
        return f'<Funcionario {self.nome}>'
