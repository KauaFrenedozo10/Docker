async function CarregarStatus() {
    axios.get("/api/status")
        .then(response => {

            const dados = response.data;
            const servicos = document.getElementById("servicos");

            // Limpa a área antes de adicionar os serviços
            servicos.innerHTML = "";

            dados.forEach(item => {

                // Cria a div do serviço
                const div = document.createElement("div");
                div.classList.add("servico");

                // Cria o nome da aplicação
                const h3 = document.createElement("h3");
                h3.textContent = item.aplicacao;

                // Cria o status
                const span = document.createElement("span");
                span.textContent = item.status;

                // Coloca a classe de acordo com o status
                if (item.status === "online") {
                    span.classList.add("online");
                } 
                else if (item.status === "offline") {
                    span.classList.add("offline");
                } 
                else if (item.status === "Pendente") {
                    span.classList.add("manutencao");
                }

                // Coloca o título e o status dentro do card
                div.appendChild(h3);
                div.appendChild(span);

                // Coloca o card dentro da div .servicos
                servicos.appendChild(div);
            });
        })
        .catch(error => {
            console.error("Erro ao buscar API:", error);
        });
}

// Executa a função
CarregarStatus();