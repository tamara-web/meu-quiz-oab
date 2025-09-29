# Importa as ferramentas que já usávamos
from flask import Flask, render_template, request, jsonify
# Importa as novas ferramentas para o banco de dados
from flask_sqlalchemy import SQLAlchemy
import os # Usado para construir o caminho do arquivo do banco de dados

# --- CONFIGURAÇÃO INICIAL ---
app = Flask(__name__)

# Configuração do Banco de Dados
# Pega o caminho absoluto da pasta do projeto
basedir = os.path.abspath(os.path.dirname(__file__))
# Define o caminho para o arquivo do banco de dados (será 'database.db' dentro da pasta do projeto)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # Desativa notificações desnecessárias

# Inicializa a extensão do banco de dados
db = SQLAlchemy(app)


# --- MODELO DO BANCO DE DADOS ---
# Aqui definimos a "tabela" onde guardaremos os resultados.
# Pense nisso como as colunas de uma planilha do Excel.
class ResultadoQuiz(db.Model):
    id = db.Column(db.Integer, primary_key=True) # Um ID único para cada resultado
    area_primaria = db.Column(db.String(50), nullable=False)
    area_secundaria = db.Column(db.String(50), nullable=False)
    # Podemos adicionar mais colunas no futuro, como o nome do usuário, a data, etc.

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

    for question, area in answers.items():
        if area in scores:
            scores[area] += 1

    sorted_scores = sorted(scores.items(), key=lambda item: item[1], reverse=True)

    primary_result = sorted_scores[0][0]
    secondary_result = sorted_scores[1][0]

    # --- LÓGICA DO BANCO DE DADOS ---
    # 1. Cria um novo objeto 'ResultadoQuiz' com os dados calculados
    novo_resultado = ResultadoQuiz(
        area_primaria=primary_result,
        area_secundaria=secondary_result
    )

    # 2. Adiciona o novo resultado à "sessão" do banco de dados (uma área de preparação)
    db.session.add(novo_resultado)

    # 3. "Commita" a sessão, salvando permanentemente os dados no arquivo do banco de dados
    db.session.commit()
    # --- FIM DA LÓGICA DO BANCO DE DADOS ---

    return jsonify({
        'resultado_primario': primary_result,
        'resultado_secundaria': secondary_result
    })

# --- COMANDO PARA INICIALIZAR O BANCO DE DADOS ---
# Esta parte não é uma rota, mas um comando de terminal que vamos usar uma única vez.
@app.cli.command('init-db')
def init_db_command():
    """Cria as tabelas do banco de dados."""
    db.create_all()
    print('Banco de dados inicializado.')

if __name__ == '__main__':
    app.run(debug=True)