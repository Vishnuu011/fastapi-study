# Blog API - FastAPI Backend

A modern, production-ready RESTful API for a blogging platform built with **FastAPI**. This application provides user authentication, blog post management, and pagination features with comprehensive logging and error handling.

**Live API:** https://fastapi-study-ozgc.onrender.com

---

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Authentication](#authentication)
- [Endpoints](#endpoints)
- [Usage Examples](#usage-examples)
- [Error Handling](#error-handling)
- [Logging](#logging)
- [Contributing](#contributing)
- [License](#license)

---

## ✨ Features

- **User Management**
  - User registration with email validation
  - Secure login with JWT token-based authentication
  - Role-based access (user/admin)
  - Password hashing using bcrypt with Argon2

- **Blog Management**
  - Create, read, update, and delete blog posts
  - Automatic URL slug generation
  - Pagination support with configurable limits
  - Author-based access control
  - Timestamps (created_at, updated_at)

- **Security & Validation**
  - CORS middleware enabled
  - Input validation using Pydantic
  - Password strength validation
  - Email validation
  - JWT token authentication

- **Developer Experience**
  - Comprehensive error handling
  - Custom exception classes
  - Structured logging
  - Interactive API documentation (Swagger UI)
  - Environment-based configuration

---

## 🛠️ Technology Stack

- **Framework:** FastAPI
- **Web Server:** Uvicorn
- **Database:** PostgreSQL with SQLAlchemy ORM
- **Authentication:** JWT (via python-jose)
- **Password Hashing:** Argon2-cffi with passlib
- **Validation:** Pydantic (with email validation via EmailStr)
- **Database Migrations:** Alembic
- **Testing:** pytest, pytest-asyncio, pytest-cov
- **HTTP Client:** httpx

---

## 📁 Project Structure

```
fastapi-study/
├── main.py                 # Application entry point
├── requirements.txt        # Project dependencies
├── dockerfile              # Docker configuration
├── README.md              # Project documentation
├── logs/                  # Application logs directory
├── src/
│   ├── __init__.py
│   ├── config/            # Configuration & validators
│   │   ├── config.py
│   │   └── validaters.py
│   ├── database/          # Database configuration
│   │   ├── base.py
│   │   ├── sessionmaker.py
│   │   └── engine setup
│   ├── models/            # SQLAlchemy models
│   │   ├── userModel.py
│   │   └── blogModel.py
│   ├── schemas/           # Pydantic schemas
│   │   ├── userShema.py
│   │   └── blogShema.py
│   ├── routers/           # API route handlers
│   │   ├── userRouters.py
│   │   └── blogRouters.py
│   ├── helpers/           # Utility functions
│   │   ├── deps.py        # Dependency injection
│   │   └── security.py    # Security utilities
│   ├── logger/            # Logging configuration
│   │   └── custom_logger.py
│   └── excptions/         # Custom exceptions
│       └── custom_exceptions.py
```

---

## 🚀 Installation

### Prerequisites

- Python 3.8+
- PostgreSQL
- pip or conda

### Steps

1. **Clone the repository**

   ```bash
   git clone <your-repo-url>
   cd fastapi-study
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**

   **On Windows:**

   ```bash
   .venv\Scripts\activate
   ```

   **On macOS/Linux:**

   ```bash
   source .venv/bin/activate
   ```

4. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**

   Create a `.env` file in the root directory:

   ```env
   DATABASE_URL=postgresql://user:password@localhost/dbname
   SECRET_KEY=your-secret-key-here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

6. **Initialize the database**
   ```bash
   python -c "from src.database.base import Base; from src.database.sessionmaker import engine; Base.metadata.create_all(bind=engine)"
   ```

---

## ⚙️ Configuration

All configuration is managed through environment variables. Create a `.env` file with:

```env
# Database
DATABASE_URL=postgresql://username:password@localhost:5432/blog_db

# Security
SECRET_KEY=your-random-secret-key-min-32-chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Logging
LOG_LEVEL=INFO
```

Generate a secure secret key:

```bash
openssl rand -hex 32
```

---

## ▶️ Running the Application

### Development Server

```bash
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`

### Production Server

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Interactive API Documentation

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## 📚 API Documentation

### Base URL

```
https://fastapi-study-ozgc.onrender.com
```

---

## 🔐 Authentication

The API uses **JWT (JSON Web Tokens)** for authentication.

### Token Format

```
Authorization: Bearer <access_token>
```

### Token Claims

- `user_id` - User ID
- `sub` - User email (subject)
- `exp` - Expiration time

---

## 🔌 Endpoints

### Authentication Endpoints

#### 1. Register User

```http
POST /api/v1/users/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePassword123"
}
```

**Response (201 Created):**

```json
{
  "id": 1,
  "email": "user@example.com",
  "role": "user",
  "created_at": "2024-03-26T10:30:00Z",
  "updated_at": "2024-03-26T10:30:00Z"
}
```

**Validation Rules:**

- Email must be a valid email format
- Password must be at least 6 characters long

---

#### 2. Login User

```http
POST /api/v1/users/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePassword123"
}
```

**Response (200 OK):**

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_id": 1,
  "email": "user@example.com",
  "role": "user"
}
```

**Error Responses:**

- `401 Unauthorized` - Invalid email or password
- `404 Not Found` - User not found

---

### Blog Endpoints

#### 3. Get All Blogs (Paginated)

```http
GET /api/v1/blogs/blogs?skip=0&limit=10
```

**Query Parameters:**

- `skip` (integer, default: 0) - Number of items to skip
- `limit` (integer, default: 10, max: 100) - Number of items to return

**Response (200 OK):**

```json
{
  "total": 25,
  "items": [
    {
      "id": 1,
      "title": "Getting Started with FastAPI",
      "slug": "getting-started-with-fastapi",
      "content": "FastAPI is a modern web framework...",
      "created_at": "2024-03-20T08:00:00Z",
      "updated_at": "2024-03-20T08:00:00Z"
    }
  ],
  "skip": 0,
  "limit": 10,
  "has_more": true
}
```

---

#### 4. Create Blog Post ⚠️ (Requires Authentication)

```http
POST /api/v1/blogs/blogs
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "title": "My First Blog",
  "content": "This is the content of my first blog post..."
}
```

**Request Body:**

- `title` (string, required) - 1-100 characters
- `content` (string, required) - At least 1 character

**Response (201 Created):**

```json
{
  "id": 1,
  "title": "My First Blog",
  "slug": "my-first-blog",
  "content": "This is the content of my first blog post...",
  "created_at": "2024-03-26T10:30:00Z",
  "updated_at": "2024-03-26T10:30:00Z"
}
```

**Error Responses:**

- `401 Unauthorized` - Missing or invalid token
- `422 Unprocessable Entity` - Invalid input

---

#### 5. Update Blog Post ⚠️ (Requires Authentication)

```http
PUT /api/v1/blogs/blogs/{blog_id}
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "title": "Updated Title",
  "content": "Updated content..."
}
```

**Path Parameters:**

- `blog_id` (integer, required) - The ID of the blog to update

**Response (200 OK):**

```json
{
  "id": 1,
  "title": "Updated Title",
  "slug": "updated-title",
  "content": "Updated content...",
  "created_at": "2024-03-26T10:30:00Z",
  "updated_at": "2024-03-26T11:45:00Z"
}
```

**Error Responses:**

- `401 Unauthorized` - Missing token or not the author
- `404 Not Found` - Blog not found
- `403 Forbidden` - Not authorized to update this blog

---

#### 6. Delete Blog Post ⚠️ (Requires Authentication)

```http
DELETE /api/v1/blogs/blogs/{blog_id}
Authorization: Bearer <access_token>
```

**Path Parameters:**

- `blog_id` (integer, required) - The ID of the blog to delete

**Response (200 OK):**

```json
{
  "message": "Blog deleted successfully",
  "deleted_blog": {
    "id": 1,
    "title": "My First Blog",
    "slug": "my-first-blog",
    "content": "This is the content of my first blog post...",
    "created_at": "2024-03-26T10:30:00Z",
    "updated_at": "2024-03-26T10:30:00Z"
  }
}
```

**Error Responses:**

- `401 Unauthorized` - Missing token or not the author
- `404 Not Found` - Blog not found

---

## 💡 Usage Examples

### cURL Examples

**Register a new user:**

```bash
curl -X POST "https://fastapi-study-ozgc.onrender.com/api/v1/users/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "Password123"
  }'
```

**Login user:**

```bash
curl -X POST "https://fastapi-study-ozgc.onrender.com/api/v1/users/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "Password123"
  }'
```

**Create a blog post:**

```bash
curl -X POST "https://fastapi-study-ozgc.onrender.com/api/v1/blogs/blogs" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "FastAPI Tutorial",
    "content": "Learn FastAPI from scratch..."
  }'
```

**Get all blogs with pagination:**

```bash
curl "https://fastapi-study-ozgc.onrender.com/api/v1/blogs/blogs?skip=0&limit=5"
```

---

### Python Example

```python
import requests

BASE_URL = "https://fastapi-study-ozgc.onrender.com"

# Register
register_response = requests.post(
    f"{BASE_URL}/api/v1/users/register",
    json={
        "email": "user@example.com",
        "password": "SecurePass123"
    }
)
print(register_response.json())

# Login
login_response = requests.post(
    f"{BASE_URL}/api/v1/users/login",
    json={
        "email": "user@example.com",
        "password": "SecurePass123"
    }
)
token = login_response.json()["access_token"]

# Create blog
headers = {"Authorization": f"Bearer {token}"}
blog_response = requests.post(
    f"{BASE_URL}/api/v1/blogs/blogs",
    json={
        "title": "My Amazing Blog",
        "content": "This is my first blog post..."
    },
    headers=headers
)
print(blog_response.json())
```

---

## ⚠️ Error Handling

The API returns structured error responses:

### Error Response Format

```json
{
  "detail": "Error message describing what went wrong"
}
```

### Common HTTP Status Codes

- **200 OK** - Request successful
- **201 Created** - Resource successfully created
- **400 Bad Request** - Invalid input
- **401 Unauthorized** - Authentication required or failed
- **403 Forbidden** - Insufficient permissions
- **404 Not Found** - Resource not found
- **409 Conflict** - Resource already exists
- **422 Unprocessable Entity** - Validation error
- **500 Internal Server Error** - Server error

### Custom Exceptions

- `ValidationException` - Input validation failed
- `AuthenticationException` - Authentication failed
- `conflictException` - Resource conflict (e.g., duplicate email)
- `AppHTTPException` - General application errors

---

## 📝 Logging

The application uses comprehensive structured logging throughout:

- **Log Files:** Stored in the `logs/` directory
- **Log Level:** Configurable via `LOG_LEVEL` environment variable
- **Format:** Structured JSON logging for better monitoring

### Logged Events

- Application startup/shutdown
- User registration and login attempts
- Blog creation, updates, and deletions
- Authentication failures
- Database errors
- Request processing times

---

## 🐳 Docker

Build and run using Docker:

```bash
# Build the image
docker build -t blog-api .

# Run the container
docker run -p 8000:8000 \
  -e DATABASE_URL=postgresql://user:pass@host/db \
  -e SECRET_KEY=your-secret-key \
  blog-api
```

---

## 🧪 Testing

Run tests using pytest:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_users.py -v
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📞 Support

For issues, questions, or suggestions, please open an issue on the GitHub repository.

---

**Created with ❤️ using FastAPI**
