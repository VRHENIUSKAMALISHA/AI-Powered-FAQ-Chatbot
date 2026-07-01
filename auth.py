"""
==========================================================
AI FAQ CHATBOT
AUTH MODULE
auth.py
==========================================================
"""

from datetime import datetime, timedelta
from typing import Optional

from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel

# ==========================================================
# ROUTER
# ==========================================================

router = APIRouter(

    prefix="/auth",

    tags=["Authentication"]

)

# ==========================================================
# JWT SETTINGS
# ==========================================================

SECRET_KEY = "CHANGE_THIS_SECRET_KEY"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 60

# ==========================================================
# PASSWORD HASHER
# ==========================================================

pwd_context = CryptContext(

    schemes=["bcrypt"],

    deprecated="auto"

)

oauth2_scheme = OAuth2PasswordBearer(

    tokenUrl="/auth/login"

)

# ==========================================================
# TEMP DATABASE
# ==========================================================

users = [

    {

        "id":1,

        "name":"Admin",

        "email":"admin@gmail.com",

        "password":pwd_context.hash("admin123"),

        "role":"admin"

    }

]

# ==========================================================
# MODELS
# ==========================================================

class LoginRequest(BaseModel):

    email:str

    password:str


class RegisterRequest(BaseModel):

    name:str

    email:str

    password:str


class Token(BaseModel):

    access_token:str

    token_type:str

# ==========================================================
# PASSWORD
# ==========================================================

def verify_password(

    plain_password,

    hashed_password

):

    return pwd_context.verify(

        plain_password,

        hashed_password

    )

def hash_password(password):

    return pwd_context.hash(password)

# ==========================================================
# USER
# ==========================================================

def get_user(email):

    for user in users:

        if user["email"]==email:

            return user

    return None

# ==========================================================
# AUTHENTICATE
# ==========================================================

def authenticate_user(

    email,

    password

):

    user=get_user(email)

    if not user:

        return None

    if not verify_password(

        password,

        user["password"]

    ):

        return None

    return user

# ==========================================================
# JWT TOKEN
# ==========================================================

def create_access_token(

    data:dict,

    expires_delta:Optional[timedelta]=None

):

    to_encode=data.copy()

    if expires_delta:

        expire=datetime.utcnow()+expires_delta

    else:

        expire=datetime.utcnow()+timedelta(

            minutes=ACCESS_TOKEN_EXPIRE_MINUTES

        )

    to_encode.update(

        {

            "exp":expire

        }

    )

    encoded_jwt=jwt.encode(

        to_encode,

        SECRET_KEY,

        algorithm=ALGORITHM

    )

    return encoded_jwt

# ==========================================================
# REGISTER
# ==========================================================

@router.post("/register")

def register(

    request:RegisterRequest

):

    if get_user(request.email):

        raise HTTPException(

            status_code=400,

            detail="Email already exists"

        )

    new_user={

        "id":len(users)+1,

        "name":request.name,

        "email":request.email,

        "password":hash_password(

            request.password

        ),

        "role":"user"

    }

    users.append(new_user)

    return{

        "success":True,

        "message":"Registration Successful"

    }

# ==========================================================
# LOGIN
# ==========================================================

@router.post("/login")

def login(

    request:LoginRequest

):

    user=authenticate_user(

        request.email,

        request.password

    )

    if not user:

        raise HTTPException(

            status_code=401,

            detail="Invalid Email or Password"

        )

    access_token=create_access_token(

        data={

            "sub":user["email"],

            "role":user["role"]

        }

    )

    return{

        "access_token":access_token,

        "token_type":"bearer",

        "user":{

            "id":user["id"],

            "name":user["name"],

            "email":user["email"],

            "role":user["role"]

        }

    }

# ==========================================================
# END PART 1
# ==========================================================
"""
==========================================================
AI FAQ CHATBOT
AUTH MODULE
PART 2
==========================================================
"""

from jose import JWTError

# ==========================================================
# VERIFY TOKEN
# ==========================================================

def verify_token(token: str):

    try:

        payload = jwt.decode(

            token,

            SECRET_KEY,

            algorithms=[ALGORITHM]

        )

        email = payload.get("sub")

        role = payload.get("role")

        if email is None:

            return None

        return {

            "email": email,

            "role": role

        }

    except JWTError:

        return None


# ==========================================================
# CURRENT USER
# ==========================================================

def get_current_user(

    token: str = Depends(oauth2_scheme)

):

    payload = verify_token(token)

    if payload is None:

        raise HTTPException(

            status_code=status.HTTP_401_UNAUTHORIZED,

            detail="Invalid Token"

        )

    user = get_user(payload["email"])

    if user is None:

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail="User Not Found"

        )

    return user


# ==========================================================
# ADMIN ONLY
# ==========================================================

def admin_required(

    current_user=Depends(get_current_user)

):

    if current_user["role"] != "admin":

        raise HTTPException(

            status_code=403,

            detail="Admin Access Required"

        )

    return current_user


# ==========================================================
# USER PROFILE
# ==========================================================

@router.get("/profile")

def profile(

    current_user=Depends(get_current_user)

):

    return {

        "id": current_user["id"],

        "name": current_user["name"],

        "email": current_user["email"],

        "role": current_user["role"]

    }


# ==========================================================
# CHANGE PASSWORD
# ==========================================================

class ChangePassword(BaseModel):

    old_password: str

    new_password: str


@router.put("/change-password")

def change_password(

    request: ChangePassword,

    current_user=Depends(get_current_user)

):

    if not verify_password(

        request.old_password,

        current_user["password"]

    ):

        raise HTTPException(

            status_code=400,

            detail="Old Password Incorrect"

        )

    current_user["password"] = hash_password(

        request.new_password

    )

    return {

        "success": True,

        "message": "Password Updated"

    }


# ==========================================================
# REFRESH TOKEN
# ==========================================================

@router.post("/refresh")

def refresh_token(

    current_user=Depends(get_current_user)

):

    token = create_access_token(

        data={

            "sub": current_user["email"],

            "role": current_user["role"]

        }

    )

    return {

        "access_token": token,

        "token_type": "bearer"

    }


# ==========================================================
# LOGOUT
# ==========================================================

@router.post("/logout")

def logout(

    current_user=Depends(get_current_user)

):

    return {

        "success": True,

        "message": "Logout Successful"

    }


# ==========================================================
# VERIFY TOKEN API
# ==========================================================

@router.get("/verify")

def verify(

    current_user=Depends(get_current_user)

):

    return {

        "valid": True,

        "user": {

            "id": current_user["id"],

            "name": current_user["name"],

            "email": current_user["email"],

            "role": current_user["role"]

        }

    }


# ==========================================================
# LIST USERS (ADMIN)
# ==========================================================

@router.get("/users")

def list_users(

    current_user=Depends(admin_required)

):

    return {

        "count": len(users),

        "users": users

    }


# ==========================================================
# DELETE USER (ADMIN)
# ==========================================================

@router.delete("/users/{user_id}")

def delete_user(

    user_id: int,

    current_user=Depends(admin_required)

):

    for user in users:

        if user["id"] == user_id:

            users.remove(user)

            return {

                "success": True,

                "message": "User Deleted"

            }

    raise HTTPException(

        status_code=404,

        detail="User Not Found"

    )


# ==========================================================
# SYSTEM INFO
# ==========================================================

@router.get("/status")

def status_api():

    return {

        "module": "Authentication",

        "version": "1.0.0",

        "status": "Running"

    }


# ==========================================================
# END AUTH.PY
# ==========================================================