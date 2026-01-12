document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    
    try {
        const response = await fetch('/api/login', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({email, password})
        });
        
        const data = await response.json();
        const msgDiv = document.getElementById('message');
        
        if (response.ok) {
            msgDiv.className = 'message success';
            msgDiv.textContent = 'Login successful! Redirecting...';
            msgDiv.style.display = 'block';
            localStorage.setItem('token', data.token);
            setTimeout(() => window.location.href = '/tasks', 1000);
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