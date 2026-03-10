# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**FastSoyAdmin** is a modern admin template built with FastAPI (backend) and Vue3/Vite5/TypeScript (frontend), using Tortoise ORM for database operations and Redis for caching.

## Technology Stack

**Backend:**
- FastAPI with uvicorn
- Tortoise ORM (SQLite database)
- Aerich for migrations
- Redis for caching
- Pydantic for data validation

**Frontend:**
- Vue 3 with TypeScript
- Vite 6 for build tooling
- NaiveUI component library
- UnoCSS for styling
- Pnpm monorepo structure
- @elegant-router/vue for routing

## Development Commands

### Backend

```bash
# Install dependencies (choose one)
pdm install
pip install -r requirements.txt

# Run development server
pdm run run.py
python run.py

# Run with reload for development
uvicorn app:app --host 0.0.0.0 --port 10002 --reload

# Generate database migrations
aerich migrate

# Upgrade database
aerich upgrade
```

### Frontend

```bash
# Install dependencies
cd web && pnpm install

# Start development server
cd web && pnpm dev          # Uses test mode (VITE_SERVICE_BASE_URL=http://localhost:10002)
cd web && pnpm dev:prod     # Uses production mode

# Build for production
cd web && pnpm build        # Production build
cd web && pnpm build:test   # Test build

# Lint and fix code
cd web && pnpm lint

# Type check
cd web && pnpm typecheck

# Generate routes (if using @elegant-router/vue)
cd web && pnpm gen-route

# Commit with conventional commits
cd web && pnpm commit
cd web && pnpm commit:zh
```

### Docker

```bash
# Start all services
docker compose up -d

# View logs
docker compose logs -f
docker compose logs -f app   # Backend only
docker compose logs -f web   # Frontend build only
docker compose logs -f nginx # Nginx only

# Restart after changes
docker compose down && docker compose up -d
```

### Testing

```bash
# Run pytest
pytest app/tests/ -v
pytest app/tests/test_destiny.py -v

# Run single test
pytest app/tests/test_destiny.py::test_function_name -v
```

## Project Structure

### Backend (`app/`)

```
app/
├── api/v1/                  # API endpoints
│   ├── auth/               # Authentication endpoints
│   ├── route/              # Route management
│   ├── system-manage/      # System management (users, roles, menus, logs)
│   ├── destiny/            # Destiny management module
│   ├── ziwei/              # Ziwei module
│   └── test/               # Test endpoints
├── controllers/            # Business logic controllers
├── models/                 # Tortoise ORM models
│   └── system/            # System models (User, Role, Menu, Log, Api, etc.)
├── schemas/                # Pydantic schemas for validation
├── core/                   # Core functionality
│   ├── init_app.py        # Application initialization
│   ├── middlewares.py     # Custom middlewares
│   ├── exceptions.py      # Exception handlers
│   ├── dependency.py      # Dependency injection
│   └── crud.py            # CRUD utilities
├── settings/              # Configuration
│   └── config.py          # Settings using pydantic-settings
└── __init__.py           # FastAPI app instance creation
```

### Frontend (`web/src/`)

```
web/src/
├── hooks/                # Composables
│   ├── common/          # Common hooks (form, table, router, etc.)
│   └── business/        # Business-specific hooks
├── router/              # Routing configuration
│   ├── guard/          # Navigation guards
│   ├── routes/         # Route definitions
│   └── elegant/        # Elegant router auto-generated files
├── service/             # API service layer
│   ├── api/            # API endpoint definitions
│   └── request/        # HTTP request utilities
├── store/              # Pinia stores
├── views/              # Page components
├── layouts/            # Layout components
├── plugins/            # Vue plugins
└── constants/          # Constants
```

## Architecture Patterns

### Backend Architecture

1. **API Layer (`app/api/v1/`)**: REST endpoints with FastAPI routers
2. **Controller Layer (`app/controllers/`)**: Business logic, uses BaseCRUD from `app/core/crud.py`
3. **Model Layer (`app/models/`)**: Tortoise ORM models with relationships
4. **Schema Layer (`app/schemas/`)**: Pydantic validation models
5. **Dependency Injection**: Uses `app/core/dependency.py` for auth and permissions

Key features:
- Role-based access control with permission verification
- API logging middleware tracks all requests
- Background task execution support
- Request/response logging with x-request-id correlation

### Frontend Architecture

Uses @elegant-router/vue for automatic route generation:
- Routes are defined in backend Menu model
- Frontend generates route files automatically via `pnpm gen-route`
- Authentication routes are defined in `web/src/router/routes/builtin.ts`

API communication:
- Two modes: axios-based (`web/src/service/`) and alova-based (`web/src/service-alova/`)
- Request interceptors handle token refresh and error handling
- Backend service URL configured in `.env` files

## Configuration

### Backend Configuration

Environment variables in `.env`:
```env
DEBUG=true                    # Enable debug mode
TORTOISE_ORM={...}           # Database configuration (SQLite by default)
REDIS_URL=redis://redis:6379/0
SECRET_KEY=...               # JWT signing key
```

### Frontend Configuration

Environment files:
- `.env`: Development (VITE_SERVICE_BASE_URL=http://localhost:10002)
- `.env.test`: Test environment
- `.env.prod`: Production environment

Key variables:
- `VITE_SERVICE_BASE_URL`: Backend API base URL
- `VITE_BASE_URL`: Application base path
- `VITE_AUTH_ROUTE_MODE`: static | dynamic

## Common Development Tasks

### Adding a New API Endpoint

1. **Backend**: Create router in `app/api/v1/` and add to `app/api/v1/__init__.py`
2. **Controller**: Create controller in `app/controllers/` using BaseCRUD
3. **Model**: Create Tortoise model in `app/models/`
4. **Schema**: Create Pydantic schemas in `app/schemas/`
5. **Frontend**: Add API definition in `web/src/service/api/`
6. **Permissions**: Add to role permissions in `app/core/init_app.py:init_users()`

### Database Migrations

```bash
# Initialize Aerich
aerich init-db

# Create migration
aerich migrate --name "description"

# Apply migration
aerich upgrade
```

### Code Quality

Backend:
- Uses Ruff for linting (configured in `pyproject.toml`)
- Pyright for type checking

Frontend:
- ESLint with @soybeanjs/eslint-config
- TypeScript strict mode
- Simple Git Hooks for pre-commit checks

## API Documentation

- Swagger UI: http://localhost:10002/docs
- ReDoc: http://localhost:10002/redoc
- Apifox: https://apifox.com/apidoc/shared-7cd78102-46eb-4701-88b1-3b49c006504b

## Default Users

After first run with empty database:
- **Soybean** / admin@admin.com / 123456 (Super Admin - R_SUPER)
- **Super** / admin1@admin.com / 123456 (Super Admin - R_SUPER)
- **Admin** / admin2@admin.com / 123456 (Admin - R_ADMIN)
- **User** / user@user.com / 123456 (User - R_USER)

## Important Files

- `app/__init__.py`: Creates FastAPI app instance with lifespan
- `app/core/init_app.py`: Initializes database, menus, roles, and users
- `app/core/middlewares.py`: APILoggerMiddleware for request tracking
- `web/vite.config.ts`: Vite configuration
- `docker-compose.yml`: Docker Compose setup
- `pyproject.toml`: Python dependencies and Ruff configuration
