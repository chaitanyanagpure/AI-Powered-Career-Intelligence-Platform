import pytest
from app.auth import hash_password, verify_password, create_access_token
import jwt
import os

def test_password_hashing():
    password = "supersecretpassword"
    hashed = hash_password(password)
    
    assert hashed != password
    assert verify_password(password, hashed) is True
    assert verify_password("wrongpassword", hashed) is False

def test_jwt_token_generation():
    data = {"sub": "test@example.com"}
    token = create_access_token(data)
    
    assert isinstance(token, str)
    assert len(token) > 0
    
    # Verify token content
    secret_key = os.getenv("SECRET_KEY", "c391789c62bfda9846328ad1e8432a1068c12a77f98c47fe8b9cbb105ddde91a")
    algorithm = os.getenv("ALGORITHM", "HS256")
    
    decoded = jwt.decode(token, secret_key, algorithms=[algorithm])
    assert decoded["sub"] == "test@example.com"
    assert "exp" in decoded
