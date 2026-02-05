#!/usr/bin/env python
"""
Quick Setup Script for Student Complaint Management System
Run this script to quickly set up the project
"""

import os
import sys
import django
from django.conf import settings

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'complaints_project.settings')
django.setup()

from django.core.management import execute_from_command_line
from complaints.models import Category, Department
from django.contrib.auth.models import User

def main():
    print("=" * 60)
    print("Student Complaint Management System - Setup Wizard")
    print("=" * 60)
    print()
    
    # Run migrations
    print("[1/4] Running database migrations...")
    try:
        execute_from_command_line(['manage.py', 'migrate'])
        print("✓ Migrations completed successfully\n")
    except Exception as e:
        print(f"✗ Migration failed: {e}\n")
        return
    
    # Create categories
    print("[2/4] Creating complaint categories...")
    try:
        categories = [
            {"name": "Academic Issues", "icon": "📚"},
            {"name": "Hostel Problems", "icon": "🏢"},
            {"name": "Fee Related", "icon": "💰"},
            {"name": "Staff Behavior", "icon": "👥"},
            {"name": "Infrastructure", "icon": "🏗️"},
            {"name": "Health & Safety", "icon": "⚕️"},
            {"name": "Other", "icon": "📋"},
        ]
        
        for cat in categories:
            Category.objects.get_or_create(
                name=cat['name'],
                defaults={'icon': cat['icon']}
            )
        print(f"✓ Created {len(categories)} categories\n")
    except Exception as e:
        print(f"✗ Failed to create categories: {e}\n")
        return
    
    # Create departments
    print("[3/4] Creating departments...")
    try:
        departments = [
            {"name": "Academic Affairs", "email": "academic@school.edu"},
            {"name": "Hostel Administration", "email": "hostel@school.edu"},
            {"name": "Finance Department", "email": "finance@school.edu"},
            {"name": "HR Department", "email": "hr@school.edu"},
            {"name": "Student Welfare", "email": "welfare@school.edu"},
        ]
        
        for dept in departments:
            Department.objects.get_or_create(
                name=dept['name'],
                defaults={'email': dept['email']}
            )
        print(f"✓ Created {len(departments)} departments\n")
    except Exception as e:
        print(f"✗ Failed to create departments: {e}\n")
        return
    
    # Collect static files
    print("[4/4] Collecting static files...")
    try:
        execute_from_command_line(['manage.py', 'collectstatic', '--noinput'])
        print("✓ Static files collected successfully\n")
    except Exception as e:
        print(f"✗ Failed to collect static files: {e}\n")
    
    # Summary
    print("=" * 60)
    print("Setup Completed Successfully!")
    print("=" * 60)
    print()
    print("Next Steps:")
    print("1. Create a superuser account:")
    print("   python manage.py createsuperuser")
    print()
    print("2. Start the development server:")
    print("   python manage.py runserver")
    print()
    print("3. Access the application:")
    print("   http://localhost:8000")
    print()
    print("4. Access admin panel:")
    print("   http://localhost:8000/admin/")
    print()

if __name__ == "__main__":
    main()
