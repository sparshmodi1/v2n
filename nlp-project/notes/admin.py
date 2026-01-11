from django.contrib import admin
from .models import VidNote

@admin.register(VidNote)
class VidNoteAdmin(admin.ModelAdmin):
    list_display = ("video_title", "user", "created_at")
    list_filter = ("created_at",)
    search_fields = ("video_title", "user__username")
