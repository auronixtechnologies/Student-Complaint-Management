from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import Complaint, Comment, Category, Department
from .forms import UserRegistrationForm, ComplaintForm, CommentForm


def index(request):
    """Home page view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    total_complaints = Complaint.objects.count()
    resolved_complaints = Complaint.objects.filter(status='resolved').count()
    pending_complaints = Complaint.objects.filter(status='pending').count()
    
    context = {
        'total_complaints': total_complaints,
        'resolved_complaints': resolved_complaints,
        'pending_complaints': pending_complaints,
    }
    return render(request, 'index.html', context)


def register(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
            )
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = UserRegistrationForm()
    
    return render(request, 'register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials. Please try again.')
    
    return render(request, 'login.html')


def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('index')


@login_required
def dashboard(request):
    """Student dashboard view"""
    user_complaints = Complaint.objects.filter(student=request.user)
    
    # Statistics
    total = user_complaints.count()
    pending = user_complaints.filter(status='pending').count()
    in_progress = user_complaints.filter(status='in_progress').count()
    resolved = user_complaints.filter(status='resolved').count()
    
    context = {
        'complaints': user_complaints[:10],
        'total': total,
        'pending': pending,
        'in_progress': in_progress,
        'resolved': resolved,
    }
    return render(request, 'dashboard.html', context)


@login_required
def create_complaint(request):
    """Create new complaint view"""
    if request.method == 'POST':
        form = ComplaintForm(request.POST, request.FILES)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.student = request.user
            complaint.save()
            messages.success(request, 'Your complaint has been submitted successfully!')
            return redirect('complaint_detail', pk=complaint.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = ComplaintForm()
    
    context = {'form': form}
    return render(request, 'create_complaint.html', context)


@login_required
def complaint_detail(request, pk):
    """Complaint detail view"""
    complaint = get_object_or_404(Complaint, pk=pk)
    
    # Check if user has permission to view
    if complaint.student != request.user and not request.user.is_staff:
        messages.error(request, 'You do not have permission to view this complaint.')
        return redirect('dashboard')
    
    comments = complaint.comments.all()
    
    if request.method == 'POST' and request.user == complaint.student:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.complaint = complaint
            comment.author = request.user
            comment.save()
            return redirect('complaint_detail', pk=pk)
    else:
        form = CommentForm()
    
    context = {
        'complaint': complaint,
        'comments': comments,
        'form': form,
    }
    return render(request, 'complaint_detail.html', context)


@login_required
def my_complaints(request):
    """View all user's complaints"""
    complaints = Complaint.objects.filter(student=request.user)
    
    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter:
        complaints = complaints.filter(status=status_filter)
    
    # Filter by category if provided
    category_filter = request.GET.get('category')
    if category_filter:
        complaints = complaints.filter(category_id=category_filter)
    
    categories = Category.objects.all()
    
    context = {
        'complaints': complaints,
        'categories': categories,
        'selected_status': status_filter,
        'selected_category': category_filter,
    }
    return render(request, 'my_complaints.html', context)


@login_required
def edit_complaint(request, pk):
    """Edit complaint view"""
    complaint = get_object_or_404(Complaint, pk=pk)
    
    # Check if user has permission to edit
    if complaint.student != request.user:
        messages.error(request, 'You do not have permission to edit this complaint.')
        return redirect('dashboard')
    
    # Check if complaint is still editable
    if complaint.status != 'pending':
        messages.error(request, 'You can only edit pending complaints.')
        return redirect('complaint_detail', pk=pk)
    
    if request.method == 'POST':
        form = ComplaintForm(request.POST, request.FILES, instance=complaint)
        if form.is_valid():
            form.save()
            messages.success(request, 'Complaint updated successfully!')
            return redirect('complaint_detail', pk=pk)
    else:
        form = ComplaintForm(instance=complaint)
    
    context = {'form': form, 'complaint': complaint, 'is_edit': True}
    return render(request, 'create_complaint.html', context)


@login_required
def delete_complaint(request, pk):
    """Delete complaint view"""
    complaint = get_object_or_404(Complaint, pk=pk)
    
    if complaint.student != request.user:
        messages.error(request, 'You do not have permission to delete this complaint.')
        return redirect('dashboard')
    
    if complaint.status != 'pending':
        messages.error(request, 'You can only delete pending complaints.')
        return redirect('complaint_detail', pk=pk)
    
    if request.method == 'POST':
        complaint.delete()
        messages.success(request, 'Complaint deleted successfully!')
        return redirect('my_complaints')
    
    return render(request, 'confirm_delete.html', {'complaint': complaint})


@login_required
def admin_dashboard(request):
    """Admin dashboard view"""
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    complaints = Complaint.objects.all()
    pending = complaints.filter(status='pending').count()
    in_progress = complaints.filter(status='in_progress').count()
    resolved = complaints.filter(status='resolved').count()
    
    context = {
        'complaints': complaints[:20],
        'total': complaints.count(),
        'pending': pending,
        'in_progress': in_progress,
        'resolved': resolved,
    }
    return render(request, 'admin/dashboard.html', context)


@login_required
@require_POST
def update_complaint_status(request, pk):
    """AJAX endpoint to update complaint status"""
    if not request.user.is_staff:
        return JsonResponse({'success': False, 'message': 'Permission denied'})
    
    complaint = get_object_or_404(Complaint, pk=pk)
    status = request.POST.get('status')
    
    if status in dict(Complaint.STATUS_CHOICES):
        complaint.status = status
        if status == 'resolved':
            complaint.resolved_at = timezone.now()
        complaint.save()
        return JsonResponse({'success': True, 'message': 'Status updated'})
    
    return JsonResponse({'success': False, 'message': 'Invalid status'})
