
function addMessage(text, type = 'bot') {
    const chatBox = document.getElementById('chat-box');
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${type}`;
    
    if (typeof text === 'string') {
        msgDiv.innerHTML = text;
    } else {
        msgDiv.appendChild(text); 
    }
    
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}


async function sendPrediction() {
    const hsnInput = document.getElementById('hsnInput').value.trim();
    const productInput = document.getElementById('productInput').value.trim();
    const loading = document.getElementById('loading');

    if (!hsnInput || !productInput) {
        addMessage("Please enter both HSN code and product name.", 'bot error');
        return;
    }

    
    addMessage(`<strong>HSN:</strong> ${hsnInput}<br><strong>Product:</strong> ${productInput}`, 'user');

   
    loading.classList.remove('hidden');

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                hsn: hsnInput,
                product: productInput
            })
        });

        const data = await response.json();

       
        loading.classList.add('hidden');

        if (response.ok && data.success !== false) {
            
            const resultHTML = `
                <div class="result-box">
                    <strong>HSN Code:</strong> ${data.hsn_code || hsnInput}<br>
                    <strong>Product:</strong> ${data.product_name || productInput}<br>
                    <strong>Domain/Category:</strong> ${data.domain || '—'}<br>
                    <strong>GST Rate:</strong> <span style="font-size:1.3em; font-weight:bold;">${data.gst_rate}%</span>
                </div>
            `;
            addMessage(resultHTML);
        } else {
          
            addMessage(data.error || "Sorry, something went wrong.", 'bot error');
        }

    } catch (err) {
        loading.classList.add('hidden');
        addMessage("Failed to connect to the server. Please try again later.", 'bot error');
        console.error(err);
    }

 
    document.getElementById('hsnInput').value = '';
    document.getElementById('productInput').value = '';
}



document.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendPrediction();
    }
});



window.onload = () => {
    addMessage("Hello! 👋<br>I can help you predict GST rates.<br>Please enter HSN code and product name.", 'bot');
};

// let gstDisplay = "—";

// if (typeof data.gst_rate === "number") {
//     gstDisplay = data.gst_rate === 0
//         ? "0% (GST Exempted)"
//         : `${data.gst_rate}%`;
// }

// const resultHTML = `
//     <div class="result-box">
//         <strong>HSN Code:</strong> ${data.hsn_code}<br>
//         <strong>Product:</strong> ${data.product_name}<br>
//         <strong>Domain/Category:</strong> ${data.domain}<br>
//         <strong>GST Rate:</strong>
//         <span style="font-size:1.3em; font-weight:bold;">
//             ${gstDisplay}
//         </span><br>
//         <small style="color:#555;">
//             📌 ${data.reason}
//         </small>
//     </div>
// `;
// addMessage(resultHTML);
