from sqlalchemy.orm import Session
from app.database.database import SessionLocal
from app.models.user import Role, User
from app.core.security import get_password_hash
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def init_db() -> None:
    db = SessionLocal()
    
    try:
        user_role = db.query(Role).filter(Role.name == "user").first()
        if not user_role:
            user_role = Role(name="user", description="Regular user role")
            db.add(user_role)
            logger.info("Created user role")

        admin_role = db.query(Role).filter(Role.name == "admin").first()
        if not admin_role:
            admin_role = Role(name="admin", description="Administrator role")
            db.add(admin_role)
            logger.info("Created admin role")

        db.commit()

        admin_user = db.query(User).filter(User.email == "admin@example.com").first()
        if not admin_user:
            admin_user = User(
                email="admin@example.com",
                username="admin",
                first_name="Admin",
                last_name="User",
                hashed_password=get_password_hash("AdminPass123!"),
                is_active=True,
                is_verified=True,
                role_id=2
            )
            db.add(admin_user)
            db.commit()
            logger.info("Created admin user")

    except Exception as e:
        logger.error(f"Error creating initial data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_db()