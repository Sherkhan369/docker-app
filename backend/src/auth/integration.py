"""
Better Auth Integration Service

This module provides integration between Better Auth and the application's user table.
It ensures that when a user authenticates via Better Auth, an application-level user
record is also created/updated in the application's database.
"""

from typing import Optional
from sqlmodel import Session, select
from src.models.user import User, UserCreate
from src.auth.jwt import get_password_hash


class BetterAuthIntegrationService:
    """
    Service to integrate Better Auth with application-level user management.

    This service ensures that when a user signs up via Better Auth,
    a corresponding record is created in the application's users table.
    """

    def __init__(self, db_session: Session):
        self.db = db_session

    def sync_user_with_app(self, email: str, password: Optional[str] = None) -> User:
        """
        Sync a user from Better Auth with the application's user table.

        Args:
            email: User's email address from Better Auth
            password: Optional password for the application user (if provided)

        Returns:
            User: The application-level user record
        """
        # Check if user already exists in application's user table
        existing_user = self.db.exec(
            select(User).where(User.email == email)
        ).first()

        if existing_user:
            # User already exists in application table, return it
            return existing_user

        # Create a new application-level user
        # If no password provided, create a random one for internal tracking
        if not password:
            # Generate a placeholder password (won't be used since we're using Better Auth)
            import secrets
            password = secrets.token_urlsafe(32)

        user_create = UserCreate(
            email=email,
            password=password
        )

        # Create the user in application's table
        hashed_password = get_password_hash(user_create.password)
        user = User(
            email=user_create.email,
            password_hash=hashed_password,
            is_active=True,
        )

        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)

        return user

    def get_app_user_by_email(self, email: str) -> Optional[User]:
        """
        Get application-level user by email.

        Args:
            email: User's email address

        Returns:
            User: The application-level user record or None if not found
        """
        user = self.db.exec(
            select(User).where(User.email == email)
        ).first()

        return user

    def ensure_user_exists(self, email: str, password: Optional[str] = None) -> User:
        """
        Ensure a user exists in the application's user table.

        Args:
            email: User's email address
            password: Optional password for the application user

        Returns:
            User: The application-level user record
        """
        user = self.get_app_user_by_email(email)

        if not user:
            user = self.sync_user_with_app(email, password)

        return user


def get_better_auth_integration_service(db: Session) -> BetterAuthIntegrationService:
    """
    Dependency to get Better Auth integration service.

    Args:
        db: Database session

    Returns:
        BetterAuthIntegrationService: The integration service instance
    """
    return BetterAuthIntegrationService(db)