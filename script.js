const searchInput = document.getElementById("searchInput");

const clientTable = document.getElementById("clientTable");

const newClientButton = document.getElementById("newClientButton");


searchInput.addEventListener("input", function () {

    const search = searchInput.value.toLowerCase();

    const rows = clientTable.querySelectorAll("tr");


    rows.forEach(function (row) {

        const text = row.textContent.toLowerCase();

        if (text.includes(search)) {

            row.style.display = "";

        } else {

            row.style.display = "none";

        }

    });

});


newClientButton.addEventListener("click", function () {

    alert("Aqui vamos abrir o cadastro de novo cliente.");

});