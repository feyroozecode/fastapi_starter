# FastAPI Starter

A complete, production-ready FastAPI starter application with user management, authentication, role-based authorization, and todo CRUD operations.

## Features

- 🔐 **JWT Authentication** - Secure token-based authentication
- 👥 **User Management** - Complete user registration, login, and profile management
- 🛡️ **Role-Based Authorization** - User and Admin roles with proper permissions
- 📝 **Todo CRUD** - Full CRUD operations for todo items with user ownership
- 🔄 **Password Reset** - Email-based password reset functionality
- ✅ **Input Validation** - Comprehensive data validation using Pydantic
- 🧪 **Testing** - Complete test suite with pytest
- 📊 **Database** - SQLAlchemy ORM with Alembic migrations
- 📝 **API Documentation** - Auto-generated OpenAPI/Swagger docs
- 🚀 **Production Ready** - Docker, error handling, logging, and CORS

## Quick Start

### Prerequisites

- Python 3.8+
- PostgreSQL (or SQLite for development)
- Redis (for production caching)

### Installation

1. **Clone and navigate to the project:**
```bash
git clone <your-repo>
cd fastapi_starter
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Environment setup:**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Database setup:**
```bash
# Initialize Alembic
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Initial migration"

# Run migrations
alembic upgrade head

# Create initial data (roles and admin user)
python -m app.initial_data
```

6. **Run the application:**
```bash
uvicorn app.main:app --reload
```

Visit http://localhost:8000/docs for the interactive API documentation.

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/password-reset` - Request password reset
- `POST /api/v1/auth/password-reset/confirm` - Confirm password reset

### Users
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update current user profile
- `GET /api/v1/users/` - List all users (Admin only)
- `GET /api/v1/users/{user_id}` - Get user by ID (Admin only)
- `PUT /api/v1/users/{user_id}` - Update user (Admin only)
- `DELETE /api/v1/users/{user_id}` - Delete user (Admin only)

### Todos
- `GET /api/v1/todos/` - List user's todos
- `POST /api/v1/todos/` - Create new todo
- `GET /api/v1/todos/{todo_id}` - Get todo by ID
- `PUT /api/v1/todos/{todo_id}` - Update todo
- `DELETE /api/v1/todos/{todo_id}` - Delete todo

## Testing

Run the test suite:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=app
```

## Default Admin User

A default admin user is created with:
- **Email:** admin@example.com
- **Password:** AdminPass123!

⚠️ **Change this password immediately in production!**

## Environment Variables

Key environment variables in `.env`:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/fastapi_starter
SECRET_KEY=your-secret-key-here-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## Project Structure

```
fastapi_starter/
├── app/
│   ├── api/v1/          # API routes
│   ├── core/            # Core functionality (config, security)
│   ├── crud/            # Database operations
│   ├── database/        # Database setup
│   ├── models/          # SQLAlchemy models
│   ├── schemas/         # Pydantic schemas
│   ├── main.py          # FastAPI app instance
│   └── initial_data.py  # Database initialization
├── tests/               # Test files
├── alembic/            # Database migrations
├── requirements.txt    # Dependencies
└── README.md
```

## Security Features

- Password hashing with bcrypt
- JWT token authentication
- Role-based access control
- Input validation and sanitization
- SQL injection protection via SQLAlchemy
- CORS configuration
- Rate limiting ready (add middleware)

## Production Deployment

1. **Set production environment variables**
2. **Use PostgreSQL database**
3. **Configure email service**
4. **Set up Redis for caching**
5. **Use proper secret key**
6. **Enable HTTPS**
7. **Set up monitoring and logging**

## License

MIT License - feel free to use this starter for any project!