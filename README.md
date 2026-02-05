# Student Complaint Management System

A comprehensive Django-based web application for managing student complaints with a professional, responsive interface built with Bootstrap, HTML, CSS, and JavaScript.

## 🎯 Features

### Student Features
- **User Registration & Login** - Secure account creation and authentication
- **Submit Complaints** - Easy complaint submission with category, priority, and file attachments
- **Track Complaints** - Real-time status tracking with detailed updates
- **View History** - Complete complaint history with filtering and sorting
- **Add Comments** - Two-way communication with administrators
- **Edit/Delete** - Modify pending complaints
- **Responsive Dashboard** - Clean and intuitive student dashboard

### Admin Features
- **Admin Dashboard** - Overview of all complaints with statistics
- **Manage Status** - Update complaint status and resolution timeline
- **Add Notes** - Add internal notes to complaints
- **Filter & Search** - Advanced filtering by status, priority, and category
- **User Management** - Django admin panel integration

### Design Features
- **Professional UI** - Clean, modern design with professional color palette
- **Responsive Layout** - Optimized for desktop, tablet, and mobile devices
- **Bootstrap 5** - Latest Bootstrap framework for consistent styling
- **Icon Integration** - Bootstrap Icons for enhanced UX
- **Dark Mode Support** - Automatic dark mode detection support
- **Accessibility** - WCAG compliance with proper semantic HTML

## 📋 Requirements

- Python 3.8 or higher
- Django 4.2.7
- Pillow 10.1.0
- python-decouple 3.8

## 🚀 Installation & Setup

### 1. Clone or Download the Project
```bash
cd "d:\College Projects\StudentComplaintManagement"
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Apply Migrations
```bash
python manage.py migrate
```

### 5. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create your admin account.

### 6. Create Sample Data (Optional)
```bash
python manage.py shell
```

Inside the Django shell:
```python
from complaints.models import Category, Department

# Create Categories
Category.objects.create(name="Academic Issues", icon="📚")
Category.objects.create(name="Hostel Problems", icon="🏢")
Category.objects.create(name="Fee Related", icon="💰")
Category.objects.create(name="Staff Behavior", icon="👥")
Category.objects.create(name="Infrastructure", icon="🏗️")
Category.objects.create(name="Health & Safety", icon="⚕️")
Category.objects.create(name="Other", icon="📋")

# Create Departments
Department.objects.create(name="Academic Affairs", email="academic@school.edu")
Department.objects.create(name="Hostel Administration", email="hostel@school.edu")
Department.objects.create(name="Finance Department", email="finance@school.edu")
Department.objects.create(name="HR Department", email="hr@school.edu")

exit()
```

### 7. Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### 8. Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

## 🔐 Default Test Credentials

After creating superuser, you can test the application:

- **Admin Panel**: `http://localhost:8000/admin/`
- **Student Registration**: `http://localhost:8000/register/`
- **Student Login**: `http://localhost:8000/login/`

## 📁 Project Structure

```
StudentComplaintManagement/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── db.sqlite3               # Database (created after migration)
│
├── complaints_project/      # Main Django project
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # URL configuration
│   ├── wsgi.py              # WSGI configuration
│
├── complaints/              # Django app
│   ├── migrations/          # Database migrations
│   ├── __init__.py
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── forms.py             # Django forms
│   ├── models.py            # Database models
│   ├── urls.py              # App URLs
│   └── views.py             # View functions
│
├── templates/               # HTML templates
│   ├── base.html            # Base template
│   ├── index.html           # Home page
│   ├── register.html        # Registration page
│   ├── login.html           # Login page
│   ├── dashboard.html       # Student dashboard
│   ├── create_complaint.html # Complaint form
│   ├── complaint_detail.html # Complaint detail
│   ├── my_complaints.html   # Complaints list
│   ├── confirm_delete.html  # Delete confirmation
│   └── admin/
│       └── dashboard.html   # Admin dashboard
│
├── static/                  # Static files
│   ├── css/
│   │   └── style.css        # Custom CSS
│   └── js/
│       └── main.js          # Custom JavaScript
│
└── media/                   # User uploaded files
```

## 🗄️ Database Models

### User (Django Built-in)
- Default Django User model extended with complaints

### Category
- `name` - Category name
- `description` - Category description
- `icon` - Unicode icon

### Department
- `name` - Department name
- `email` - Contact email
- `phone` - Contact phone

### Complaint
- `student` - ForeignKey to User
- `student_id` - Student ID number
- `title` - Complaint title
- `description` - Detailed description
- `category` - ForeignKey to Category
- `department` - ForeignKey to Department
- `priority` - Low, Medium, High, Urgent
- `status` - Pending, In Progress, Resolved, Closed, Rejected
- `attachment` - File upload
- `admin_notes` - Admin internal notes
- `assigned_to` - ForeignKey to User (admin)
- `created_at` - Timestamp
- `updated_at` - Timestamp
- `resolved_at` - Timestamp

### Comment
- `complaint` - ForeignKey to Complaint
- `author` - ForeignKey to User
- `text` - Comment content
- `created_at` - Timestamp

## 🎨 Color Palette

The application uses a professional color scheme designed for trust and efficiency:

| Color | Usage | Hex Code |
|-------|-------|----------|
| Primary Blue | Main brand color, buttons | #0d6efd |
| Success Green | Resolved/Completed status | #198754 |
| Warning Yellow | Pending status | #ffc107 |
| Danger Red | Urgent/Rejected status | #dc3545 |
| Info Cyan | In Progress status | #0dcaf0 |
| Light Gray | Backgrounds | #f8f9fa |
| Dark Gray | Text | #212529 |

## 📱 Responsive Breakpoints

- **Desktop**: 1200px and above
- **Tablet**: 768px - 1199px
- **Mobile**: Below 768px

## 🔑 Key URLs

| URL | Purpose |
|-----|---------|
| `/` | Home page |
| `/register/` | Student registration |
| `/login/` | Student login |
| `/logout/` | Student logout |
| `/dashboard/` | Student dashboard |
| `/complaint/create/` | Create complaint |
| `/complaint/<id>/` | View complaint details |
| `/complaint/<id>/edit/` | Edit complaint |
| `/complaint/<id>/delete/` | Delete complaint |
| `/my-complaints/` | View all user complaints |
| `/admin/dashboard/` | Admin dashboard |
| `/admin/` | Django admin panel |

## 🛠️ Customization

### Change Colors
Edit `static/css/style.css`:
```css
:root {
    --primary: #your-color;
    --success: #your-color;
    /* ... */
}
```

### Add More Categories
In Django shell:
```python
from complaints.models import Category
Category.objects.create(name="Your Category", icon="🔒")
```

### Modify User Fields
Edit `complaints/models.py` and create a new migration:
```bash
python manage.py makemigrations
python manage.py migrate
```

## 🔒 Security Features

- CSRF Protection (Django built-in)
- SQL Injection Prevention (Django ORM)
- XSS Protection (Django templates)
- Password Hashing (Django authentication)
- User Permissions (Django permission system)
- Login Required Decorators

## 📦 Production Deployment

### Before Deploying:

1. **Update SECRET_KEY** in `complaints_project/settings.py`:
   ```python
   SECRET_KEY = 'your-secure-random-key'
   ```

2. **Set DEBUG = False** in `settings.py`

3. **Configure ALLOWED_HOSTS**:
   ```python
   ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
   ```

4. **Use Environment Variables**:
   ```bash
   pip install python-decouple
   ```

5. **Set Up Database** (PostgreSQL recommended):
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'your_db_name',
           'USER': 'your_user',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
       }
   }
   ```

6. **Configure Static/Media Storage**:
   ```python
   STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
   MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
   ```

7. **Use Gunicorn** for production:
   ```bash
   pip install gunicorn
   gunicorn complaints_project.wsgi
   ```

## 🐛 Troubleshooting

### Issue: Page not found (404)
- Ensure migrations are applied: `python manage.py migrate`
- Check URL configuration in `complaints/urls.py`

### Issue: Static files not loading
- Run: `python manage.py collectstatic`
- Check STATIC_URL and STATIC_ROOT in settings

### Issue: Database errors
- Delete `db.sqlite3` and migrations folder (except `__init__.py`)
- Run migrations again: `python manage.py migrate`

### Issue: Permission denied on uploads
- Ensure `media` folder exists and is writable
- Check file permissions on the folder

## 📚 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.3/)
- [Bootstrap Icons](https://icons.getbootstrap.com/)
- [Python Guide](https://docs.python.org/3/)

## 📄 License

This project is provided as-is for educational purposes.

## 👨‍💻 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Django logs for errors
3. Ensure all dependencies are installed
4. Check database migrations are applied

## 🎓 Educational Value

This project demonstrates:
- Full-stack web application development
- Django web framework
- Database design and modeling
- RESTful API concepts
- Responsive web design
- Bootstrap framework integration
- User authentication & authorization
- Form handling and validation
- File upload handling
- AJAX for asynchronous operations
- Professional UI/UX design

---

**Happy Learning! 🚀**
