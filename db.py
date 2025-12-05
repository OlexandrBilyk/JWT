from sqlalchemy import String, create_engine
from sqlalchemy.orm import mapped_column, Mapped, declarative_base, sessionmaker
from dotenv import load_dotenv
from pydantic import EmailStr
import bcrypt
import os


load_dotenv()

DB_URL = os.getenv('DB_URL')

engine = create_engine(DB_URL)

Base = declarative_base()

Session = sessionmaker(engine)

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50))
    password: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column()

    def set_password(self, password: str):
        self.password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, password: str):
        return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()