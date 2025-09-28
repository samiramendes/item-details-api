"""
User service for business logic and user management
"""

from typing import List, Optional
from uuid import UUID

from app.models.user import User, UserCreate, UserUpdate, UserLogin, Token
from app.repositories.user_repository import UserRepository
from app.services.auth_service import (
    verify_password,
    get_password_hash,
    create_access_token,
    create_token_data
)


class UserService:
    """Service layer for User business logic following SOLID principles"""
    
    def __init__(self, repository: UserRepository):
        self.repository = repository
    
    async def create_user(self, user_data: UserCreate) -> User:
        """Create a new user with business validation"""
        # Check if email already exists
        if await self.repository.email_exists(user_data.email):
            raise ValueError("Email already registered")
        
        # Hash password with simple SHA256
        hashed_password = get_password_hash(user_data.password)
        
        # Create user
        return await self.repository.create(user_data, hashed_password)
    
    async def get_user(self, user_id: UUID) -> Optional[User]:
        """Get a user by ID"""
        return await self.repository.get_by_id(user_id)
    
    
    async def get_all_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Get all users with pagination"""
        if skip < 0:
            raise ValueError("Skip must be non-negative")
        if limit <= 0 or limit > 1000:
            raise ValueError("Limit must be between 1 and 1000")
        
        return await self.repository.get_all(skip=skip, limit=limit)
    
    async def update_user(self, user_id: UUID, user_data: UserUpdate) -> Optional[User]:
        """Update a user with business validation"""
        # Check if user exists
        existing_user = await self.repository.get_by_id(user_id)
        if not existing_user:
            return None
        
        # Check for email conflicts if email is being updated
        if user_data.email and user_data.email != existing_user.email:
            if await self.repository.email_exists(user_data.email):
                raise ValueError("Email already registered")
        
        # Hash new password if provided
        hashed_password = None
        if user_data.password:
            hashed_password = get_password_hash(user_data.password)
        
        return await self.repository.update(user_id, user_data, hashed_password)
    
    async def delete_user(self, user_id: UUID) -> bool:
        """Delete a user"""
        return await self.repository.delete(user_id)
    
    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticate a user with email and password"""
        user_in_db = await self.repository.get_by_email(email)
        if not user_in_db:
            return None
        
        if not user_in_db.is_active:
            return None
        
        if not verify_password(password, user_in_db.hashed_password):
            return None
        
        return User(
            id=user_in_db.id,
            name=user_in_db.name,
            email=user_in_db.email,
            is_active=user_in_db.is_active,
            created_at=user_in_db.created_at,
            updated_at=user_in_db.updated_at
        )
    
    async def login_user(self, login_data: UserLogin) -> Token:
        """Login a user and return JWT token"""
        user = await self.authenticate_user(login_data.email, login_data.password)
        if not user:
            raise ValueError("Invalid email or password")
        
        # Create token data
        token_data = create_token_data(user.id, user.email)
        
        # Create access token
        access_token = create_access_token(token_data)
        
        return Token(access_token=access_token, token_type="bearer")
    
    async def search_users(self, name: str) -> List[User]:
        """Search users by name (partial match)"""
        if not name or not name.strip():
            return []
        
        return await self.repository.search_by_name(name.strip())
    
    async def deactivate_user(self, user_id: UUID) -> Optional[User]:
        """Deactivate a user account"""
        user_data = UserUpdate(is_active=False)
        return await self.repository.update(user_id, user_data)
    
    async def activate_user(self, user_id: UUID) -> Optional[User]:
        """Activate a user account"""
        user_data = UserUpdate(is_active=True)
        return await self.repository.update(user_id, user_data)
