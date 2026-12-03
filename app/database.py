from sqlmodel import SQLModel,create_engine,Session
from typing import Generator
from app.config import get_settings

# 实例化
setting = get_settings()

# 配置引擎
enging = create_engine(
    setting.DATABASE_URL,
    echo=True,
    pool_pre_ping=True,
    pool_recycle=3600
)

# 创建会话：
def get_db() -> Generator[Session,None,None]:
    with Session(enging) as session:
        yield session

def init_db():
    SQLModel.metadata.create_all(enging)