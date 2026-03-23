from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from supabase import create_client, Client
from supabase.py import SupabaseError
from typing import List, Optional
from datetime import datetime
from auth import verify_jwt
from schemas.Todo import Todo, TodoCreate, TodoUpdate

supabase_url: str = os.getenv("SUPABASE_URL")
supabase_key: str = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(supabase_url, supabase_key)

todo_router = APIRouter()
security = HTTPBearer()

class TodoResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    due_date: Optional[datetime]
    user_id: int

@todo_router.get("/todos", response_model=List[TodoResponse])
async def get_all_todos(token: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = verify_jwt(token.credentials)
        data = supabase.from_("todos").select("*").eq("user_id", payload["user_id"])
        todos = data.execute()
        return todos.data
    except SupabaseError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@todo_router.get("/todos/{todo_id}", response_model=TodoResponse)
async def get_todo(todo_id: int, token: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = verify_jwt(token.credentials)
        data = supabase.from_("todos").select("*").eq("id", todo_id).eq("user_id", payload["user_id"])
        todo = data.execute()
        if not todo.data:
            raise HTTPException(status_code=404, detail="Todo not found")
        return todo.data[0]
    except SupabaseError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@todo_router.post("/todos", response_model=TodoResponse)
async def create_todo(todo: TodoCreate, token: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = verify_jwt(token.credentials)
        new_todo = {
            "title": todo.title,
            "description": todo.description,
            "completed": todo.completed,
            "due_date": todo.due_date,
            "user_id": payload["user_id"]
        }
        data = supabase.from_("todos").insert([new_todo])
        return data.execute()[0]
    except SupabaseError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@todo_router.put("/todos/{todo_id}", response_model=TodoResponse)
async def update_todo(todo_id: int, todo: TodoUpdate, token: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = verify_jwt(token.credentials)
        data = supabase.from_("todos").select("*").eq("id", todo_id).eq("user_id", payload["user_id"])
        existing_todo = data.execute()
        if not existing_todo.data:
            raise HTTPException(status_code=404, detail="Todo not found")
        updated_todo = {
            "title": todo.title if todo.title else existing_todo.data[0]["title"],
            "description": todo.description if todo.description else existing_todo.data[0]["description"],
            "completed": todo.completed if todo.completed else existing_todo.data[0]["completed"],
            "due_date": todo.due_date if todo.due_date else existing_todo.data[0]["due_date"],
        }
        data = supabase.from_("todos").update(updated_todo).eq("id", todo_id).eq("user_id", payload["user_id"])
        return data.execute()[0]
    except SupabaseError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@todo_router.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int, token: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = verify_jwt(token.credentials)
        data = supabase.from_("todos").select("*").eq("id", todo_id).eq("user_id", payload["user_id"])
        todo = data.execute()
        if not todo.data:
            raise HTTPException(status_code=404, detail="Todo not found")
        supabase.from_("todos").delete().eq("id", todo_id).eq("user_id", payload["user_id"])
        return {"message": "Todo deleted successfully"}
    except SupabaseError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))