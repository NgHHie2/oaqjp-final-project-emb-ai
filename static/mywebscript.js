async function RunSentimentAnalysis() {
    const text = document.getElementById("textToAnalyze").value;
    const output = document.getElementById("system_response");
    const query = new URLSearchParams({ textToAnalyze: text });
    output.textContent = "Analyzing…";
    try {
        const response = await fetch("/emotionDetector?" + query);
        output.textContent = await response.text();
    } catch {
        output.textContent = "Unable to reach the server. Please try again.";
    }
}

