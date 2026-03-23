from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from supabase import create_client, Client
from supabase.py import User as SupabaseUser
from supabase.exceptions import SupabaseException
from jose import jwt
from datetime import datetime, timedelta
from typing import List
from schemas.User import User, UserCreate, UserUpdate
from auth import authenticate_user, get_current_user
from config import SUPABASE_URL, SUPABASE_KEY, JWT_SECRET_KEY, JWT_ALGORITHM

router = APIRouter()

@router.post("/users/")
async def create_user(user: UserCreate):
    try:
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_KEY")
        supabase: Client = create_client(supabase_url, supabase_key)
        user_data = {
            "username": user.username,
            "password": user.password
        }
        response = supabase.auth.sign_up(user_data)
        if response.user:
            return {"message": "User created successfully"}
        else:
            raise HTTPException(status_code=400, detail="Failed to create user")
    except SupabaseException as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/users/")
async def read_users(current_user: User = Depends(get_current_user)):
    try:
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_KEY")
        supabase: Client = create_client(supabase_url, supabase_key)
        response = supabase.from_("users").select("id, username")
        users = response.execute()
        return users.data
    except SupabaseException as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/users/{user_id}")
async def read_user(user_id: int, current_user: User = Depends(get_current_user)):
    try:
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_KEY")
        supabase: Client = create_client(supabase_url, supabase_key)
        response = supabase.from_("users").select("id, username").eq("id", user_id)
        user = response.execute()
        if user.data:
            return user.data[0]
        else:
            raise HTTPException(status_code=404, detail="User not found")
    except SupabaseException as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/users/{user_id}")
async def update_user(user_id: int, user: UserUpdate, current_user: User = Depends(get_current_user)):
    try:
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_KEY")
        supabase: Client = create_client(supabase_url, supabase_key)
        response = supabase.from_("users").update({"username": user.username}).eq("id", user_id)
        if response.data:
            return {"message": "User updated successfully"}
        else:
            raise HTTPException(status_code=404, detail="User not found")
    except SupabaseException as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/users/{user_id}")
async def delete_user(user_id: int, current_user: User = Depends(get_current_user)):
    try:
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_KEY")
        supabase: Client = create_client(supabase_url, supabase_key)
        response = supabase.from_("users").delete().eq("id", user_id)
        if response.data:
            return {"message": "User deleted successfully"}
        else:
            raise HTTPException(status_code=404, detail="User not found")
    except SupabaseException as e:
        raise HTTPException(status_code=400, detail=str(e))