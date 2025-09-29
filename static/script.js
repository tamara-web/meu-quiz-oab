document.addEventListener('DOMContentLoaded', function() {

    // --- PEGANDO OS ELEMENTOS DO HTML ---
    const quizForm = document.getElementById('quiz-form');
    const dataSection = document.getElementById('data-section');
    const quizSection = document.getElementById('quiz-section');
    const startQuizBtn = document.getElementById('start-quiz-btn');
    
    const resultContainer = document.getElementById('result-container');
    const resultText = document.getElementById('result-text');

    // --- LÓGICA DO BOTÃO "INICIAR QUIZ" ---
    startQuizBtn.addEventListener('click', function() {
        // ESPIÃO 1: Verifica se o clique no botão foi detectado.
        console.log("Botão Iniciar Quiz clicado!");

        const nomeInput = document.getElementById('nome');
        const emailInput = document.getElementById('email');
        const consentCheckbox = document.getElementById('lgpd_consent');

        if (nomeInput.value.trim() === '' || emailInput.value.trim() === '') {
            alert('Por favor, preencha seu nome e e-mail para continuar.');
            return;
        }
        if (!consentCheckbox.checked) {
            alert('Você precisa concordar com os termos de uso para iniciar o quiz.');
            return;
        }

        // ESPIÃO 2: Verifica se a validação foi bem-sucedida.
        console.log("Validação OK. Escondendo dados e mostrando o quiz...");

        dataSection.classList.add('hidden');
        quizSection.classList.remove('hidden');

        // ESPIÃO 3: Verifica se o comando para mostrar o quiz foi executado.
        console.log("Comandos para trocar de tela foram executados.");
    });


    // --- LÓGICA DO BOTÃO FINAL "VER MEU RESULTADO" ---
    quizForm.addEventListener('submit', function(event) {
        
        event.preventDefault();
        console.log("Formulário final enviado, iniciando processo...");

        const formData = new FormData(quizForm);
        const answers = Object.fromEntries(formData.entries());
        console.log("Respostas coletadas:", answers);

        fetch('/resultado', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(answers)
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Erro na resposta do servidor. Status: ' + response.status);
            }
            return response.json();
        })
        .then(data => {
            const resultadoFinal = `Sua área de maior afinidade é <strong>${data.resultado_primario}</strong>. Você também demonstrou uma forte inclinação para <strong>${data.resultado_secundario}</strong>.`;
            resultText.innerHTML = resultadoFinal;
            resultContainer.classList.remove('hidden');
        })
        .catch(error => {
            console.error("Houve um erro na comunicação com o servidor:", error);
            resultText.innerHTML = "Ocorreu um erro ao tentar obter o resultado. Verifique o console para mais detalhes.";
            resultContainer.classList.remove('hidden');
        });
    });
});