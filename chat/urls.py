from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_page, name='chat_page'),
    path('send-message/', views.send_message, name='send_message'),
    path('register/', views.register, name='register'),
    path('users/', views.user_list, name='user_list'),
    path('private/<int:user_id>/', views.private_chat, name='private_chat'),  # ⬅️ ADD
    path('send-private-message/', views.send_private_message, name='send_private_message'),  # ⬅️ ADD
]