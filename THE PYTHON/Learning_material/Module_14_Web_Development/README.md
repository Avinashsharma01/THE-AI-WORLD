# Module 14: Web Development with Flask/Django

## 🎯 Learning Objectives

By the end of this module, you will:

-   Build web applications with Flask and Django
-   Understand web development fundamentals (HTTP, HTML, CSS)
-   Create RESTful APIs and handle routing
-   Work with databases and ORMs
-   Implement user authentication and authorization
-   Deploy web applications to production

## 📖 Theory

### Web Development Fundamentals

Web development involves creating applications that run on web servers and are accessed through web browsers. Python offers powerful frameworks for building web applications.

#### Key Concepts:

- **HTTP Protocol**: Request-response communication between clients and servers
- **URL Routing**: Mapping URLs to specific functions or views
- **Templates**: Dynamic HTML generation
- **Database Integration**: Storing and retrieving data
- **Authentication**: User login and session management
- **RESTful APIs**: Structured way to expose application functionality

#### Python Web Frameworks:

- **Flask**: Lightweight, flexible micro-framework
- **Django**: Full-featured, batteries-included framework
- **FastAPI**: Modern, fast framework for APIs
- **Pyramid**: Flexible framework for complex applications

### HTTP Fundamentals

```python
# Understanding HTTP methods and status codes

"""
HTTP Methods:
- GET: Retrieve data (safe, idempotent)
- POST: Submit data, create resources
- PUT: Update/replace entire resource
- PATCH: Partial update of resource
- DELETE: Remove resource

HTTP Status Codes:
- 200: OK - Success
- 201: Created - Resource created successfully
- 400: Bad Request - Client error
- 401: Unauthorized - Authentication required
- 403: Forbidden - Access denied
- 404: Not Found - Resource doesn't exist
- 500: Internal Server Error - Server error
"""

# Example HTTP request structure
"""
GET /api/users/123 HTTP/1.1
Host: example.com
Authorization: Bearer token123
Content-Type: application/json
Accept: application/json

{
    "filter": "active"
}
"""

# Example HTTP response structure
"""
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 156
Set-Cookie: session_id=abc123; HttpOnly

{
    "id": 123,
    "name": "John Doe",
    "email": "john@example.com",
    "status": "active"
}
"""
```

## Flask - Micro Web Framework

Flask is a lightweight framework that provides the basic components needed for web development.

### Basic Flask Application

```python
from flask import Flask, request, jsonify, render_template, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from datetime import datetime

# Create Flask application
app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change in production

# In-memory data store for demo (use database in production)
users = []
posts = []

# Basic route
@app.route('/')
def home():
    return '<h1>Welcome to Flask!</h1>'

# Route with parameter
@app.route('/user/<username>')
def user_profile(username):
    return f'<h1>Hello, {username}!</h1>'

# Route with multiple HTTP methods
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Simple authentication (use proper auth in production)
        if username and password:
            session['user'] = username
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error='Invalid credentials')
    
    return render_template('login.html')

# Protected route
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    return render_template('dashboard.html', user=session['user'])

# API endpoint
@app.route('/api/users', methods=['GET', 'POST'])
def api_users():
    if request.method == 'POST':
        data = request.get_json()
        if not data or 'username' not in data:
            return jsonify({'error': 'Username required'}), 400
        
        user = {
            'id': len(users) + 1,
            'username': data['username'],
            'email': data.get('email', ''),
            'created_at': datetime.now().isoformat()
        }
        users.append(user)
        return jsonify(user), 201
    
    # GET request
    return jsonify({'users': users})

# Error handler
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Resource not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True)
```

### Flask Templates with Jinja2

```python
# app.py
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    posts = [
        {
            'title': 'First Post',
            'content': 'This is my first post!',
            'author': 'John',
            'date': '2023-01-15'
        },
        {
            'title': 'Second Post',
            'content': 'Another interesting post.',
            'author': 'Jane',
            'date': '2023-01-16'
        }
    ]
    return render_template('index.html', posts=posts, title='My Blog')

@app.route('/about')
def about():
    return render_template('about.html', title='About Us')
```

```html
<!-- templates/base.html -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}{% endblock %} - My Website</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
        <div class="container">
            <a class="navbar-brand" href="{{ url_for('index') }}">My Website</a>
            <div class="navbar-nav">
                <a class="nav-link" href="{{ url_for('index') }}">Home</a>
                <a class="nav-link" href="{{ url_for('about') }}">About</a>
            </div>
        </div>
    </nav>

    <div class="container mt-4">
        {% block content %}{% endblock %}
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

```html
<!-- templates/index.html -->
{% extends "base.html" %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<h1>{{ title }}</h1>

{% if posts %}
    {% for post in posts %}
    <div class="card mb-3">
        <div class="card-body">
            <h5 class="card-title">{{ post.title }}</h5>
            <p class="card-text">{{ post.content }}</p>
            <p class="card-text">
                <small class="text-muted">By {{ post.author }} on {{ post.date }}</small>
            </p>
        </div>
    </div>
    {% endfor %}
{% else %}
    <p>No posts available.</p>
{% endif %}
{% endblock %}
```

### Flask with Database Integration

```python
from flask import Flask, request, jsonify, g
import sqlite3
from contextlib import closing

app = Flask(__name__)
DATABASE = 'blog.db'

# Database helper functions
def get_db():
    if not hasattr(g, 'sqlite_db'):
        g.sqlite_db = sqlite3.connect(DATABASE)
        g.sqlite_db.row_factory = sqlite3.Row
    return g.sqlite_db

@app.teardown_appcontext
def close_db(error):
    if hasattr(g, 'sqlite_db'):
        g.sqlite_db.close()

def init_db():
    """Initialize the database with schema."""
    with closing(sqlite3.connect(DATABASE)) as db:
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()

# Blog post model functions
class Post:
    @staticmethod
    def create(title, content, author):
        db = get_db()
        cursor = db.execute(
            'INSERT INTO posts (title, content, author, created_at) VALUES (?, ?, ?, ?)',
            (title, content, author, datetime.now())
        )
        db.commit()
        return cursor.lastrowid
    
    @staticmethod
    def get_all():
        db = get_db()
        posts = db.execute(
            'SELECT * FROM posts ORDER BY created_at DESC'
        ).fetchall()
        return [dict(post) for post in posts]
    
    @staticmethod
    def get_by_id(post_id):
        db = get_db()
        post = db.execute(
            'SELECT * FROM posts WHERE id = ?', (post_id,)
        ).fetchone()
        return dict(post) if post else None
    
    @staticmethod
    def update(post_id, title, content):
        db = get_db()
        db.execute(
            'UPDATE posts SET title = ?, content = ?, updated_at = ? WHERE id = ?',
            (title, content, datetime.now(), post_id)
        )
        db.commit()
        return db.rowcount > 0
    
    @staticmethod
    def delete(post_id):
        db = get_db()
        db.execute('DELETE FROM posts WHERE id = ?', (post_id,))
        db.commit()
        return db.rowcount > 0

# API routes
@app.route('/api/posts', methods=['GET', 'POST'])
def api_posts():
    if request.method == 'POST':
        data = request.get_json()
        
        if not data or not all(k in data for k in ('title', 'content', 'author')):
            return jsonify({'error': 'Missing required fields'}), 400
        
        post_id = Post.create(data['title'], data['content'], data['author'])
        return jsonify({'id': post_id, 'message': 'Post created successfully'}), 201
    
    # GET request
    posts = Post.get_all()
    return jsonify({'posts': posts})

@app.route('/api/posts/<int:post_id>', methods=['GET', 'PUT', 'DELETE'])
def api_post_detail(post_id):
    if request.method == 'GET':
        post = Post.get_by_id(post_id)
        if not post:
            return jsonify({'error': 'Post not found'}), 404
        return jsonify({'post': post})
    
    elif request.method == 'PUT':
        data = request.get_json()
        if not data or not all(k in data for k in ('title', 'content')):
            return jsonify({'error': 'Missing required fields'}), 400
        
        if Post.update(post_id, data['title'], data['content']):
            return jsonify({'message': 'Post updated successfully'})
        else:
            return jsonify({'error': 'Post not found'}), 404
    
    elif request.method == 'DELETE':
        if Post.delete(post_id):
            return jsonify({'message': 'Post deleted successfully'})
        else:
            return jsonify({'error': 'Post not found'}), 404

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
```

```sql
-- schema.sql
CREATE TABLE IF NOT EXISTS posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    author TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Django - Full-Featured Framework

Django is a high-level framework that follows the "batteries-included" philosophy.

### Django Project Structure

```bash
# Create Django project
django-admin startproject myproject
cd myproject

# Create Django app
python manage.py startapp blog

# Project structure:
myproject/
    manage.py
    myproject/
        __init__.py
        settings.py
        urls.py
        wsgi.py
    blog/
        __init__.py
        admin.py
        apps.py
        models.py
        tests.py
        views.py
        migrations/
```

### Django Models (ORM)

```python
# blog/models.py
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "categories"
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Post(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    content = models.TextField()
    excerpt = models.TextField(max_length=300, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='posts')
    tags = models.ManyToManyField('Tag', blank=True, related_name='posts')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    featured_image = models.ImageField(upload_to='posts/', blank=True, null=True)
    views_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'slug': self.slug})
    
    def save(self, *args, **kwargs):
        if self.status == 'published' and not self.published_at:
            self.published_at = timezone.now()
        super().save(*args, **kwargs)
    
    @property
    def is_published(self):
        return self.status == 'published' and self.published_at <= timezone.now()

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f'Comment by {self.author.username} on {self.post.title}'
```

### Django Views

```python
# blog/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.utils.text import slugify
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Post, Category, Tag, Comment
from .forms import PostForm, CommentForm

# Function-based views
def post_list(request):
    """Display list of published posts with pagination."""
    posts = Post.objects.filter(status='published').select_related('author', 'category')
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) |
            Q(content__icontains=search_query) |
            Q(excerpt__icontains=search_query)
        )
    
    # Category filter
    category_slug = request.GET.get('category')
    if category_slug:
        posts = posts.filter(category__slug=category_slug)
    
    # Pagination
    paginator = Paginator(posts, 10)  # Show 10 posts per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'posts': page_obj,
        'categories': Category.objects.all(),
        'search_query': search_query,
        'selected_category': category_slug,
    }
    return render(request, 'blog/post_list.html', context)

def post_detail(request, slug):
    """Display individual post with comments."""
    post = get_object_or_404(Post, slug=slug, status='published')
    
    # Increment view count
    post.views_count += 1
    post.save(update_fields=['views_count'])
    
    # Get comments
    comments = post.comments.filter(is_approved=True, parent=None).select_related('author')
    
    # Handle comment submission
    if request.method == 'POST':
        if request.user.is_authenticated:
            comment_form = CommentForm(request.POST)
            if comment_form.is_valid():
                comment = comment_form.save(commit=False)
                comment.post = post
                comment.author = request.user
                comment.save()
                messages.success(request, 'Your comment has been submitted for review.')
                return redirect('post_detail', slug=slug)
        else:
            messages.error(request, 'You must be logged in to comment.')
            return redirect('login')
    else:
        comment_form = CommentForm()
    
    # Related posts
    related_posts = Post.objects.filter(
        category=post.category, 
        status='published'
    ).exclude(id=post.id)[:3]
    
    context = {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'related_posts': related_posts,
    }
    return render(request, 'blog/post_detail.html', context)

@login_required
def post_create(request):
    """Create new blog post."""
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.slug = slugify(post.title)
            post.save()
            form.save_m2m()  # Save many-to-many relationships
            messages.success(request, 'Post created successfully!')
            return redirect('post_detail', slug=post.slug)
    else:
        form = PostForm()
    
    return render(request, 'blog/post_form.html', {'form': form, 'title': 'Create Post'})

# Class-based views
class PostListView(ListView):
    """Generic list view for posts."""
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 10
    
    def get_queryset(self):
        return Post.objects.filter(status='published').select_related('author', 'category')

class PostDetailView(DetailView):
    """Generic detail view for posts."""
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'
    
    def get_queryset(self):
        return Post.objects.filter(status='published')

class PostCreateView(LoginRequiredMixin, CreateView):
    """Generic create view for posts."""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.slug = slugify(form.instance.title)
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UpdateView):
    """Generic update view for posts."""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    
    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)

class PostDeleteView(LoginRequiredMixin, DeleteView):
    """Generic delete view for posts."""
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('post_list')
    
    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)

# API views for AJAX requests
def api_post_like(request, post_id):
    """AJAX endpoint to like/unlike a post."""
    if request.method == 'POST' and request.user.is_authenticated:
        post = get_object_or_404(Post, id=post_id)
        # Implement like functionality here
        return JsonResponse({'status': 'success', 'liked': True})
    return JsonResponse({'status': 'error'}, status=400)
```

### Django Forms

```python
# blog/forms.py
from django import forms
from django.core.exceptions import ValidationError
from .models import Post, Comment, Category, Tag

class PostForm(forms.ModelForm):
    """Form for creating and editing posts."""

    class Meta:
        model = Post
        fields = ['title', 'content', 'excerpt', 'category', 'tags', 'status', 'featured_image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter post title'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 15,
                'placeholder': 'Write your post content here...'
            }),
            'excerpt': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Brief excerpt (optional)'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'tags': forms.CheckboxSelectMultiple(),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'featured_image': forms.FileInput(attrs={'class': 'form-control'})
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.all()
        self.fields['tags'].queryset = Tag.objects.all()
    
    def clean_title(self):
        title = self.cleaned_data['title']
        if len(title) < 5:
            raise ValidationError('Title must be at least 5 characters long.')
        return title
    
    def clean_content(self):
        content = self.cleaned_data['content']
        if len(content) < 50:
            raise ValidationError('Content must be at least 50 characters long.')
        return content

class CommentForm(forms.ModelForm):
    """Form for posting comments."""
    
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write your comment here...'
            })
        }
    
    def clean_content(self):
        content = self.cleaned_data['content']
        if len(content) < 10:
            raise ValidationError('Comment must be at least 10 characters long.')
        return content

class SearchForm(forms.Form):
    """Form for searching posts."""
    query = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search posts...',
            'name': 'search'
        })
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="All Categories",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
```

### Django URLs and Routing

```python
# myproject/urls.py (main project URLs)
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('api/', include('blog.api_urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# blog/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    path('create/', views.post_create, name='post_create'),
    path('post/<slug:slug>/edit/', views.PostUpdateView.as_view(), name='post_edit'),
    path('post/<slug:slug>/delete/', views.PostDeleteView.as_view(), name='post_delete'),
    path('category/<slug:category_slug>/', views.post_list, name='posts_by_category'),
    path('tag/<slug:tag_slug>/', views.posts_by_tag, name='posts_by_tag'),
]

# blog/api_urls.py (API routes)
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import PostViewSet, CommentViewSet

router = DefaultRouter()
router.register(r'posts', PostViewSet)
router.register(r'comments', CommentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('posts/<int:post_id>/like/', views.api_post_like, name='api_post_like'),
]
```

## 💻 Hands-On Examples

### Example 1: Complete Flask Blog Application

```python
# app.py - Complete Flask blog with authentication
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import datetime
import sqlite3
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Database initialization
def init_db():
    conn = sqlite3.connect('blog.db')
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            is_admin BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Posts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            author_id INTEGER NOT NULL,
            image_filename TEXT,
            views INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (author_id) REFERENCES users (id)
        )
    ''')
    
    # Comments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id INTEGER NOT NULL,
            author_id INTEGER NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (post_id) REFERENCES posts (id),
            FOREIGN KEY (author_id) REFERENCES users (id)
        )
    ''')
    
    conn.commit()
    conn.close()

# Authentication decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        
        conn = sqlite3.connect('blog.db')
        cursor = conn.cursor()
        cursor.execute('SELECT is_admin FROM users WHERE id = ?', (session['user_id'],))
        user = cursor.fetchone()
        conn.close()
        
        if not user or not user[0]:
            flash('Admin access required.', 'danger')
            return redirect(url_for('index'))
        
        return f(*args, **kwargs)
    return decorated_function

# Database helper functions
def get_user_by_username(username):
    conn = sqlite3.connect('blog.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    conn.close()
    return user

def create_user(username, email, password):
    conn = sqlite3.connect('blog.db')
    cursor = conn.cursor()
    password_hash = generate_password_hash(password)
    try:
        cursor.execute(
            'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
            (username, email, password_hash)
        )
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return user_id
    except sqlite3.IntegrityError:
        conn.close()
        return None

def get_posts(limit=None):
    conn = sqlite3.connect('blog.db')
    cursor = conn.cursor()
    query = '''
        SELECT p.*, u.username 
        FROM posts p 
        JOIN users u ON p.author_id = u.id 
        ORDER BY p.created_at DESC
    '''
    if limit:
        query += f' LIMIT {limit}'
    
    cursor.execute(query)
    posts = cursor.fetchall()
    conn.close()
    return posts

def get_post_by_id(post_id):
    conn = sqlite3.connect('blog.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT p.*, u.username 
        FROM posts p 
        JOIN users u ON p.author_id = u.id 
        WHERE p.id = ?
    ''', (post_id,))
    post = cursor.fetchone()
    conn.close()
    return post

# Routes
@app.route('/')
def index():
    posts = get_posts(limit=10)
    return render_template('index.html', posts=posts)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not all([username, email, password, confirm_password]):
            flash('All fields are required.', 'danger')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long.', 'danger')
            return render_template('register.html')
        
        # Create user
        user_id = create_user(username, email, password)
        if user_id:
            session['user_id'] = user_id
            session['username'] = username
            flash('Registration successful!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Username or email already exists.', 'danger')
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = get_user_by_username(username)
        if user and check_password_hash(user[3], password):
            session['user_id'] = user[0]
            session['username'] = user[1]
            session['is_admin'] = bool(user[4])
            flash('Login successful!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password.', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/post/<int:post_id>')
def post_detail(post_id):
    post = get_post_by_id(post_id)
    if not post:
        flash('Post not found.', 'danger')
        return redirect(url_for('index'))
    
    # Increment view count
    conn = sqlite3.connect('blog.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE posts SET views = views + 1 WHERE id = ?', (post_id,))
    conn.commit()
    
    # Get comments
    cursor.execute('''
        SELECT c.*, u.username 
        FROM comments c 
        JOIN users u ON c.author_id = u.id 
        WHERE c.post_id = ? 
        ORDER BY c.created_at ASC
    ''', (post_id,))
    comments = cursor.fetchall()
    conn.close()
    
    return render_template('post_detail.html', post=post, comments=comments)

@app.route('/create_post', methods=['GET', 'POST'])
@login_required
def create_post():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        
        if not all([title, content]):
            flash('Title and content are required.', 'danger')
            return render_template('create_post.html')
        
        # Handle file upload
        image_filename = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename:
                filename = secure_filename(file.filename)
                if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
                    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                    image_filename = filename
        
        # Save post
        conn = sqlite3.connect('blog.db')
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO posts (title, content, author_id, image_filename) VALUES (?, ?, ?, ?)',
            (title, content, session['user_id'], image_filename)
        )
        conn.commit()
        post_id = cursor.lastrowid
        conn.close()
        
        flash('Post created successfully!', 'success')
        return redirect(url_for('post_detail', post_id=post_id))
    
    return render_template('create_post.html')

@app.route('/add_comment/<int:post_id>', methods=['POST'])
@login_required
def add_comment(post_id):
    content = request.form.get('content')
    
    if not content:
        flash('Comment content is required.', 'danger')
        return redirect(url_for('post_detail', post_id=post_id))
    
    conn = sqlite3.connect('blog.db')
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO comments (post_id, author_id, content) VALUES (?, ?, ?)',
        (post_id, session['user_id'], content)
    )
    conn.commit()
    conn.close()
    
    flash('Comment added successfully!', 'success')
    return redirect(url_for('post_detail', post_id=post_id))

# API endpoints
@app.route('/api/posts')
def api_posts():
    posts = get_posts()
    posts_data = []
    for post in posts:
        posts_data.append({
            'id': post[0],
            'title': post[1],
            'content': post[2][:200] + '...' if len(post[2]) > 200 else post[2],
            'author': post[-1],
            'views': post[4] if post[4] else 0,
            'created_at': post[5]
        })
    
    return jsonify({'posts': posts_data})

@app.route('/api/posts/<int:post_id>')
def api_post_detail(post_id):
    post = get_post_by_id(post_id)
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    post_data = {
        'id': post[0],
        'title': post[1],
        'content': post[2],
        'author': post[-1],
        'views': post[4] if post[4] else 0,
        'created_at': post[5]
    }
    
    return jsonify({'post': post_data})

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
```

### Example 2: Django REST API

```python
# blog/serializers.py
from rest_framework import serializers
from .models import Post, Comment, Category, Tag

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

class PostListSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()
    category = CategorySerializer()
    tags = TagSerializer(many=True)
    comments_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Post
        fields = [
            'id', 'title', 'slug', 'excerpt', 'author', 'category', 
            'tags', 'status', 'views_count', 'comments_count', 
            'created_at', 'updated_at'
        ]

class PostDetailSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()
    category = CategorySerializer()
    tags = TagSerializer(many=True)
    
    class Meta:
        model = Post
        fields = [
            'id', 'title', 'slug', 'content', 'excerpt', 'author', 
            'category', 'tags', 'status', 'views_count', 'created_at', 'updated_at'
        ]

class PostCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['title', 'content', 'excerpt', 'category', 'tags', 'status']
    
    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError("Title must be at least 5 characters long.")
        return value

class CommentSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()
    
    class Meta:
        model = Comment
        fields = ['id', 'content', 'author', 'created_at', 'is_approved']

# blog/api_views.py
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count
from .models import Post, Comment, Category, Tag
from .serializers import (
    PostListSerializer, PostDetailSerializer, PostCreateUpdateSerializer,
    CommentSerializer, CategorySerializer, TagSerializer
)

class PostViewSet(viewsets.ModelViewSet):
    """API viewset for blog posts."""
    
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PostListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return PostCreateUpdateSerializer
        return PostDetailSerializer
    
    def get_queryset(self):
        queryset = Post.objects.filter(status='published').select_related('author', 'category').prefetch_related('tags')
        
        # Add comments count annotation
        queryset = queryset.annotate(comments_count=Count('comments'))
        
        # Search functionality
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(title__icontains=search)
        
        # Category filter
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category__name=category)
        
        return queryset.order_by('-created_at')
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    
    @action(detail=True, methods=['post'])
    def increment_views(self, request, pk=None):
        """Increment view count for a post."""
        post = self.get_object()
        post.views_count += 1
        post.save(update_fields=['views_count'])
        return Response({'views_count': post.views_count})
    
    @action(detail=False, methods=['get'])
    def popular(self, request):
        """Get most popular posts by view count."""
        posts = self.get_queryset().order_by('-views_count')[:10]
        serializer = self.get_serializer(posts, many=True)
        return Response(serializer.data)

class CommentViewSet(viewsets.ModelViewSet):
    """API viewset for comments."""
    
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        return Comment.objects.filter(is_approved=True).select_related('author', 'post')
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
```

## 🏋️ Practice Exercises

### Exercise 1: Flask User Management
Create a Flask application with:
- User registration and login
- Profile management
- Password reset functionality
- Email verification

### Exercise 2: Django Blog API
Build a complete Django REST API for a blog with:
- CRUD operations for posts
- Comment system
- User authentication with JWT
- File upload for images
- Search and filtering

### Exercise 3: Real-time Chat Application
Create a real-time chat app using:
- Flask-SocketIO or Django Channels
- WebSocket connections
- Multiple chat rooms
- User presence indicators

### Exercise 4: E-commerce Platform
Build an e-commerce platform with:
- Product catalog
- Shopping cart functionality
- Payment integration
- Order management
- Admin dashboard

## 🎯 Mini Projects

### Project 1: Social Media Platform
Build a social media application:
- User profiles and following system
- Post creation with media upload
- Like and comment functionality
- Real-time notifications
- Activity feeds

### Project 2: Content Management System
Create a flexible CMS:
- Multi-user support with roles
- WYSIWYG editor integration
- SEO optimization features
- Plugin architecture
- Theme system

### Project 3: API Gateway Service
Develop an API gateway:
- Request routing and load balancing
- Authentication and rate limiting
- API documentation
- Monitoring and analytics
- Microservices integration

## 🔍 Common Web Development Pitfalls

1. **SQL Injection**: Always use parameterized queries or ORM
2. **Cross-Site Scripting (XSS)**: Escape user input properly
3. **Cross-Site Request Forgery (CSRF)**: Use CSRF tokens
4. **Insecure Session Management**: Use secure session configuration
5. **Unvalidated Input**: Always validate and sanitize user input
6. **Poor Error Handling**: Don't expose sensitive information in errors

## 📚 Additional Resources

- "Flask Web Development" by Miguel Grinberg
- "Django for Beginners" by William S. Vincent
- Django and Flask official documentation
- REST API design best practices
- Web security fundamentals (OWASP)

---

_This module covers the essential concepts and practical skills needed to build modern web applications and APIs using Python's most popular frameworks._
