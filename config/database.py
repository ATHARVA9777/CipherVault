from sqlalchemy import create_engine, text, inspect
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from config.settings import DB_PATH

engine = create_engine(f"sqlite:///{DB_PATH}", echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    import models.user
    import models.note
    import models.history
    import models.qr
    Base.metadata.create_all(bind=engine)
    
    inspector = inspect(engine)
    if 'qr_codes' in inspector.get_table_names():
        cols = [c['name'] for c in inspector.get_columns('qr_codes')]
        if 'qr_uuid' not in cols:
            with engine.connect() as conn:
                conn.execute(text("ALTER TABLE qr_codes ADD COLUMN qr_uuid VARCHAR(36)"))
                conn.commit()
        if 'message' not in cols:
            with engine.connect() as conn:
                conn.execute(text("ALTER TABLE qr_codes ADD COLUMN message TEXT"))
                conn.commit()
