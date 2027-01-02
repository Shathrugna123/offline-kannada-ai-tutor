const questionForm = document.getElementById("question-form");

questionForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const studentId = document.getElementById("student-id").value;
    const question = document.getElementById("question").value;
    const csrfToken = document.querySelector(
        "[name=csrfmiddlewaretoken]"
    ).value;

    const askButton = document.getElementById("ask-button");
    const answerSection = document.getElementById("answer-section");
    const answerElement = document.getElementById("answer");
    const sourcesElement = document.getElementById("sources");
    const errorElement = document.getElementById("error-message");

    askButton.disabled = true;
    askButton.textContent = "Thinking...";

    answerSection.style.display = "none";
    errorElement.textContent = "";
    sourcesElement.innerHTML = "";

    try {

        const response = await fetch("/api/ask/", {

            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": csrfToken
            },

            body: JSON.stringify({
                student_id: Number(studentId),
                question: question
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || data.detail || JSON.stringify(data));
        }

        answerElement.textContent = data.answer;

        data.sources.forEach(function (source) {

            const listItem = document.createElement("li");

            listItem.textContent = "Page: " + source.page;

            if (source.chapter) {
                listItem.textContent += " | Chapter: " + source.chapter;
            }

            sourcesElement.appendChild(listItem);

        });

        answerSection.style.display = "block";

    } catch (error) {

        errorElement.textContent = "Error: " + error.message;

    } finally {

        askButton.disabled = false;
        askButton.textContent = "Ask Tutor";

    }

});
