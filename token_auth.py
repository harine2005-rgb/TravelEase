from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
import os


# ==========================================
# JWT CONFIGURATION
# ==========================================

SECRET_KEY = os.getenv(
    "JWT_SECRET_KEY",
    "travel-ease-local-development-secret-change-before-deployment"
)

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30


# ==========================================
# CREATE ACCESS TOKEN
# ==========================================

def create_access_token(user_data):

    data = user_data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    data.update({
        "exp": expire
    })

    token = jwt.encode(
        data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


# ==========================================
# VERIFY ACCESS TOKEN
# ==========================================

def verify_access_token(token):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except JWTError:

        return None