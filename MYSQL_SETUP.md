# MySQL Database Setup Guide

## Quick Setup

### 1. Install MySQL (if not already installed)

**macOS:**
```bash
brew install mysql
brew services start mysql
```

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install mysql-server
sudo systemctl start mysql
```

### 2. Create Database and User

Run the setup script:
```bash
mysql -u root -p < scripts/setup_mysql.sql
```

Or manually:
```sql
CREATE DATABASE astrology_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'astrology_user'@'localhost' IDENTIFIED BY 'your_secure_password';
GRANT ALL PRIVILEGES ON astrology_db.* TO 'astrology_user'@'localhost';
FLUSH PRIVILEGES;
```

### 3. Update .env File

Edit your `.env` file and update the `DATABASE_URL`:

```env
DATABASE_URL=mysql+pymysql://astrology_user:your_secure_password@localhost:3306/astrology_db
```

**Format:** `mysql+pymysql://username:password@host:port/database_name`

### 4. Test Connection

```bash
mysql -u astrology_user -p astrology_db
```

### 5. Run Application

The tables will be created automatically when you start the application:

```bash
uv run uvicorn main:app --reload
```

## Connection String Examples

### Local MySQL
```
mysql+pymysql://user:password@localhost:3306/astrology_db
```

### Remote MySQL
```
mysql+pymysql://user:password@your-server.com:3306/astrology_db
```

### With SSL (Production)
```
mysql+pymysql://user:password@host:3306/astrology_db?ssl_ca=/path/to/ca.pem
```

## Troubleshooting

### Connection Refused
- Check MySQL is running: `mysqladmin ping`
- Verify port 3306 is open
- Check firewall settings

### Access Denied
- Verify username and password
- Check user privileges: `SHOW GRANTS FOR 'astrology_user'@'localhost';`
- Ensure user has access to the database

### Character Set Issues
- Ensure database uses `utf8mb4` charset
- Check table collation: `SHOW CREATE DATABASE astrology_db;`

## Database Tables

The following tables will be created automatically:
- `users` - User accounts
- `otps` - OTP codes for authentication

