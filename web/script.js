
const form = document.getElementById("predictionForm");
const resultDiv = document.getElementById("result");

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const passenger = {
        pclass: Number(document.getElementById("pclass").value),
        sex: document.getElementById("sex").value,
        age: Number(document.getElementById("age").value),
        sibsp: Number(document.getElementById("sibsp").value),
        parch: Number(document.getElementById("parch").value),
        fare: Number(document.getElementById("fare").value),
        embarked: document.getElementById("embarked").value
    };

    resultDiv.className = "";
    resultDiv.textContent = "Prédiction en cours...";

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(passenger)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Erreur lors de la prédiction");
        }

        resultDiv.textContent = "Résultat : " + data.result;

        resultDiv.className =
            data.prediction === 1 ? "success" : "failure";

    } catch (error) {
        resultDiv.textContent = "Erreur : " + error.message;
        resultDiv.className = "error";
    }
});
