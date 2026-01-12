document.getElementById('signupForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    
    try {
        const response = await fetch('/api/signup', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({name, email, password})
        });
        
        const data = await response.json();
        const msgDiv = document.getElementById('message');
        
        if (response.ok) {
            msgDiv.className = 'message success';
            msgDiv.textContent = 'Account created! Redirecting to login...';
            msgDiv.style.display = 'block';
            setTimeout(() => window.location.href = '/login', 1500);
        } else {
            msgDiv.className = 'message error';
            msgDiv.textContent = data.message;
            msgDiv.style.display = 'block';
        }
    } catch (error) {
        const msgDiv = document.getElementById('message');
        msgDiv.className = 'message error';
        msgDiv.textContent = 'An error occurred';
        msgDiv.style.display = 'block';
    }
});