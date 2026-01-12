const token = localStorage.getItem('token');
if (!token) {
    window.location.href = '/login';
}

async function loadTasks() {
    try {
        const response = await fetch('/api/tasks', {
            headers: {'Authorization': 'Bearer ' + token}
        });
        
        if (response.status === 401) {
            logout();
            return;
        }
        
        const data = await response.json();
        console.log('Tasks loaded:', data);
        
        const tasksList = document.getElementById('tasksList');
        
        if (!data.tasks || data.tasks.length === 0) {
            tasksList.innerHTML = '<div class="empty-state">No tasks yet. Add one above!</div>';
            return;
        }
        
        tasksList.innerHTML = data.tasks.map(task => `
            <div class="task-item ${task.completed ? 'completed' : ''}">
                <span>${task.title}</span>
                <div class="task-actions">
                    ${!task.completed ? `<button class="complete-btn" onclick="completeTask(${task.id})">Complete</button>` : ''}
                    <button class="delete-btn" onclick="deleteTask(${task.id})">Delete</button>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading tasks:', error);
    }
}

document.getElementById('taskForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const title = document.getElementById('taskInput').value;
    
    if (!title.trim()) {
        alert('Please enter a task');
        return;
    }
    
    try {
        const response = await fetch('/api/tasks', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': 'Bearer ' + token
            },
            body: JSON.stringify({title: title.trim()})
        });
        
        const data = await response.json();
        console.log('Task created:', data);
        
        if (response.ok) {
            document.getElementById('taskInput').value = '';
            await loadTasks();
        } else {
            alert('Error creating task: ' + data.message);
        }
    } catch (error) {
        console.error('Error creating task:', error);
        alert('Error creating task');
    }
});

async function completeTask(id) {
    try {
        const response = await fetch(`/api/tasks/${id}/complete`, {
            method: 'PUT',
            headers: {'Authorization': 'Bearer ' + token}
        });
        
        if (response.ok) {
            await loadTasks();
        }
    } catch (error) {
        console.error('Error completing task:', error);
    }
}

async function deleteTask(id) {
    if (confirm('Are you sure you want to delete this task?')) {
        try {
            const response = await fetch(`/api/tasks/${id}`, {
                method: 'DELETE',
                headers: {'Authorization': 'Bearer ' + token}
            });
            
            if (response.ok) {
                await loadTasks();
            }
        } catch (error) {
            console.error('Error deleting task:', error);
        }
    }
}

function logout() {
    localStorage.removeItem('token');
    window.location.href = '/login';
}

loadTasks();