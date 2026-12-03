from pydantic import BaseModel,Field

# 响应式约束
class SeatreservationRead(BaseModel):
    id : int | None
    name : str 
    price : float
    author : str

# 新增返回格式
class SeatreservationCreate(BaseModel):
    name : str = Field(...,min_length=1,max_length=255,description="图书名称")
    price : float = Field(...,ge=0,description="价格")
    author : str = Field(...,min_length=1,max_length=255,description="作者")

# 更新返回格式
class SeatreservationUpdata(BaseModel):
    name : str | None = Field(None,min_length=1,max_length=255,description="图书名称")
    price : float | None = Field(None,ge=0,description="价格")
    author : str | None = Field(None,min_length=1,max_length=255,description="作者")