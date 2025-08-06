function sendMessage() {
    const input = document.getElementById('user-input');
    const message = input.value.trim();
    
    if (message === '') return;
    
    // Add user message to chat
    addMessage(message, 'user');
    input.value = '';
    
    // Send message to server
    fetch('/get_response', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        addMessage(data.response, 'bot');
    })
    .catch(error => {
        console.error('Error:', error);
        addMessage('Sorry, something went wrong.', 'bot');
    });
}

function addMessage(message, type) {
    const chatMessages = document.getElementById('chat-messages');
    
    if (type === 'bot') {
        const container = document.createElement('div');
        container.className = 'bot-message-container';
        
        const icon = document.createElement('div');
        icon.className = 'chatbot-icon';
        
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message bot';
        messageDiv.textContent = message;
        
        container.appendChild(icon);
        container.appendChild(messageDiv);
        chatMessages.appendChild(container);
    } else {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message user';
        messageDiv.textContent = message;
        chatMessages.appendChild(messageDiv);
    }
    
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Handle Enter key press
document.getElementById('user-input').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// Add these new functions
function toggleChat() {
    const popup = document.getElementById('chat-popup');
    const floatingIcon = document.getElementById('floating-chat-icon');
    
    if (popup.classList.contains('active')) {
        popup.classList.remove('active');
        floatingIcon.style.display = 'block';
    } else {
        popup.classList.add('active');
        floatingIcon.style.display = 'none';
    }
}

// Initialize chat functionality
document.addEventListener('DOMContentLoaded', function() {
    const floatingIcon = document.getElementById('floating-chat-icon');
    if (floatingIcon) {
        floatingIcon.addEventListener('click', toggleChat);
    }
});

// Modify existing sendMessage function to work with popup
function sendMessage() {
    const input = document.getElementById('user-input');
    const message = input.value.trim();
    
    if (message === '') return;
    
    addMessage(message, 'user');
    input.value = '';
    
    fetch('/get_response', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        addMessage(data.response, 'bot');
    })
    .catch(error => {
        console.error('Error:', error);
        addMessage('Sorry, something went wrong.', 'bot');
    });
}

// Update the event listener for the Enter key
document.addEventListener('DOMContentLoaded', function() {
    const userInput = document.getElementById('user-input');
    if (userInput) {
        userInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    }
});

document.addEventListener('DOMContentLoaded', function() {
    // Get all sections
    const sections = document.querySelectorAll('#home, #about, #team, #contact');
    const navLinks = document.querySelectorAll('.nav-link');

    // Highlight active section while scrolling
    window.addEventListener('scroll', () => {
        let current = '';
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;
            if (pageYOffset >= sectionTop - 150) {
                current = section.getAttribute('id');
            }
        });

        navLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href').substring(1) === current) {
                link.classList.add('active');
            }
        });
    });

    // Smooth scroll for navigation links
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href').substring(1);
            document.getElementById(targetId).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });
}); 