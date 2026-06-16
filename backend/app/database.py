import os
import logging
from dotenv import load_dotenv
from sqlmodel import SQLModel, create_engine, Session

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("database")

# Load environment variables
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgrespassword@localhost:5432/career_intelligence")
SQLITE_FALLBACK_URL = "sqlite:///./career_intelligence.db"

# Create Database Engine
engine = None

try:
    # Try connecting to PostgreSQL if configured
    if DATABASE_URL.startswith("postgresql"):
        logger.info(f"Attempting to connect to PostgreSQL database...")
        # Quick check: we use a short connect_timeout so it doesn't hang if DB is down
        engine = create_engine(
            DATABASE_URL, 
            connect_args={"connect_timeout": 3} if DATABASE_URL.startswith("postgresql") else {}
        )
        # Verify connection by executing a quick query
        with engine.connect() as conn:
            logger.info("Successfully connected to PostgreSQL database!")
    else:
        logger.info(f"Using SQLite database from configuration: {DATABASE_URL}")
        engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
except Exception as e:
    logger.warning(f"Failed to connect to PostgreSQL database: {e}")
    logger.warning(f"Falling back to local SQLite database at {SQLITE_FALLBACK_URL}...")
    # SQLite connection setup
    engine = create_engine(SQLITE_FALLBACK_URL, connect_args={"check_same_thread": False})

def init_db():
    """Create all database tables."""
    try:
        logger.info("Creating database tables...")
        SQLModel.metadata.create_all(engine)
        logger.info("Database tables created successfully!")
        
        # Dynamic SQLite column migration for development ease
        if engine.url.drivername == "sqlite" or "sqlite" in str(engine.url):
            import sqlite3
            # Extract database path from SQLite URL
            db_path = str(engine.url).replace("sqlite:///", "").split("?")[0]
            if os.path.exists(db_path):
                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()
                cursor.execute("PRAGMA table_info(resume)")
                columns = [col[1] for col in cursor.fetchall()]
                if "detailed_analysis" not in columns:
                    logger.info("Migrating SQLite resume table: adding detailed_analysis column...")
                    cursor.execute("ALTER TABLE resume ADD COLUMN detailed_analysis VARCHAR DEFAULT '{}'")
                    conn.commit()
                # Migrate user table for Google OAuth fields
                cursor.execute("PRAGMA table_info(user)")
                user_columns = [col[1] for col in cursor.fetchall()]
                if "auth_provider" not in user_columns:
                    logger.info("Migrating SQLite user table: adding auth_provider column...")
                    cursor.execute("ALTER TABLE user ADD COLUMN auth_provider VARCHAR DEFAULT 'email'")
                    conn.commit()
                if "google_id" not in user_columns:
                    logger.info("Migrating SQLite user table: adding google_id column...")
                    cursor.execute("ALTER TABLE user ADD COLUMN google_id VARCHAR DEFAULT NULL")
                    conn.commit()
                conn.close()
    except Exception as e:
        logger.error(f"Error initializing database: {e}")

def get_session():
    """Get database session."""
    with Session(engine) as session:
        yield session
