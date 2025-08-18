# Module 15: APIs & Databases

## 🎯 Learning Objectives

By the end of this module, you will:

-   Build and consume RESTful APIs
-   Work with various database systems (SQL and NoSQL)
-   Implement database design and optimization
-   Handle API authentication and security
-   Use ORM frameworks effectively
-   Integrate external APIs and services

## 📖 Theory

### API Fundamentals

An API (Application Programming Interface) is a set of protocols and tools that allows different software applications to communicate with each other.

#### Types of APIs:

- **REST (Representational State Transfer)**: Most common web API architecture
- **GraphQL**: Query language for APIs with flexible data fetching
- **SOAP**: Protocol for exchanging structured information
- **gRPC**: High-performance RPC framework

#### REST API Principles:

1. **Stateless**: Each request contains all necessary information
2. **Client-Server Architecture**: Separation of concerns
3. **Cacheable**: Responses should be cacheable when appropriate
4. **Uniform Interface**: Consistent resource identification
5. **Layered System**: Architecture can have multiple layers

### HTTP Methods and Status Codes

```python
"""
HTTP Methods (CRUD Operations):
- GET: Retrieve data (Read)
- POST: Create new resource (Create)
- PUT: Update entire resource (Update)
- PATCH: Partial update (Update)
- DELETE: Remove resource (Delete)

Common Status Codes:
- 200 OK: Successful GET, PUT, PATCH
- 201 Created: Successful POST
- 204 No Content: Successful DELETE
- 400 Bad Request: Invalid request
- 401 Unauthorized: Authentication required
- 403 Forbidden: Access denied
- 404 Not Found: Resource doesn't exist
- 429 Too Many Requests: Rate limit exceeded
- 500 Internal Server Error: Server error
"""
```

## Building REST APIs with Flask

### Basic REST API Implementation

```python
from flask import Flask, request, jsonify, abort
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_cors import CORS
from datetime import datetime
import uuid

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///api.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db = SQLAlchemy(app)
ma = Marshmallow(app)
CORS(app)  # Enable Cross-Origin Resource Sharing

# Models
class User(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    posts = db.relationship('Post', backref='author', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<User {self.username}>'

class Post(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    author_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    
    def __repr__(self):
        return f'<Post {self.title}>'

# Schemas for serialization
class UserSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = User
        load_instance = True
        include_relationships = True
    
    posts = ma.Nested('PostSchema', many=True, exclude=['author'])

class PostSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Post
        load_instance = True
        include_relationships = True
    
    author = ma.Nested('UserSchema', exclude=['posts'])

# Initialize schemas
user_schema = UserSchema()
users_schema = UserSchema(many=True)
post_schema = PostSchema()
posts_schema = PostSchema(many=True)

# Error handlers
@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Bad request', 'message': str(error)}), 400

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found', 'message': 'Resource not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return jsonify({'error': 'Internal server error'}), 500

# API Routes

# Users endpoints
@app.route('/api/users', methods=['GET'])
def get_users():
    """Get all users with pagination."""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    users = User.query.paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    result = users_schema.dump(users.items)
    
    return jsonify({
        'users': result,
        'pagination': {
            'page': users.page,
            'pages': users.pages,
            'per_page': users.per_page,
            'total': users.total,
            'has_next': users.has_next,
            'has_prev': users.has_prev
        }
    })

@app.route('/api/users/<user_id>', methods=['GET'])
def get_user(user_id):
    """Get a specific user."""
    user = User.query.get_or_404(user_id)
    return jsonify({'user': user_schema.dump(user)})

@app.route('/api/users', methods=['POST'])
def create_user():
    """Create a new user."""
    try:
        # Validate JSON data
        if not request.json:
            abort(400, description="Request must be JSON")
        
        # Load and validate data through schema
        user_data = user_schema.load(request.json)
        
        # Check if user already exists
        existing_user = User.query.filter(
            (User.username == user_data.username) | 
            (User.email == user_data.email)
        ).first()
        
        if existing_user:
            return jsonify({'error': 'User with this username or email already exists'}), 409
        
        # Create and save user
        db.session.add(user_data)
        db.session.commit()
        
        return jsonify({
            'message': 'User created successfully',
            'user': user_schema.dump(user_data)
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to create user', 'message': str(e)}), 400

@app.route('/api/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    """Update a user."""
    user = User.query.get_or_404(user_id)
    
    try:
        if not request.json:
            abort(400, description="Request must be JSON")
        
        # Update user fields
        if 'username' in request.json:
            user.username = request.json['username']
        if 'email' in request.json:
            user.email = request.json['email']
        
        db.session.commit()
        
        return jsonify({
            'message': 'User updated successfully',
            'user': user_schema.dump(user)
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to update user', 'message': str(e)}), 400

@app.route('/api/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete a user."""
    user = User.query.get_or_404(user_id)
    
    try:
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({'message': 'User deleted successfully'}), 204
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to delete user', 'message': str(e)}), 400

# Posts endpoints
@app.route('/api/posts', methods=['GET'])
def get_posts():
    """Get all posts with filtering and sorting."""
    # Query parameters
    author_id = request.args.get('author_id')
    search = request.args.get('search')
    sort_by = request.args.get('sort_by', 'created_at')
    order = request.args.get('order', 'desc')
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # Build query
    query = Post.query
    
    if author_id:
        query = query.filter(Post.author_id == author_id)
    
    if search:
        query = query.filter(
            Post.title.contains(search) | 
            Post.content.contains(search)
        )
    
    # Sorting
    if order == 'desc':
        query = query.order_by(getattr(Post, sort_by).desc())
    else:
        query = query.order_by(getattr(Post, sort_by))
    
    # Pagination
    posts = query.paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return jsonify({
        'posts': posts_schema.dump(posts.items),
        'pagination': {
            'page': posts.page,
            'pages': posts.pages,
            'per_page': posts.per_page,
            'total': posts.total
        }
    })

@app.route('/api/posts/<post_id>', methods=['GET'])
def get_post(post_id):
    """Get a specific post."""
    post = Post.query.get_or_404(post_id)
    return jsonify({'post': post_schema.dump(post)})

@app.route('/api/posts', methods=['POST'])
def create_post():
    """Create a new post."""
    try:
        if not request.json:
            abort(400, description="Request must be JSON")
        
        # Validate required fields
        required_fields = ['title', 'content', 'author_id']
        for field in required_fields:
            if field not in request.json:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Verify author exists
        author = User.query.get(request.json['author_id'])
        if not author:
            return jsonify({'error': 'Author not found'}), 404
        
        # Create post
        post = Post(
            title=request.json['title'],
            content=request.json['content'],
            author_id=request.json['author_id']
        )
        
        db.session.add(post)
        db.session.commit()
        
        return jsonify({
            'message': 'Post created successfully',
            'post': post_schema.dump(post)
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to create post', 'message': str(e)}), 400

# API documentation endpoint
@app.route('/api/docs')
def api_docs():
    """API documentation."""
    docs = {
        'version': '1.0.0',
        'description': 'Simple Blog API',
        'endpoints': {
            'users': {
                'GET /api/users': 'Get all users (with pagination)',
                'GET /api/users/<id>': 'Get specific user',
                'POST /api/users': 'Create new user',
                'PUT /api/users/<id>': 'Update user',
                'DELETE /api/users/<id>': 'Delete user'
            },
            'posts': {
                'GET /api/posts': 'Get all posts (with filtering)',
                'GET /api/posts/<id>': 'Get specific post',
                'POST /api/posts': 'Create new post',
                'PUT /api/posts/<id>': 'Update post',
                'DELETE /api/posts/<id>': 'Delete post'
            }
        }
    }
    return jsonify(docs)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
```

### API Authentication and Security

```python
from flask import Flask, request, jsonify, g
from flask_httpauth import HTTPTokenAuth, HTTPBasicAuth
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import jwt
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'

# Authentication methods
auth_token = HTTPTokenAuth('Bearer')
auth_basic = HTTPBasicAuth()

# Mock user database
users = {
    'admin': generate_password_hash('password123'),
    'user1': generate_password_hash('userpass')
}

# Token storage (use Redis or database in production)
valid_tokens = set()

class JWTAuth:
    """JWT Authentication helper."""
    
    @staticmethod
    def generate_token(user_id, expires_in=3600):
        """Generate JWT token."""
        payload = {
            'user_id': user_id,
            'exp': datetime.utcnow() + timedelta(seconds=expires_in),
            'iat': datetime.utcnow()
        }
        return jwt.encode(payload, app.config['SECRET_KEY'], algorithm='HS256')
    
    @staticmethod
    def verify_token(token):
        """Verify JWT token."""
        try:
            payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            return payload['user_id']
        except jwt.ExpiredSignatureError:
            return None  # Token expired
        except jwt.InvalidTokenError:
            return None  # Invalid token

@auth_basic.verify_password
def verify_password(username, password):
    """Verify basic authentication."""
    if username in users and check_password_hash(users[username], password):
        g.current_user = username
        return True
    return False

@auth_token.verify_token
def verify_token(token):
    """Verify Bearer token."""
    user_id = JWTAuth.verify_token(token)
    if user_id:
        g.current_user = user_id
        return True
    return False

# Rate limiting decorator
from collections import defaultdict
from time import time

class RateLimiter:
    def __init__(self):
        self.clients = defaultdict(list)
    
    def is_allowed(self, client_id, max_requests=10, window=60):
        """Check if client is within rate limit."""
        now = time()
        # Clean old requests
        self.clients[client_id] = [req_time for req_time in self.clients[client_id] 
                                  if now - req_time < window]
        
        # Check limit
        if len(self.clients[client_id]) >= max_requests:
            return False
        
        # Add current request
        self.clients[client_id].append(now)
        return True

rate_limiter = RateLimiter()

def rate_limit(max_requests=10, window=60):
    """Rate limiting decorator."""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            client_ip = request.remote_addr
            if not rate_limiter.is_allowed(client_ip, max_requests, window):
                return jsonify({'error': 'Rate limit exceeded'}), 429
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# Authentication routes
@app.route('/api/login', methods=['POST'])
@rate_limit(max_requests=5, window=300)  # 5 attempts per 5 minutes
def login():
    """Login endpoint."""
    if not request.json:
        return jsonify({'error': 'Request must be JSON'}), 400
    
    username = request.json.get('username')
    password = request.json.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    if username in users and check_password_hash(users[username], password):
        token = JWTAuth.generate_token(username)
        valid_tokens.add(token)
        
        return jsonify({
            'message': 'Login successful',
            'token': token,
            'expires_in': 3600
        })
    
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/api/logout', methods=['POST'])
@auth_token.login_required
def logout():
    """Logout endpoint."""
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    if token in valid_tokens:
        valid_tokens.remove(token)
    
    return jsonify({'message': 'Logged out successfully'})

# Protected routes
@app.route('/api/protected')
@auth_token.login_required
@rate_limit(max_requests=100, window=3600)  # 100 requests per hour
def protected():
    """Protected endpoint requiring authentication."""
    return jsonify({
        'message': f'Hello {g.current_user}',
        'data': 'This is protected data'
    })

@app.route('/api/admin')
@auth_token.login_required
def admin_only():
    """Admin-only endpoint."""
    if g.current_user != 'admin':
        return jsonify({'error': 'Admin access required'}), 403
    
    return jsonify({
        'message': 'Admin area',
        'users': list(users.keys()),
        'active_tokens': len(valid_tokens)
    })

# API key authentication
API_KEYS = {
    'client1': 'api-key-123',
    'client2': 'api-key-456'
}

def require_api_key(f):
    """API key authentication decorator."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not api_key or api_key not in API_KEYS.values():
            return jsonify({'error': 'Valid API key required'}), 401
        
        # Find client name
        g.api_client = next((client for client, key in API_KEYS.items() if key == api_key), None)
        return f(*args, **kwargs)
    return decorated_function

@app.route('/api/external')
@require_api_key
@rate_limit(max_requests=1000, window=3600)
def external_api():
    """External API endpoint requiring API key."""
    return jsonify({
        'message': f'Hello {g.api_client}',
        'data': 'External API data'
    })
```

## Database Integration

### SQL Databases with SQLAlchemy

```python
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import sqlite3

# Database setup
DATABASE_URL = "sqlite:///blog.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Association table for many-to-many relationship
post_tags = Table('post_tags', Base.metadata,
    Column('post_id', Integer, ForeignKey('posts.id')),
    Column('tag_id', Integer, ForeignKey('tags.id'))
)

# Models
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    posts = relationship("Post", back_populates="author", cascade="all, delete-orphan")
    comments = relationship("Comment", back_populates="author")

class Category(Base):
    __tablename__ = 'categories'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    posts = relationship("Post", back_populates="category")

class Tag(Base):
    __tablename__ = 'tags'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    posts = relationship("Post", secondary=post_tags, back_populates="tags")

class Post(Base):
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    author_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'))
    
    # Relationships
    author = relationship("User", back_populates="posts")
    category = relationship("Category", back_populates="posts")
    tags = relationship("Tag", secondary=post_tags, back_populates="posts")
    comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")

class Comment(Base):
    __tablename__ = 'comments'
    
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    post_id = Column(Integer, ForeignKey('posts.id'), nullable=False)
    author_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    parent_id = Column(Integer, ForeignKey('comments.id'))
    
    # Relationships
    post = relationship("Post", back_populates="comments")
    author = relationship("User", back_populates="comments")
    parent = relationship("Comment", remote_side=[id])

# Database operations class
class DatabaseManager:
    def __init__(self, database_url):
        self.engine = create_engine(database_url)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        Base.metadata.create_all(bind=self.engine)
    
    def get_session(self):
        """Get database session."""
        return self.SessionLocal()
    
    def create_user(self, username, email, password_hash):
        """Create a new user."""
        session = self.get_session()
        try:
            user = User(username=username, email=email, password_hash=password_hash)
            session.add(user)
            session.commit()
            session.refresh(user)
            return user
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()
    
    def get_user_posts(self, user_id, limit=10, offset=0):
        """Get posts by user with pagination."""
        session = self.get_session()
        try:
            posts = session.query(Post).filter(Post.author_id == user_id)\
                          .offset(offset).limit(limit).all()
            return posts
        finally:
            session.close()
    
    def create_post_with_tags(self, title, content, author_id, category_id, tag_names):
        """Create post with associated tags."""
        session = self.get_session()
        try:
            # Create post
            post = Post(title=title, content=content, author_id=author_id, category_id=category_id)
            session.add(post)
            session.flush()  # Get post ID without committing
            
            # Handle tags
            for tag_name in tag_names:
                tag = session.query(Tag).filter(Tag.name == tag_name).first()
                if not tag:
                    tag = Tag(name=tag_name)
                    session.add(tag)
                post.tags.append(tag)
            
            session.commit()
            session.refresh(post)
            return post
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()
    
    def get_posts_with_stats(self):
        """Get posts with comment counts and other stats."""
        session = self.get_session()
        try:
            from sqlalchemy import func
            
            results = session.query(
                Post.id,
                Post.title,
                Post.created_at,
                User.username.label('author_name'),
                Category.name.label('category_name'),
                func.count(Comment.id).label('comment_count')
            ).join(User, Post.author_id == User.id)\
             .outerjoin(Category, Post.category_id == Category.id)\
             .outerjoin(Comment, Post.id == Comment.post_id)\
             .group_by(Post.id)\
             .all()
            
            return results
        finally:
            session.close()

# Usage example
db = DatabaseManager("sqlite:///blog.db")

# Create some sample data
try:
    user = db.create_user("john_doe", "john@example.com", "hashed_password")
    print(f"Created user: {user.username}")
    
    # Create category
    session = db.get_session()
    category = Category(name="Technology", description="Tech related posts")
    session.add(category)
    session.commit()
    
    # Create post with tags
    post = db.create_post_with_tags(
        title="Python Web Development",
        content="This is a post about Python web development...",
        author_id=user.id,
        category_id=category.id,
        tag_names=["python", "web", "flask"]
    )
    print(f"Created post: {post.title}")
    
    session.close()
    
except Exception as e:
    print(f"Error: {e}")
```

### NoSQL Databases with MongoDB

```python
from pymongo import MongoClient
from datetime import datetime
import json
from bson import ObjectId

class MongoDBManager:
    def __init__(self, connection_string="mongodb://localhost:27017/", database_name="blog_db"):
        self.client = MongoClient(connection_string)
        self.db = self.client[database_name]
        self.setup_indexes()
    
    def setup_indexes(self):
        """Create database indexes for better performance."""
        # Users collection indexes
        self.db.users.create_index([("username", 1)], unique=True)
        self.db.users.create_index([("email", 1)], unique=True)
        
        # Posts collection indexes
        self.db.posts.create_index([("author_id", 1)])
        self.db.posts.create_index([("created_at", -1)])
        self.db.posts.create_index([("title", "text"), ("content", "text")])  # Text search
        
        # Comments collection indexes
        self.db.comments.create_index([("post_id", 1)])
        self.db.comments.create_index([("author_id", 1)])
    
    # User operations
    def create_user(self, username, email, password_hash):
        """Create a new user."""
        user_doc = {
            "username": username,
            "email": email,
            "password_hash": password_hash,
            "created_at": datetime.utcnow(),
            "is_active": True,
            "profile": {
                "bio": "",
                "avatar_url": "",
                "social_links": {}
            }
        }
        
        try:
            result = self.db.users.insert_one(user_doc)
            return str(result.inserted_id)
        except Exception as e:
            raise Exception(f"Failed to create user: {e}")
    
    def get_user(self, user_id):
        """Get user by ID."""
        try:
            user = self.db.users.find_one({"_id": ObjectId(user_id)})
            if user:
                user["_id"] = str(user["_id"])
            return user
        except Exception as e:
            return None
    
    def update_user_profile(self, user_id, profile_data):
        """Update user profile."""
        try:
            result = self.db.users.update_one(
                {"_id": ObjectId(user_id)},
                {"$set": {"profile": profile_data, "updated_at": datetime.utcnow()}}
            )
            return result.modified_count > 0
        except Exception as e:
            raise Exception(f"Failed to update user profile: {e}")
    
    # Post operations
    def create_post(self, title, content, author_id, tags=None, category=None):
        """Create a new post."""
        post_doc = {
            "title": title,
            "content": content,
            "author_id": ObjectId(author_id),
            "tags": tags or [],
            "category": category,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "views": 0,
            "likes": [],
            "status": "published"
        }
        
        try:
            result = self.db.posts.insert_one(post_doc)
            return str(result.inserted_id)
        except Exception as e:
            raise Exception(f"Failed to create post: {e}")
    
    def get_posts(self, limit=10, skip=0, filters=None):
        """Get posts with pagination and filtering."""
        query = filters or {}
        
        # Build aggregation pipeline
        pipeline = [
            {"$match": query},
            {"$sort": {"created_at": -1}},
            {"$skip": skip},
            {"$limit": limit},
            {
                "$lookup": {
                    "from": "users",
                    "localField": "author_id",
                    "foreignField": "_id",
                    "as": "author"
                }
            },
            {"$unwind": "$author"},
            {
                "$project": {
                    "title": 1,
                    "content": {"$substr": ["$content", 0, 200]},  # Truncate content
                    "author.username": 1,
                    "tags": 1,
                    "category": 1,
                    "created_at": 1,
                    "views": 1,
                    "likes_count": {"$size": "$likes"}
                }
            }
        ]
        
        posts = list(self.db.posts.aggregate(pipeline))
        
        # Convert ObjectIds to strings
        for post in posts:
            post["_id"] = str(post["_id"])
            post["author"]["_id"] = str(post["author"]["_id"])
        
        return posts
    
    def search_posts(self, search_query, limit=10):
        """Full-text search in posts."""
        pipeline = [
            {"$match": {"$text": {"$search": search_query}}},
            {"$sort": {"score": {"$meta": "textScore"}}},
            {"$limit": limit},
            {
                "$lookup": {
                    "from": "users",
                    "localField": "author_id",
                    "foreignField": "_id",
                    "as": "author"
                }
            },
            {"$unwind": "$author"}
        ]
        
        results = list(self.db.posts.aggregate(pipeline))
        
        for result in results:
            result["_id"] = str(result["_id"])
            result["author"]["_id"] = str(result["author"]["_id"])
        
        return results
    
    def increment_post_views(self, post_id):
        """Increment post view count."""
        try:
            result = self.db.posts.update_one(
                {"_id": ObjectId(post_id)},
                {"$inc": {"views": 1}}
            )
            return result.modified_count > 0
        except Exception as e:
            return False
    
    def like_post(self, post_id, user_id):
        """Like or unlike a post."""
        try:
            # Check if user already liked the post
            post = self.db.posts.find_one({"_id": ObjectId(post_id)})
            if not post:
                return False
            
            user_obj_id = ObjectId(user_id)
            if user_obj_id in post.get("likes", []):
                # Unlike the post
                result = self.db.posts.update_one(
                    {"_id": ObjectId(post_id)},
                    {"$pull": {"likes": user_obj_id}}
                )
                return {"action": "unliked", "success": result.modified_count > 0}
            else:
                # Like the post
                result = self.db.posts.update_one(
                    {"_id": ObjectId(post_id)},
                    {"$addToSet": {"likes": user_obj_id}}
                )
                return {"action": "liked", "success": result.modified_count > 0}
        except Exception as e:
            return {"action": "error", "success": False, "message": str(e)}
    
    # Comment operations
    def create_comment(self, post_id, author_id, content, parent_id=None):
        """Create a new comment."""
        comment_doc = {
            "post_id": ObjectId(post_id),
            "author_id": ObjectId(author_id),
            "content": content,
            "parent_id": ObjectId(parent_id) if parent_id else None,
            "created_at": datetime.utcnow(),
            "likes": [],
            "is_approved": True
        }
        
        try:
            result = self.db.comments.insert_one(comment_doc)
            return str(result.inserted_id)
        except Exception as e:
            raise Exception(f"Failed to create comment: {e}")
    
    def get_post_comments(self, post_id):
        """Get all comments for a post with nested structure."""
        pipeline = [
            {"$match": {"post_id": ObjectId(post_id)}},
            {"$sort": {"created_at": 1}},
            {
                "$lookup": {
                    "from": "users",
                    "localField": "author_id",
                    "foreignField": "_id",
                    "as": "author"
                }
            },
            {"$unwind": "$author"},
            {
                "$project": {
                    "content": 1,
                    "created_at": 1,
                    "parent_id": 1,
                    "author.username": 1,
                    "likes_count": {"$size": "$likes"}
                }
            }
        ]
        
        comments = list(self.db.comments.aggregate(pipeline))
        
        # Convert ObjectIds and organize nested comments
        comment_dict = {}
        root_comments = []
        
        for comment in comments:
            comment["_id"] = str(comment["_id"])
            comment["replies"] = []
            comment_dict[comment["_id"]] = comment
            
            if comment["parent_id"]:
                parent_id = str(comment["parent_id"])
                if parent_id in comment_dict:
                    comment_dict[parent_id]["replies"].append(comment)
            else:
                root_comments.append(comment)
        
        return root_comments
    
    # Analytics and aggregation
    def get_post_analytics(self, author_id=None):
        """Get post analytics."""
        match_stage = {}
        if author_id:
            match_stage["author_id"] = ObjectId(author_id)
        
        pipeline = [
            {"$match": match_stage},
            {
                "$group": {
                    "_id": None,
                    "total_posts": {"$sum": 1},
                    "total_views": {"$sum": "$views"},
                    "total_likes": {"$sum": {"$size": "$likes"}},
                    "avg_views": {"$avg": "$views"},
                    "most_viewed": {"$max": "$views"}
                }
            }
        ]
        
        result = list(self.db.posts.aggregate(pipeline))
        return result[0] if result else None
    
    def get_trending_tags(self, limit=10):
        """Get most popular tags."""
        pipeline = [
            {"$unwind": "$tags"},
            {"$group": {"_id": "$tags", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}},
            {"$limit": limit}
        ]
        
        return list(self.db.posts.aggregate(pipeline))

# Usage example
if __name__ == "__main__":
    # Initialize MongoDB manager
    mongo_db = MongoDBManager()
    
    try:
        # Create a user
        user_id = mongo_db.create_user(
            username="john_doe",
            email="john@example.com",
            password_hash="hashed_password_here"
        )
        print(f"Created user with ID: {user_id}")
        
        # Create a post
        post_id = mongo_db.create_post(
            title="Introduction to MongoDB",
            content="MongoDB is a popular NoSQL database...",
            author_id=user_id,
            tags=["mongodb", "database", "nosql"],
            category="Technology"
        )
        print(f"Created post with ID: {post_id}")
        
        # Add a comment
        comment_id = mongo_db.create_comment(
            post_id=post_id,
            author_id=user_id,
            content="Great post about MongoDB!"
        )
        print(f"Created comment with ID: {comment_id}")
        
        # Get posts
        posts = mongo_db.get_posts(limit=5)
        print(f"Retrieved {len(posts)} posts")
        
        # Get analytics
        analytics = mongo_db.get_post_analytics()
        print(f"Post analytics: {analytics}")
        
    except Exception as e:
        print(f"Error: {e}")
```

## 💻 Hands-On Examples

### Example 1: Complete REST API with Authentication

```python
from flask import Flask, request, jsonify, g
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import jwt
import uuid

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///complete_api.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Models
class User(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def generate_token(self, expires_in=3600):
        payload = {
            'user_id': self.id,
            'exp': datetime.utcnow() + timedelta(seconds=expires_in)
        }
        return jwt.encode(payload, app.config['SECRET_KEY'], algorithm='HS256')
    
    @staticmethod
    def verify_token(token):
        try:
            payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            return User.query.get(payload['user_id'])
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
            return None

class Task(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    completed = db.Column(db.Boolean, default=False)
    priority = db.Column(db.String(10), default='medium')  # low, medium, high
    due_date = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'priority': self.priority,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

# Authentication decorator
def token_required(f):
    def decorator(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            token = token.split(' ')[1]  # Remove 'Bearer ' prefix
        except IndexError:
            return jsonify({'message': 'Invalid token format'}), 401
        
        user = User.verify_token(token)
        if not user:
            return jsonify({'message': 'Invalid or expired token'}), 401
        
        g.current_user = user
        return f(*args, **kwargs)
    
    decorator.__name__ = f.__name__
    return decorator

# Routes
@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if not data or not all(k in data for k in ('username', 'email', 'password')):
        return jsonify({'message': 'Missing required fields'}), 400
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message': 'Username already exists'}), 409
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already registered'}), 409
    
    user = User(username=data['username'], email=data['email'])
    user.set_password(data['password'])
    
    db.session.add(user)
    db.session.commit()
    
    token = user.generate_token()
    
    return jsonify({
        'message': 'User registered successfully',
        'token': token,
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email
        }
    }), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    
    if not data or not all(k in data for k in ('username', 'password')):
        return jsonify({'message': 'Username and password required'}), 400
    
    user = User.query.filter_by(username=data['username']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'message': 'Invalid credentials'}), 401
    
    token = user.generate_token()
    
    return jsonify({
        'message': 'Login successful',
        'token': token,
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email
        }
    })

@app.route('/api/tasks', methods=['GET'])
@token_required
def get_tasks():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    completed = request.args.get('completed')
    priority = request.args.get('priority')
    
    query = Task.query.filter_by(user_id=g.current_user.id)
    
    if completed is not None:
        query = query.filter_by(completed=completed.lower() == 'true')
    
    if priority:
        query = query.filter_by(priority=priority)
    
    tasks = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'tasks': [task.to_dict() for task in tasks.items],
        'pagination': {
            'page': tasks.page,
            'pages': tasks.pages,
            'per_page': tasks.per_page,
            'total': tasks.total
        }
    })

@app.route('/api/tasks', methods=['POST'])
@token_required
def create_task():
    data = request.get_json()
    
    if not data or 'title' not in data:
        return jsonify({'message': 'Title is required'}), 400
    
    task = Task(
        title=data['title'],
        description=data.get('description', ''),
        priority=data.get('priority', 'medium'),
        user_id=g.current_user.id
    )
    
    if 'due_date' in data:
        try:
            task.due_date = datetime.fromisoformat(data['due_date'])
        except ValueError:
            return jsonify({'message': 'Invalid due_date format'}), 400
    
    db.session.add(task)
    db.session.commit()
    
    return jsonify({
        'message': 'Task created successfully',
        'task': task.to_dict()
    }), 201

@app.route('/api/tasks/<task_id>', methods=['GET'])
@token_required
def get_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=g.current_user.id).first()
    
    if not task:
        return jsonify({'message': 'Task not found'}), 404
    
    return jsonify({'task': task.to_dict()})

@app.route('/api/tasks/<task_id>', methods=['PUT'])
@token_required
def update_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=g.current_user.id).first()
    
    if not task:
        return jsonify({'message': 'Task not found'}), 404
    
    data = request.get_json()
    
    if 'title' in data:
        task.title = data['title']
    if 'description' in data:
        task.description = data['description']
    if 'completed' in data:
        task.completed = data['completed']
    if 'priority' in data:
        task.priority = data['priority']
    if 'due_date' in data:
        if data['due_date']:
            try:
                task.due_date = datetime.fromisoformat(data['due_date'])
            except ValueError:
                return jsonify({'message': 'Invalid due_date format'}), 400
        else:
            task.due_date = None
    
    db.session.commit()
    
    return jsonify({
        'message': 'Task updated successfully',
        'task': task.to_dict()
    })

@app.route('/api/tasks/<task_id>', methods=['DELETE'])
@token_required
def delete_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=g.current_user.id).first()
    
    if not task:
        return jsonify({'message': 'Task not found'}), 404
    
    db.session.delete(task)
    db.session.commit()
    
    return jsonify({'message': 'Task deleted successfully'})

@app.route('/api/tasks/stats', methods=['GET'])
@token_required
def get_task_stats():
    total_tasks = Task.query.filter_by(user_id=g.current_user.id).count()
    completed_tasks = Task.query.filter_by(user_id=g.current_user.id, completed=True).count()
    overdue_tasks = Task.query.filter(
        Task.user_id == g.current_user.id,
        Task.due_date < datetime.utcnow(),
        Task.completed == False
    ).count()
    
    priority_stats = db.session.query(Task.priority, db.func.count(Task.id))\
                              .filter_by(user_id=g.current_user.id)\
                              .group_by(Task.priority).all()
    
    return jsonify({
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': total_tasks - completed_tasks,
        'overdue_tasks': overdue_tasks,
        'completion_rate': round((completed_tasks / total_tasks * 100), 2) if total_tasks > 0 else 0,
        'priority_distribution': dict(priority_stats)
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
```

## 🏋️ Practice Exercises

### Exercise 1: API Rate Limiting
Implement a comprehensive rate limiting system with:
- Different limits for different endpoints
- User-based and IP-based limiting
- Redis backend for distributed systems
- Rate limit headers in responses

### Exercise 2: Database Migration System
Create a database migration system that:
- Tracks schema changes
- Supports rollbacks
- Handles data transformations
- Works with multiple database types

### Exercise 3: API Versioning
Implement API versioning with:
- URL-based versioning
- Header-based versioning
- Backward compatibility
- Deprecation warnings

### Exercise 4: Advanced Search API
Build a search API with:
- Full-text search capabilities
- Filtering and sorting
- Faceted search
- Search suggestions and autocomplete

## 🎯 Mini Projects

### Project 1: Social Media API
Build a complete social media API:
- User management and profiles
- Post creation and interaction
- Follow/unfollow system
- Real-time notifications
- Media upload and processing

### Project 2: E-commerce API
Create a comprehensive e-commerce API:
- Product catalog management
- Shopping cart and checkout
- Order processing and tracking
- Payment integration
- Inventory management

### Project 3: Analytics Dashboard API
Develop an analytics API:
- Data ingestion endpoints
- Real-time metrics calculation
- Historical data queries
- Dashboard widgets
- Export functionality

## 🔍 Common API Development Pitfalls

1. **Poor Error Handling**: Always return consistent error responses
2. **No Input Validation**: Validate all incoming data
3. **Missing Authentication**: Secure all sensitive endpoints
4. **No Rate Limiting**: Prevent API abuse
5. **Inconsistent Naming**: Use consistent naming conventions
6. **Missing Documentation**: Document all endpoints thoroughly

## 📚 Additional Resources

- "RESTful Web APIs" by Leonard Richardson
- "Building APIs with Node.js" by Caio Ribeiro Pereira
- FastAPI and Flask-RESTful documentation
- MongoDB and PostgreSQL documentation
- API security best practices (OWASP)

---

_This module covers essential skills for building robust APIs and working with various database systems in modern applications._
