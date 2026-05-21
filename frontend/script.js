const btnBuscar = document.getElementById("btnBuscar");
const divUsuarios = document.getElementById("usuarios");

const API_URL = "https://api-etec1.onrender.com/usuarios";

btnBuscar.addEventListener("click", function () {
    fetch(API_URL)
        .then(function (resposta) {
            return resposta.json();
        })
        .then(function (dados) {
            divUsuarios.innerHTML = "";

            dados.forEach(function (usuario) {
                const card = document.createElement("div");
                card.className = "usuario-card";

                const nome = document.createElement("h2");
                nome.textContent = usuario.nome;

                const email = document.createElement("p");
                email.textContent = "Email: " + usuario.email;

                const telefone = document.createElement("p");
                telefone.textContent = "Telefone: " + usuario.telefone;

                card.appendChild(nome);
                card.appendChild(email);
                card.appendChild(telefone);

                divUsuarios.appendChild(card);
            });
        })
        .catch(function (erro) {
            divUsuarios.innerHTML = "<p style='color: red;'>Erro ao buscar usuários: " + erro.message + "</p>";
        });
});
