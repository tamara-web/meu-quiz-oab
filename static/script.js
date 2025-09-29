document.addEventListener('DOMContentLoaded', function() {

    // Pega o elemento do formulário no HTML pelo seu ID 'quiz-form'.
    const quizForm = document.getElementById('quiz-form');
    
    // Pega o container do resultado pelo seu ID para podermos alterá-lo depois.
    const resultContainer = document.getElementById('result-container');
    const resultText = document.getElementById('result-text');

    // Adiciona um "ouvinte" para o evento de 'submit' (envio) do formulário.
    // Quando o botão "Ver Meu Resultado" (que é do tipo "submit") for clicado, a função abaixo será executada.
    quizForm.addEventListener('submit', function(event) {
        
        // 1. Impede o comportamento padrão do formulário, que é recarregar a página.
        event.preventDefault();
        console.log("Formulário enviado, iniciando processo...");

        // 2. Coleta todos os dados do formulário de uma vez.
        const formData = new FormData(quizForm);
        // Converte os dados coletados em um objeto simples de JavaScript (ex: {q1: 'Penal', q2: 'Civil', ...}).
        const answers = Object.fromEntries(formData.entries());
        console.log("Respostas coletadas:", answers);

        // 3. Envia os dados para o servidor Python usando a API Fetch.
        // O '/resultado' é o endpoint que criamos no nosso app.py.
        fetch('/resultado', {
            method: 'POST', // O método tem que ser POST, como definido no @app.route do Flask.
            headers: {
                // Avisa o servidor que estamos enviando dados no formato JSON.
                'Content-Type': 'application/json'
            },
            // Converte nosso objeto de respostas em uma string de texto JSON.
            body: JSON.stringify(answers)
        })
        // 4. Depois que o fetch termina, ele recebe uma resposta do servidor.
        // A linha abaixo converte a resposta (que está em texto) de volta para um objeto JSON.
        .then(response => {
            // Se a resposta do servidor não for "OK" (ex: erro 500), lança um erro para o bloco .catch
            if (!response.ok) {
                throw new Error('Erro na resposta do servidor. Status: ' + response.status);
            }
            console.log("Resposta recebida do servidor, processando...");
            return response.json();
        })
        // 5. "data" agora é o objeto JSON que o Python enviou (ex: {resultado_primario: 'Penal', ...}).
        .then(data => {
            console.log("Dados recebidos:", data);
            
            // Monta a frase do resultado usando os dados recebidos.
            const resultadoFinal = `Sua área de maior afinidade é <strong>${data.resultado_primario}</strong>. Você também demonstrou uma forte inclinação para <strong>${data.resultado_secundario}</strong>.`;
            
            // Coloca a frase no parágrafo de resultado e remove a classe 'hidden' para exibi-lo.
            resultText.innerHTML = resultadoFinal;
            resultContainer.classList.remove('hidden');
        })
        // 6. Bloco 'catch' para capturar qualquer erro que aconteça durante o processo de 'fetch'.
        // (Ex: servidor offline, erro de rede, etc.)
        .catch(error => {
            console.error("Houve um erro na comunicação com o servidor:", error);
            resultText.innerHTML = "Ocorreu um erro ao tentar obter o resultado. Verifique o console para mais detalhes.";
            resultContainer.classList.remove('hidden');
        });
    });
});