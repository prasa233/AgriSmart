from app.database.base import Base
from app.database.session import engine

# Import models so SQLAlchemy registers their tables
from app.models import Farmer, Farm, Crop


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("AgriSmart database tables created successfully!")


if __name__ == "__main__":
    create_tables()