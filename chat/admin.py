from django.contrib import admin
from .models import ChatMessage, PrivateMessage

admin.site.register(ChatMessage)
admin.site.register(PrivateMessage)  # ⬅️ ADD THIS