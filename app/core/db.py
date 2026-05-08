from sqlmodel import create_engine, SQLModel, Session
from app.core.config import settings

# Создаем движок
engine = create_engine(settings.DATABASE_URL, echo=True)

# Функция для создания таблиц (понадобится в начале)
def init_db():
    SQLModel.metadata.create_all(engine)

# Та самая обязательная зависимость get_session
def get_session():
    with Session(engine) as session:
        yield session