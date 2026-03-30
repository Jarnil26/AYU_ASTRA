document.addEventListener('DOMContentLoaded', () => {
    const chatViewport = document.getElementById('chatViewport');
    const userInput = document.getElementById('userInput');
    const sendBtn = document.getElementById('sendBtn');
    const remedyList = document.getElementById('remedyList');

    function addMessage(text, role) {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message', role);
        
        const bubble = document.createElement('div');
        bubble.classList.add('bubble');
        // Convert \n to <br> for proper rendering
        bubble.innerHTML = text.replace(/\n/g, '<br>');
        
        messageDiv.appendChild(bubble);
        chatViewport.appendChild(messageDiv);
        
        // Auto-scroll to bottom
        chatViewport.scrollTop = chatViewport.scrollHeight;
    }

    function updateRemedies(responseText) {
        // Simple regex to extract Ayurvedic Remedies and Diet
        const remediesMatch = responseText.match(/Ayurvedic Remedies.*?:\n([\s\S]*?)(?=\n🥗|$)/);
        const dietMatch = responseText.match(/Diet & Lifestyle.*?:\n([\s\S]*?)(?=\n📋|$)/);

        let html = '';

        if (remediesMatch) {
            const remedies = remediesMatch[1].trim().split('\n').map(r => r.replace(/^- /, '').trim());
            remedies.forEach(r => {
                if (r) {
                    html += `
                        <div class="remedy-card">
                            <h4>🌿 Herbal Remedy</h4>
                            <p>${r}</p>
                        </div>
                    `;
                }
            });
        }

        if (dietMatch) {
            const diets = dietMatch[1].trim().split('\n').map(d => d.replace(/^- /, '').trim());
            diets.forEach(d => {
                if (d) {
                    html += `
                        <div class="remedy-card" style="border-left: 3px solid var(--secondary);">
                            <h4>🥗 Healing Diet</h4>
                            <p>${d}</p>
                        </div>
                    `;
                }
            });
        }

        if (html) {
            remedyList.innerHTML = html;
        } else {
            remedyList.innerHTML = `
                <div class="remedy-card">
                    <h4>Clinical Analysis</h4>
                    <p>Consult the diagnostic report in the chat for detailed findings.</p>
                </div>
            `;
        }
    }

    async function handleSend() {
        const query = userInput.value.trim();
        if (!query) return;

        // Add user message to UI
        addMessage(query, 'user');
        userInput.value = '';

        // Add loading indicator
        const loadingMsg = document.createElement('div');
        loadingMsg.classList.add('message', 'assistant', 'loading');
        loadingMsg.innerHTML = '<div class="bubble"><em>Extracting Ayurvedic wisdom...</em></div>';
        chatViewport.appendChild(loadingMsg);
        chatViewport.scrollTop = chatViewport.scrollHeight;

        try {
            const response = await fetch('/diagnose', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ query }),
            });

            if (!response.ok) throw new Error('Astra Engine timeout');

            const data = await response.json();
            
            // Remove loading indicator
            chatViewport.removeChild(loadingMsg);

            // Add assistant response
            addMessage(data.response, 'assistant');

            // Update the Right Panel
            updateRemedies(data.response);
        } catch (error) {
            console.error('Error:', error);
            chatViewport.removeChild(loadingMsg);
            addMessage("I'm sorry, I encountered a clinical error. Please refresh your browser or try again.", 'assistant');
        }
    }

    // Event Listeners
    sendBtn.addEventListener('click', handleSend);
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleSend();
    });

    // Logo click to reset
    document.querySelector('.logo').addEventListener('click', () => {
        location.reload();
    });

    userInput.focus();
});
