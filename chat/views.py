from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import ChatMessage
import json
import ollama
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .models import ChatMessage, PrivateMessage

def chat_page(request):
    messages = ChatMessage.objects.all()
    return render(request, 'chat/chatroom.html', {'messages': messages})

@csrf_exempt
def send_message(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message')
        
        # Get AI response using Ollama
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'user', 'content': user_message}
        ])
        ai_response = response['message']['content']
        
        # Save to database
        chat = ChatMessage.objects.create(
            user_message=user_message,
            ai_response=ai_response
        )
        
        return JsonResponse({
            'success': True,
            'ai_response': ai_response,
            'timestamp': chat.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        })
    
    return JsonResponse({'success': False, 'error': 'Invalid request'})

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        
        # Check if username already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'registration/register.html', {
                'error': 'Username already taken. Please choose another.'
            })
        
        # Check if email already exists
        if email and User.objects.filter(email=email).exists():
            return render(request, 'registration/register.html', {
                'error': 'Email already registered. Please use another email or login.'
            })
        
        # Validate password length
        if len(password) < 6:
            return render(request, 'registration/register.html', {
                'error': 'Password must be at least 6 characters long.'
            })
        
        # Create user
        user = User.objects.create_user(username=username, password=password, email=email)
        login(request, user)
        return redirect('user_list')
    
    return render(request, 'registration/register.html')

@login_required
def user_list(request):
    users = User.objects.exclude(id=request.user.id)  # All users except current user
    return render(request, 'chat/user_list.html', {'users': users})

@login_required
def private_chat(request, user_id):
    other_user = User.objects.get(id=user_id)
    
    # Get all messages between current user and other user
    messages = PrivateMessage.objects.filter(
        sender__in=[request.user, other_user],
        receiver__in=[request.user, other_user]
    ).order_by('timestamp')
    
    return render(request, 'chat/private_chat.html', {
        'other_user': other_user,
        'messages': messages
    })
    
@csrf_exempt
@login_required
def send_private_message(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        receiver_id = data.get('receiver_id')
        message = data.get('message')
        
        receiver = User.objects.get(id=receiver_id)
        
        # Save message
        pm = PrivateMessage.objects.create(
            sender=request.user,
            receiver=receiver,
            message=message
        )
        
        return JsonResponse({
            'success': True,
            'message': message,
            'sender': request.user.username,
            'timestamp': pm.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        })
    
    return JsonResponse({'success': False})