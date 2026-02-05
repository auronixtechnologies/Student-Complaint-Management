from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('complaint/create/', views.create_complaint, name='create_complaint'),
    path('complaint/<int:pk>/', views.complaint_detail, name='complaint_detail'),
    path('complaint/<int:pk>/edit/', views.edit_complaint, name='edit_complaint'),
    path('complaint/<int:pk>/delete/', views.delete_complaint, name='delete_complaint'),
    path('my-complaints/', views.my_complaints, name='my_complaints'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('api/complaint/<int:pk>/status/', views.update_complaint_status, name='update_status'),
]
