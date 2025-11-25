#!/usr/bin/env python3
"""
Generate a secure secret key for JWT
"""
import secrets

if __name__ == "__main__":
    secret_key = secrets.token_urlsafe(32)
    print(f"Generated JWT_SECRET_KEY:")
    print(f"JWT_SECRET_KEY={secret_key}")

