from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware

from contextlib import asynccontextmanager
from app.database import init_db
from app.config import Settings,get_settings
from app.routers.api import router as seatreservation_router


# 定义声明周期
@asynccontextmanager
async def lifespan(app:FastAPI):
    print("正在初始化数据库...")
    init_db()
    yield
    print("退出数据库")

# 获取配置
settings = get_settings()

# 创建FastAPI应用
app = FastAPI(
    title=settings.APP_TITLE,
    version=settings.APP_VERSION,
    lifespan=lifespan
)

# 跨域配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

# 系统信息接口
@app.get("/api/info",tags=["系统信息"])
def get_info(settings:Settings = Depends(get_settings)):
    return {
        "title" : settings.APP_TITLE,
        "version" : settings.APP_VERSION
    }

app.include_router(seatreservation_router,prefix="/api")