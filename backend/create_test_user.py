#!/usr/bin/env python3
"""Create test users for CRM demo."""
import asyncio
import sys
sys.path.insert(0, '.')

from passlib.context import CryptContext
from sqlalchemy import select, and_
from app.database import AsyncSessionLocal, engine, Base
from app.models.user import User, UserRole, UserStatus

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')


async def init_db():
    """Initialize database and create test users."""
    # Create all tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✓ Database tables created")

    # Create async session
    async with AsyncSessionLocal() as db:
        # Check if admin user exists
        result = await db.execute(
            select(User).where(User.email == "admin@wellwisher365.com")
        )
        admin_exists = result.scalar_one_or_none()

        if admin_exists:
            print("✓ Admin user already exists")
            return

        # Create test users with different roles
        test_users = [
            {
                "email": "admin@wellwisher365.com",
                "username": "admin",
                "full_name": "Admin User",
                "password": "admin123",
                "phone": "+1234567890",
                "role": UserRole.ADMIN,
                "is_verified": True,
                "is_superuser": True,
            },
            {
                "email": "manager@wellwisher365.com",
                "username": "manager",
                "full_name": "Manager User",
                "password": "manager123",
                "phone": "+1234567891",
                "role": UserRole.MANAGER,
                "is_verified": True,
                "is_superuser": False,
            },
            {
                "email": "technician@wellwisher365.com",
                "username": "technician",
                "full_name": "Technician User",
                "password": "tech12345",
                "phone": "+1234567892",
                "role": UserRole.TECHNICIAN,
                "is_verified": True,
                "is_superuser": False,
            },
            {
                "email": "cs@wellwisher365.com",
                "username": "customer_service",
                "full_name": "Customer Service User",
                "password": "cs12345",
                "phone": "+1234567893",
                "role": UserRole.CUSTOMER_SERVICE,
                "is_verified": True,
                "is_superuser": False,
            },
            {
                "email": "accountant@wellwisher365.com",
                "username": "accountant",
                "full_name": "Accountant User",
                "password": "account123",
                "phone": "+1234567894",
                "role": UserRole.ACCOUNTANT,
                "is_verified": True,
                "is_superuser": False,
            },
            {
                "email": "deliverer@wellwisher365.com",
                "username": "deliverer",
                "full_name": "Deliverer User",
                "password": "deliver123",
                "phone": "+1234567895",
                "role": UserRole.DELIVERER,
                "is_verified": True,
                "is_superuser": False,
            },
            {
                "email": "viewer@wellwisher365.com",
                "username": "viewer",
                "full_name": "Viewer User",
                "password": "view12345",
                "phone": "+1234567896",
                "role": UserRole.VIEWER,
                "is_verified": True,
                "is_superuser": False,
            },
        ]

        for user_data in test_users:
            hashed_pwd = pwd_context.hash(user_data.pop("password"))
            user = User(
                **user_data,
                password_hash=hashed_pwd,
            )
            db.add(user)
            print(f'✓ Created user: {user.email} ({user_data["role"].value})')

        await db.commit()
        print("\n✓ All test users created successfully!")
        print("\n" + "="*60)
        print("TEST CREDENTIALS:")
        print("="*60)
        print("Admin:   admin@wellwisher365.com / admin123 (role: admin)")
        print("Manager: manager@wellwisher365.com / manager123 (role: manager)")
        print("Tech:    technician@wellwisher365.com / tech12345 (role: technician)")
        print("CS:      cs@wellwisher365.com / cs12345 (role: customer_service)")
        print("Acc:     accountant@wellwisher365.com / account123 (role: accountant)")
        print("Deliv:   deliverer@wellwisher365.com / deliver123 (role: deliverer)")
        print("Viewer:  viewer@wellwisher365.com / view12345 (role: viewer)")
        print("="*60)


if __name__ == "__main__":
    asyncio.run(init_db())