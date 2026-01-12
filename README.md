# 📋 Task Manager - Flask Web Application

A secure, full-stack task management application with user authentication and CRUD operations.

## Live Demo
🔗  https://task-manager-flask-osmb.onrender.com

## 🚀 Features

- ✅ User registration and authentication
- ✅ JWT token-based security
- ✅ Bcrypt password hashing
- ✅ Create, read, update, and delete tasks
- ✅ Personal task lists for each user
- ✅ Responsive modern UI with gradient designs
- ✅ SQLite database with proper relationships

## 🛠️ Technologies Used

**Backend:**
- Python 3.12
- Flask (Web Framework)
- Flask-Bcrypt (Password Hashing)
- PyJWT (Authentication)
- SQLite (Database)

**Frontend:**
- HTML5
- CSS3 (Gradients & Modern Design)
- Vanilla JavaScript
- Fetch API

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/sujityadav-05/task-manager-flask.git
cd task-manager-flask
```

2. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install flask flask-bcrypt pyjwt
```

4. Run the application:
```bash
python app.py
```

5. Open browser to: `http://localhost:5000`

## 📁 Project Structure
```
task_manager/
├── app.py                 # Main Flask application
├── templates/             # HTML templates
│   ├── login.html
│   ├── signup.html
│   └── tasks.html
└── static/               # Static files
    ├── css/              # Stylesheets
    │   ├── login.css
    │   ├── signup.css
    │   └── tasks.css
    └── js/               # JavaScript files
        ├── login.js
        ├── signup.js
        └── tasks.js
```

## 🔐 Security Features

- **Password Hashing:** Bcrypt algorithm with salt
- **JWT Authentication:** Token-based stateless authentication
- **SQL Injection Prevention:** Parameterized queries
- **Token Expiration:** 24-hour token validity
- **Authorization:** Users can only access their own tasks

## 📸 Screenshots

### Login Page
<img width="826" height="751" alt="image" src="https://github.com/user-attachments/assets/2051a269-01ff-46fa-9c44-6d06dcc8c934" />


### Tasks Dashboard
<img width="1203" height="809" alt="image" src="https://github.com/user-attachments/assets/1cfc6a52-a753-423d-943e-dc18b724f3cb" />


## 🚀 Future Enhancements

- [ ] Email verification
- [ ] Password reset functionality
- [ ] Task categories and tags
- [ ] Due dates and reminders
- [ ] Task sharing between users
- [ ] Search and filter functionality
- [ ] Dark mode
- [ ] Mobile app version

## 👤 Author

**Sujit Yadav**
- GitHub: [@sujityadav-05](http://github.com/sujityadav-05)
- LinkedIn: [Sujit Yadav](https://www.linkedin.com/in/sujityadav1/)

## 📄 License

This project is open source and available under the MIT License.
