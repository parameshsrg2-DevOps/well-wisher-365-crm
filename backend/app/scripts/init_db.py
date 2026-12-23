"""Database initialization script with test users."""
import asyncio
import sys
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, str(__import__('os').path.dirname(str(__import__('os').path.dirname(__file__)))))

from passlib.context import CryptContext
from sqlalchemy import select, and_
from app.database import AsyncSessionLocal, engine, Base
from app.models.user import User, UserRole, UserStatus
from app.models.customer import Customer
from app.models.lead import Lead, LeadSource, LeadStatus
from app.models.service import Service, ServiceStatus, ServiceType
from app.models.invoice import Invoice, InvoiceStatus, PaymentStatus
from app.models.inventory import InventoryItem, Category
from app.models.technician import Technician

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Hash password using bcrypt."""
    return pwd_context.hash(password)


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

        if not admin_exists:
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
                hashed_pwd = hash_password(user_data.pop("password"))
                user = User(
                    **user_data,
                    password_hash=hashed_pwd,
                )
                db.add(user)
                print(f"✓ Created user: {user.email} ({user_data['role'].value})")

            # Create some test customers
            test_customers = [
                {
                    "name": "ABC Traders",
                    "email": "info@abctraders.com",
                    "phone": "+919876543210",
                    "address": "Shop No. 12, Main Market, Delhi - 110001",
                    "city": "Delhi",
                    "state": "Delhi",
                    "status": "active",
                },
                {
                    "name": "XYZ Restaurants",
                    "email": "contact@xyzrestaurants.com",
                    "phone": "+919876543211",
                    "address": "Plot No. 45, Food Street, Mumbai - 400001",
                    "city": "Mumbai",
                    "state": "Maharashtra",
                    "status": "active",
                },
                {
                    "name": "Green Homes Pvt Ltd",
                    "email": "manager@greenhomes.com",
                    "phone": "+919876543212",
                    "address": "Ground Floor, Sector 15, Noida - 201301",
                    "city": "Noida",
                    "state": "Uttar Pradesh",
                    "status": "active",
                },
            ]

            for cust_data in test_customers:
                customer = Customer(**cust_data)
                db.add(customer)
                print(f"✓ Created customer: {cust_data['name']}")

            # Create some test inventory categories
            categories = ["Chemicals", "Equipment", "Spare Parts", "Tools"]
            for cat_name in categories:
                category = Category(name=cat_name)
                db.add(category)
                print(f"✓ Created category: {cat_name}")

            # Create some test inventory items
            test_items = [
                {"name": "Insecticide Concentrate", "sku": "INSECT-001", "category_name": "Chemicals", "quantity": 50, "unit_price": 250.00},
                {"name": "Rodenticide Bait", "sku": "RODER-001", "category_name": "Chemicals", "quantity": 30, "unit_price": 180.00},
                {"name": "Spray Pump", "sku": "PUMP-001", "category_name": "Equipment", "quantity": 15, "unit_price": 1200.00},
                {"name": "Herbicide Concentrate", "sku": "HERB-001", "category_name": "Chemicals", "quantity": 40, "unit_price": 300.00},
            ]

            for item_data in test_items:
                # Find category
                cat_result = await db.execute(
                    select(Category).where(Category.name == item_data.pop("category_name"))
                )
                category = cat_result.scalar_one_or_none()
                item_data['category_id'] = category.id if category else None
                item_data['sku'] = item_data.pop('sku')

                item = InventoryItem(**item_data)
                db.add(item)
                print(f"✓ Created inventory item: {item_data['name']}")

            await db.commit()
            print("\n✓ All test data created successfully!")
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
        else:
            print("✓ Admin user already exists")


if __name__ == "__main__":
    asyncio.run(init_db())