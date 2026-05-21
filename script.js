const API_URL = "https://api-etec1.onrender.com/usuarios";

const btnBuscar = document.getElementById("btn-buscar");
const container = document.getElementById("usuarios-container");

btnBuscar.addEventListener("click", function () {
    fetch(API_URL)
        .then(function (resposta) {
            return resposta.json();
        })
        .then(function (usuarios) {
            container.innerHTML = "";

            usuarios.forEach(function (usuario) {
                const card = document.createElement("div");
                card.className = "card-usuario";

                card.innerHTML =
                    "<h2>" + usuario.nome + "</h2>" +
                    "<p><span>Email:</span> " + usuario.email + "</p>" +
                    "<p><span>Telefone:</span> " + usuario.telefone + "</p>";

                container.appendChild(card);
            });
        })
        .catch(function (erro) {
            container.innerHTML = "<p style='color:red;text-align:center;'>Erro ao buscar usuários: " + erro.message + "</p>";
        });
});
