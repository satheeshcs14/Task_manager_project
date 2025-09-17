from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "assigned_to", "status", "created_at", "updated_at")
    list_filter = ("category", "status", "created_at")
    search_fields = ("title", "description", "assigned_to__username")
