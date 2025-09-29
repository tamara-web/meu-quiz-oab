# PASSO 1: Importar as ferramentas necessárias do Flask
# render_template: para mostrar arquivos HTML
# request: para acessar os dados enviados pelo usuário (as respostas do quiz)
# jsonify: para criar uma resposta em formato JSON que o JavaScript entende
from flask import Flask, render_template, request, jsonify

# PASSO 2: Inicializar a aplicação Flask
# A variável 'app' será nossa aplicação web principal
app = Flask(__name__)

# PASSO 3: Criar a rota da página inicial
# @app.route('/') diz: "Quando alguém acessar o site principal (ex: http://127.0.0.1:5000), execute esta função"
@app.route('/')
def index():
    # Esta função simplesmente encontra o arquivo 'index.html' na pasta 'templates' e o exibe no navegador
    return render_template('index.html')

# PASSO 4: Criar a rota para receber e calcular o resultado do quiz
# @app.route('/resultado', methods=['POST']) diz: "Esta rota só aceita requisições do tipo POST"
# (POST é usado para enviar dados para um servidor)
@app.route('/resultado', methods=['POST'])
def calcular_resultado():
    # Pega os dados JSON que o nosso 'script.js' enviou
    answers = request.json
    
    # Inicializa um dicionário para guardar a pontuação de cada área, começando com zero
    scores = {
        "Penal": 0, "Civil": 0, "Trabalho": 0, "Tributário": 0,
        "Administrativo": 0, "Constitucional": 0, "Empresarial": 0
    }

    # Itera sobre cada resposta enviada (ex: 'q1': 'Penal')
    for question, area in answers.items():
        # Verifica se a 'area' da resposta existe no nosso dicionário de scores
        if area in scores:
            # Se existir, adiciona 1 ponto àquela área
            scores[area] += 1
    
    # Ordena os scores do maior para o menor
    sorted_scores = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    
    # Pega o nome da área com a maior pontuação (primeiro item da lista ordenada)
    primary_result = sorted_scores[0][0]
    # Pega o nome da área com a segunda maior pontuação
    secondary_result = sorted_scores[1][0]
    
    # Cria e envia uma resposta em formato JSON de volta para o JavaScript
    return jsonify({
        'resultado_primario': primary_result,
        'resultado_secundario': secondary_result
    })

# PASSO 5: Linha de comando para executar a aplicação
# Esta parte só roda quando executamos o script diretamente com 'python app.py'
if __name__ == '__main__':
    # app.run(debug=True) inicia o servidor em modo de desenvolvimento
    # debug=True faz com que o servidor reinicie sozinho quando você salva uma alteração no código
    # e mostra erros detalhados no navegador, o que é ótimo para desenvolver
    app.run(debug=True)