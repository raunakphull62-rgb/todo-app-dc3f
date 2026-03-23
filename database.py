from supabase import create_client, Client
from fastapi import HTTPException
from pydantic import BaseModel
from typing import Optional

class DatabaseConfig(BaseModel):
    url: str
    key: str

class Database:
    def __init__(self, config: DatabaseConfig):
        self.supabase_url: str = config.url
        self.supabase_key: str = config.key
        self.supabase: Client = create_client(self.supabase_url, self.supabase_key)

    async def get_user(self, username: str):
        try:
            data = await self.supabase.from_('User').select('*').eq('username', username).execute()
            if data.data:
                return data.data[0]
            else:
                return None
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def get_todo(self, id: int):
        try:
            data = await self.supabase.from_('Todo').select('*').eq('id', id).execute()
            if data.data:
                return data.data[0]
            else:
                return None
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def get_todos(self, user_id: int):
        try:
            data = await self.supabase.from_('Todo').select('*').eq('user_id', user_id).execute()
            return data.data
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def create_todo(self, title: str, description: Optional[str], due_date: Optional[str], user_id: int):
        try:
            data = await self.supabase.from_('Todo').insert({
                'title': title,
                'description': description,
                'due_date': due_date,
                'user_id': user_id
            }).execute()
            return data.data[0]
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def update_todo(self, id: int, title: Optional[str], description: Optional[str], due_date: Optional[str], completed: Optional[bool]):
        try:
            data = await self.supabase.from_('Todo').update({
                'id': id,
                'title': title,
                'description': description,
                'due_date': due_date,
                'completed': completed
            }).eq('id', id).execute()
            return data.data[0]
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def delete_todo(self, id: int):
        try:
            await self.supabase.from_('Todo').delete().eq('id', id).execute()
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def create_user(self, username: str, password: str):
        try:
            data = await self.supabase.from_('User').insert({
                'username': username,
                'password': password
            }).execute()
            return data.data[0]
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def update_user(self, id: int, username: Optional[str], password: Optional[str]):
        try:
            data = await self.supabase.from_('User').update({
                'id': id,
                'username': username,
                'password': password
            }).eq('id', id).execute()
            return data.data[0]
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def delete_user(self, id: int):
        try:
            await self.supabase.from_('User').delete().eq('id', id).execute()
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

def get_database_config() -> DatabaseConfig:
    supabase_url = os.getenv('SUPABASE_URL')
    supabase_key = os.getenv('SUPABASE_KEY')
    if not supabase_url or not supabase_key:
        raise HTTPException(status_code=500, detail='Supabase URL and key are required')
    return DatabaseConfig(url=supabase_url, key=supabase_key)

def get_database() -> Database:
    config = get_database_config()
    return Database(config)