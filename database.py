# tạo cổng kết nối đến database thông qua engine
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base


DATABASE_URL = "mysql+pymysql://root:01884814110Loc*@localhost:3306/ecommerce_db"
engine = create_engine(DATABASE_URL)

# class base để tạo các mẫu cơ sở
Base = declarative_base()

# tạo ssLocal
SessionLocal = sessionmaker(
    autoflush=False,
    bind=engine,
    autocommit=False
)


# vòng đời của request Session
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
