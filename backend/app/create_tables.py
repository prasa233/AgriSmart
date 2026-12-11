
from app.database.base import Base
from app.database.session import engine
from app.models import Farmer, Farm, Crop
from sqlalchemy import inspect, text

def create_tables():
    print("Registered tables:", list(Base.metadata.tables.keys()))

    with engine.connect() as connection:
        database = connection.execute(
            text("SELECT current_database()")
        ).scalar()
        print("Connected database:", database)

    Base.metadata.create_all(bind=engine)

    inspector = inspect(engine)
    print("Existing database tables:", inspector.get_table_names())

    print("AgriSmart database verification completed!")

if __name__ == "__main__":
    create_tables()
