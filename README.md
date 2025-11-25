# Astrology Backend API

A production-ready FastAPI backend application with OTP-based authentication using mobile numbers and JWT tokens.

## Features

- ✅ OTP-based authentication via mobile number
- ✅ JWT access and refresh tokens
- ✅ Production-ready project structure
- ✅ Environment-based configuration
- ✅ SQLAlchemy ORM with database models
- ✅ CORS middleware support
- ✅ Input validation with Pydantic
- ✅ MySQL database integration

## Project Structure

```
astrology_backend/
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   └── auth.py          # Authentication endpoints
│   │   └── dependencies.py      # FastAPI dependencies
│   ├── core/
│   │   ├── config.py            # Application settings
│   │   ├── database.py          # Database connection
│   │   └── security.py          # JWT utilities
│   ├── models/
│   │   ├── user.py              # User model
│   │   └── otp.py               # OTP model
│   ├── schemas/
│   │   └── auth.py              # Pydantic schemas
│   └── services/
│       ├── otp_service.py       # OTP generation & verification
│       └── user_service.py      # User management
├── main.py                      # FastAPI application
├── pyproject.toml               # Project dependencies
├── env.example                  # Environment variables template
└── README.md
```

## Setup

### 1. Install Dependencies

Using `uv` (recommended):
```bash
uv sync
```

Or using `pip`:
```bash
pip install -e .
```

### 2. MySQL Database Setup

#### Option A: Using MySQL Command Line
```bash
mysql -u root -p < scripts/setup_mysql.sql
```

Or manually:
```sql
CREATE DATABASE astrology_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'astrology_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON astrology_db.* TO 'astrology_user'@'localhost';
FLUSH PRIVILEGES;
```

#### Option B: Using Existing MySQL Database
Just ensure your MySQL user has access to the database.

### 3. Environment Configuration

Copy the example environment file:
```bash
cp env.example .env
```

Edit `.env` and update the following:
- `DATABASE_URL`: Update with your MySQL credentials
  ```
  DATABASE_URL=mysql+pymysql://username:password@localhost:3306/astrology_db
  ```
- `JWT_SECRET_KEY`: Generate a strong secret key for production
- `ALLOWED_ORIGINS`: Add your frontend URLs

### 4. Run the Application

```bash
uv run uvicorn main:app --reload
```

Or with `uvicorn` directly:
```bash
uvicorn main:app --reload
```

The API will be available at:
- API: http://127.0.0.1:8000
- Docs: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

### Authentication

#### Send OTP
```http
POST /api/v1/auth/send-otp
Content-Type: application/json

{
  "mobile_number": "1234567890"
}
```

Response:
```json
{
  "message": "OTP sent successfully",
  "expires_in": 300
}
```

#### Verify OTP
```http
POST /api/v1/auth/verify-otp
Content-Type: application/json

{
  "mobile_number": "1234567890",
  "otp_code": "123456"
}
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_id": 1,
  "mobile_number": "1234567890"
}
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `ENVIRONMENT` | Application environment | `development` |
| `DEBUG` | Debug mode | `True` |
| `DATABASE_URL` | MySQL connection string | `mysql+pymysql://user:password@localhost:3306/astrology_db` |
| `JWT_SECRET_KEY` | Secret key for JWT signing | Required |
| `JWT_ALGORITHM` | JWT algorithm | `HS256` |
| `JWT_ACCESS_TOKEN_EXPIRE_MINUTES` | Access token expiry | `30` |
| `JWT_REFRESH_TOKEN_EXPIRE_DAYS` | Refresh token expiry | `7` |
| `OTP_EXPIRE_MINUTES` | OTP validity period | `5` |
| `OTP_LENGTH` | OTP code length | `6` |
| `ALLOWED_ORIGINS` | CORS allowed origins | `http://localhost:3000,http://localhost:8000` |

## Production Deployment

### Security Checklist

1. **Change JWT Secret Key**: Generate a strong random secret key
   ```python
   import secrets
   secrets.token_urlsafe(32)
   ```

2. **MySQL Configuration**: Ensure your MySQL database is properly configured
   ```
   DATABASE_URL=mysql+pymysql://user:password@localhost:3306/astrology_db
   ```
   - Use `utf8mb4` charset for full Unicode support
   - Ensure connection pooling is enabled (already configured)

3. **Set Environment Variables**: Never commit `.env` file
4. **Enable HTTPS**: Use reverse proxy (Nginx) with SSL
5. **Rate Limiting**: Add rate limiting for OTP endpoints
6. **SMS Integration**: Integrate with SMS service (Twilio, AWS SNS, etc.)

### SMS Integration

Update `app/services/otp_service.py` to integrate with your SMS provider:

```python
def send_otp_sms(mobile_number: str, otp_code: str) -> bool:
    # Integrate with Twilio, AWS SNS, or your SMS provider
    # Example with Twilio:
    # from twilio.rest import Client
    # client = Client(account_sid, auth_token)
    # client.messages.create(to=mobile_number, from_=twilio_number, body=f"Your OTP is: {otp_code}")
    return True
```

## Development

### Database Migrations

For production, consider using Alembic for database migrations:
```bash
uv add alembic
alembic init alembic
```

### Testing

```bash
uv add pytest pytest-asyncio httpx
pytest
```

## License

MIT

# astrology_backend
# astrology_backend
