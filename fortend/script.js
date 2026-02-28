async function generateEmail() {
    const subject = document.getElementById("subject").value;
    const resultBox = document.getElementById("result");

    if (!subject) {
        alert("Please enter a subject");
        return;
    }

    resultBox.value = "Generating email...";

    try {
        const response = await fetch("http://localhost:8000/generate-email", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ subject: subject })
        });

        const data = await response.json();

        resultBox.value = data.email || JSON.stringify(data);
    } catch (error) {
        resultBox.value = "Error generating email.";
        console.error(error);
    }
}

function copyEmail() {
    const textArea = document.getElementById("result");
    textArea.select();
    document.execCommand("copy");
    alert("Email copied!");
}