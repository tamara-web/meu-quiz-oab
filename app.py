from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

# --- CONFIGURAÇÃO INICIAL ---
app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# --- MODELO DO BANCO DE DADOS (ATUALIZADO) ---
class ResultadoQuiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # NOVAS COLUNAS:
    nome = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), nullable=False)
    # COLUNAS ANTIGAS:
    area_primaria = db.Column(db.String(50), nullable=False)
    area_secundaria = db.Column(db.String(50), nullable=False)


# --- ROTAS DA APLICAÇÃO ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/resultado', methods=['POST'])
def calcular_resultado():
    answers = request.json
    
    scores = {
        "Penal": 0, "Civil": 0, "Trabalho": 0, "Tributário": 0,
        "Administrativo": 0, "Constitucional": 0, "Empresarial": 0
    }

    # A lógica de cálculo do score continua a mesma
    for question, area in answers.items():
        if area in scores:
            scores[area] += 1
    
    sorted_scores = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    
    primary_result = sorted_scores[0][0]
    secondary_result = sorted_scores[1][0]
    
    # --- LÓGICA DO BANCO DE DADOS (ATUALIZADA) ---
    try:
        # Pega o nome e o e-mail que vieram do formulário
        user_name = answers.get('nome')
        user_email = answers.get('email')

        # Cria o novo objeto de resultado com as novas informações
        novo_resultado = ResultadoQuiz(
            nome=user_name,
            email=user_email,
            area_primaria=primary_result,
            area_secundaria=secondary_result
        )
        
        db.session.add(novo_resultado)
        db.session.commit()
    except Exception as e:
        # Se algo der errado ao salvar no BD, imprime o erro no terminal
        print(f"Erro ao salvar no banco de dados: {e}")
        db.session.rollback() # Desfaz a tentativa de salvamento

    return jsonify({
        'resultado_primario': primary_result,
        'resultado_secundario': secondary_result
    })

# --- COMANDO PARA INICIALIZAR O BANCO DE DADOS ---
@app.cli.command('init-db')
def init_db_command():
    """Cria/recria as tabelas do banco de dados."""
    db.drop_all() # Apaga as tabelas antigas
    db.create_all() # Cria as tabelas novas
    print('Banco de dados reinicializado com o novo schema.')

if __name__ == '__main__':
    app.run(debug=True)