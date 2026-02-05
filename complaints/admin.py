from django.contrib import admin
from .models import Complaint, Category, Department, Comment

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']
    search_fields = ['name']

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone']
    search_fields = ['name', 'email']

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ['student', 'title', 'category', 'priority', 'status', 'created_at']
    list_filter = ['status', 'priority', 'category', 'created_at']
    search_fields = ['student__username', 'title', 'description']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Student Information', {
            'fields': ('student',)
        }),
        ('Complaint Details', {
            'fields': ('title', 'description', 'category', 'department', 'attachment')
        }),
        ('Priority & Status', {
            'fields': ('priority', 'status', 'resolved_at')
        }),
        ('Assignment & Notes', {
            'fields': ('assigned_to', 'admin_notes')
        }),
        ('Timeline', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'complaint', 'created_at']
    list_filter = ['created_at']
    search_fields = ['text', 'complaint__title']
    readonly_fields = ['created_at']
