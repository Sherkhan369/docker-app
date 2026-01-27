from sqlmodel import create_engine, text
from src.config import settings

# Connect to the database
engine = create_engine(settings.DATABASE_URL)

with engine.connect() as conn:
    # Check if due_date column exists, if not add it
    result = conn.execute(text("""
        SELECT column_name FROM information_schema.columns
        WHERE table_name='task' AND column_name='due_date';
    """))

    if not result.fetchone():
        try:
            conn.execute(text("""
                ALTER TABLE task ADD COLUMN due_date TIMESTAMP WITH TIME ZONE;
            """))
            print("Added due_date column to task table")
        except Exception as e:
            print(f"Error adding due_date column: {e}")
    else:
        print("due_date column already exists")

    # Check if priority column exists, if not add it
    result = conn.execute(text("""
        SELECT column_name FROM information_schema.columns
        WHERE table_name='task' AND column_name='priority';
    """))

    if not result.fetchone():
        try:
            conn.execute(text("""
                ALTER TABLE task ADD COLUMN priority VARCHAR(20) DEFAULT 'medium';
            """))
            print("Added priority column to task table")
        except Exception as e:
            print(f"Error adding priority column: {e}")
    else:
        print("priority column already exists")

    # Commit the changes
    conn.commit()

print("Database schema update completed!")