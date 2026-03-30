# Django AI Chatroom

A real-time chat application built with Django, featuring AI integration and WebSocket support for instant messaging.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Django](https://img.shields.io/badge/Django-6.0.2-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🚀 Features

### ✅ Implemented
- **User Authentication**: Complete registration, login, and logout system
- **AI Chat Integration**: Chat with AI using Ollama (llama3.2 model)
- **Private Messaging**: One-on-one chat between users
- **Real-Time Communication**: WebSocket support using Django Channels
- **Message History**: All messages stored in database
- **Admin Panel**: Full Django admin interface for managing users and messages
- **User List**: View all registered users
- **Responsive UI**: Clean, modern interface

### 🚧 In Progress
- Online/offline user status
- Typing indicators
- Message notifications
- Unread message count
- User profiles with avatars

### 📋 Planned Features
- Group chat rooms
- Message reactions (emojis)
- File/image uploads
- Message search
- Edit/delete messages
- REST API endpoints
- Mobile app support
- Message pagination

## 🛠️ Tech Stack

- **Backend**: Django 6.0.2
- **Real-time**: Django Channels, Daphne (ASGI server)
- **AI**: Ollama (llama3.2)
- **Database**: SQLite (development)
- **Frontend**: HTML, CSS, JavaScript (Vanilla)
- **WebSockets**: channels, channels-redis

## 📦 Installation

### Prerequisites
- Python 3.10 or higher
- Ollama installed locally ([Download here](https://ollama.com/download))

### Step 1: Clone the repository
```bash
git clone <your-repo-url>
cd ai_chatroom
```

### Step 2: Create virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### Step 3: Install dependencies
```bash
pip install django channels daphne ollama
```

### Step 4: Download Ollama model
```bash
ollama pull llama3.2
```

### Step 5: Run migrations
```bash
python manage.py migrate
```

### Step 6: Create superuser
```bash
python manage.py createsuperuser
```

### Step 7: Run the server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` to access the application.

## 📁 Project Structure

```
ai_chatroom/
├── chatproject/           # Main project directory
│   ├── settings.py       # Django settings
│   ├── urls.py           # Main URL routing
│   ├── asgi.py           # ASGI configuration for WebSockets
│   └── wsgi.py           # WSGI configuration
├── chat/                 # Chat application
│   ├── models.py         # Database models
│   ├── views.py          # View functions
│   ├── urls.py           # App URL routing
│   ├── consumers.py      # WebSocket consumers
│   ├── routing.py        # WebSocket URL routing
│   ├── admin.py          # Admin configuration
│   └── templates/        # HTML templates
│       ├── chat/
│       │   ├── chatroom.html       # AI chat interface
│       │   ├── user_list.html      # User list page
│       │   └── private_chat.html   # Private chat interface
│       └── registration/
│           ├── login.html          # Login page
│           └── register.html       # Registration page
├── manage.py             # Django management script
└── db.sqlite3            # SQLite database
```

## 💾 Database Models

### ChatMessage
Stores AI chat messages:
- `user_message`: User's message to AI
- `ai_response`: AI's response
- `timestamp`: Message timestamp

### PrivateMessage
Stores private messages between users:
- `sender`: Foreign key to User
- `receiver`: Foreign key to User
- `message`: Message content
- `timestamp`: Message timestamp
- `is_read`: Read status

### UserProfile
Extended user information:
- `user`: OneToOne relationship with User
- `is_online`: Online status
- `last_seen`: Last activity timestamp

## 🔌 WebSocket Configuration

The application uses Django Channels for real-time communication:

```python
# Channel Layer Configuration (in-memory for development)
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels.layers.InMemoryChannelLayer'
    }
}
```

For production, use Redis:
```python
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            "hosts": [('127.0.0.1', 6379)],
        },
    },
}
```

## 🤖 AI Integration

The application uses Ollama for AI responses:

```python
import ollama

response = ollama.chat(model='llama3.2', messages=[
    {'role': 'user', 'content': user_message}
])
ai_response = response['message']['content']
```

Make sure Ollama is running:
```bash
ollama serve
```

## 🔐 Authentication

- Custom registration with duplicate username/email validation
- Password length validation (minimum 6 characters)
- Django's built-in authentication system
- Login required decorators for protected views

## 📝 Usage

### For Regular Users

1. **Register**: Create an account at `/chat/register/`
2. **Login**: Access the app at `/accounts/login/`
3. **User List**: View all users at `/chat/users/`
4. **AI Chat**: Click "AI Chat" to talk with the AI
5. **Private Chat**: Click "Chat" next to any user for private messaging

### For Admins

1. Access admin panel at `/admin/`
2. Manage users, messages, and profiles
3. View chat history
4. Moderate content

## 🌐 URL Routes

| URL | Description |
|-----|-------------|
| `/` | Home (redirects to login) |
| `/accounts/login/` | Login page |
| `/chat/register/` | Registration page |
| `/accounts/logout/` | Logout |
| `/chat/users/` | User list |
| `/chat/` | AI chatroom |
| `/chat/private/<user_id>/` | Private chat with user |
| `/admin/` | Admin panel |

## 🔧 Configuration

### Settings (settings.py)

```python
# ASGI Application
ASGI_APPLICATION = 'chatproject.asgi.application'

# Login URLs
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/chat/users/'
LOGOUT_REDIRECT_URL = '/'
```

## 🧪 Testing

### Test AI Chat
1. Login to the application
2. Go to AI Chat
3. Send a message
4. AI should respond using Ollama

### Test Private Chat
1. Open two different browsers (or one normal + one incognito)
2. Login as different users in each
3. Start a chat from one browser
4. Messages should appear instantly in both browsers

### Test WebSocket Connection
Open browser console (F12) and check for:
```
WebSocket connection established
```

## 🐛 Troubleshooting

### Ollama not responding
```bash
# Check if Ollama is running
ollama --version

# Start Ollama server
ollama serve

# Test Ollama
ollama run llama3.2
```

### WebSocket connection failed
- Check if Daphne is installed: `pip install daphne`
- Verify ASGI configuration in `settings.py`
- Check browser console for errors

### CSRF errors
- Ensure `{% csrf_token %}` is in all forms
- Check if `django.middleware.csrf.CsrfViewMiddleware` is in MIDDLEWARE

### Database errors
```bash
# Reset database
python manage.py flush

# Recreate migrations
python manage.py makemigrations
python manage.py migrate
```

## 🚀 Deployment

### Production Checklist
- [ ] Change `DEBUG = False` in settings.py
- [ ] Set `ALLOWED_HOSTS` in settings.py
- [ ] Use PostgreSQL instead of SQLite
- [ ] Configure Redis for Channel Layers
- [ ] Set up proper static file serving
- [ ] Use environment variables for secrets
- [ ] Set up HTTPS
- [ ] Configure CORS if needed

### Recommended Stack
- **Server**: Nginx + Daphne
- **Database**: PostgreSQL
- **Cache/Channels**: Redis
- **Static Files**: WhiteNoise or S3
- **Hosting**: AWS, DigitalOcean, or Heroku

## 📚 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Channels Documentation](https://channels.readthedocs.io/)
- [Ollama Documentation](https://ollama.com/docs)
- [WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)

## 🤝 Contributing

This is a learning project. Feel free to:
- Fork the repository
- Create feature branches
- Submit pull requests
- Report issues

## 📄 License

MIT License - feel free to use this project for learning and development.

## 👤 Author

Built as a Django learning project to understand:
- Django framework basics
- Real-time web applications
- WebSocket communication
- AI integration
- Full-stack development

## 🙏 Acknowledgments

- Django community for excellent documentation
- Anthropic's Claude for development assistance
- Ollama team for free local AI models
- Django Channels for WebSocket support

## 📮 Contact

For questions or suggestions, please open an issue in the repository.

---

**Happy Coding!** 🎉