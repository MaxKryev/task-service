# THIRDPARTY
from django.contrib import admin

# FIRSTPARTY
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'result', 'created_at', 'updated_at')
    list_filter = ('status', 'created_at')
    search_fields = ('title', 'result')
    readonly_fields = ('created_at', 'updated_at')
