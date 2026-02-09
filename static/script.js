/* static/script.js */
document.getElementById('uploadForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    // Get Elements
    const fileInput = document.getElementById('imageInput');
    const status = document.getElementById('status');
    const resultContainer = document.getElementById('resultContainer');
    const jsonResult = document.getElementById('jsonResult');
    const originalImg = document.getElementById('originalImg');
    const resultImg = document.getElementById('resultImg');

    // Validation
    if (!fileInput.files[0]) {
        status.textContent = "Please select a file first!";
        status.style.color = "red";
        return;
    }

    // Prepare UI
    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    status.textContent = "Processing image... please wait...";
    status.style.color = "#e67e22"; // Orange
    resultContainer.style.display = 'none';
    jsonResult.textContent = "";

    try {
        // Send request to Flask API
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            status.textContent = "Detection Complete!";
            status.style.color = "green";

            // Update Images with a timestamp to force browser refresh
            const timestamp = new Date().getTime();
            originalImg.src = data.original_image + "?t=" + timestamp;
            resultImg.src = data.result_image + "?t=" + timestamp;
            
            // Show formatted JSON
            jsonResult.textContent = JSON.stringify(data.predictions, null, 2);
            resultContainer.style.display = 'flex';
        } else {
            status.textContent = "Error: " + (data.error || "Unknown error");
            status.style.color = "red";
        }
    } catch (error) {
        console.error("Error:", error);
        status.textContent = "Network Error! Is the server running?";
        status.style.color = "red";
    }
});