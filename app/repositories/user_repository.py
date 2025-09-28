from typing import List, Optional
from uuid import UUID
import sqlite3
from datetime import datetime

from app.models.user import User, UserCreate, UserUpdate, UserInDB
from app.repositories.base_repository import BaseRepository
from app.database.connection import db_connection
from app.database.sql_statements import (
    INSERT_USER,
    SELECT_USER_BY_ID,
    SELECT_USER_BY_EMAIL,
    SELECT_ALL_USERS,
    UPDATE_USER,
    DELETE_USER,
    SEARCH_USERS_BY_NAME
)


class UserRepository(BaseRepository[User]):
    """Repository for User entity following Repository pattern"""
    
    def _row_to_user(self, row: sqlite3.Row) -> User:
        """Convert database row to User model"""
        return User(
            id=UUID(row['id']),
            name=row['name'],
            email=row['email'],
            is_active=bool(row['is_active']),
            created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else datetime.utcnow(),
            updated_at=datetime.fromisoformat(row['updated_at']) if row['updated_at'] else datetime.utcnow()
        )
    
    def _row_to_user_in_db(self, row: sqlite3.Row) -> UserInDB:
        """Convert database row to UserInDB model (includes hashed password)"""
        return UserInDB(
            id=UUID(row['id']),
            name=row['name'],
            email=row['email'],
            hashed_password=row['hashed_password'],
            is_active=bool(row['is_active']),
            created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else datetime.utcnow(),
            updated_at=datetime.fromisoformat(row['updated_at']) if row['updated_at'] else datetime.utcnow()
        )
    
    async def create(self, entity: UserCreate, hashed_password: str) -> User:
        """Create a new User"""
        user = User(
            name=entity.name,
            email=entity.email,
            is_active=True
        )
        
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(INSERT_USER, (
                str(user.id),
                user.name,
                user.email,
                hashed_password,
                user.is_active
            ))
            conn.commit()
        
        return user
    
    async def get_by_id(self, entity_id: UUID) -> Optional[User]:
        """Get User by ID"""
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_USER_BY_ID, (str(entity_id),))
            row = cursor.fetchone()
            
            if row:
                return self._row_to_user(row)
            return None
    
    async def get_by_email(self, email: str) -> Optional[UserInDB]:
        """Get User by email (includes hashed password for authentication)"""
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_USER_BY_EMAIL, (email,))
            row = cursor.fetchone()
            
            if row:
                return self._row_to_user_in_db(row)
            return None
    
    async def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Get all Users with pagination"""
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_USERS, (limit, skip))
            rows = cursor.fetchall()
            
            return [self._row_to_user(row) for row in rows]
    
    async def update(self, entity_id: UUID, entity: UserUpdate, hashed_password: Optional[str] = None) -> Optional[User]:
        """Update a User"""
        # Get existing item
        existing_user = await self.get_by_id(entity_id)
        if not existing_user:
            return None
        
        # Update only provided fields
        update_data = entity.model_dump(exclude_unset=True)
        if not update_data and not hashed_password:
            return existing_user
        
        # Build dynamic update query
        set_clauses = []
        values = []
        
        for field, value in update_data.items():
            if field == 'password' and hashed_password:
                # Skip password field, use hashed_password instead
                continue
            set_clauses.append(f"{field} = ?")
            values.append(value)
        
        # Add hashed password if provided
        if hashed_password:
            set_clauses.append("hashed_password = ?")
            values.append(hashed_password)
        
        values.append(str(entity_id))
        
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            update_query = UPDATE_USER.format(set_clauses=', '.join(set_clauses))
            cursor.execute(update_query, values)
            conn.commit()
            
            if cursor.rowcount > 0:
                return await self.get_by_id(entity_id)
            return None
    
    async def delete(self, entity_id: UUID) -> bool:
        """Delete a User"""
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_USER, (str(entity_id),))
            conn.commit()
            return cursor.rowcount > 0
    
    async def search_by_name(self, name: str) -> List[User]:
        """Search users by name (partial match)"""
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SEARCH_USERS_BY_NAME, (f"%{name}%",))
            rows = cursor.fetchall()
            
            return [self._row_to_user(row) for row in rows]
    
    async def email_exists(self, email: str) -> bool:
        """Check if email already exists"""
        user = await self.get_by_email(email)
        return user is not None
