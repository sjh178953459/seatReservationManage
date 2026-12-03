from fastapi import APIRouter,status,Depends
from sqlmodel import Session
from pydantic import BaseModel

from app.database import get_db
from app.schemas.seatreservation import SeatreservationUpdata,SeatreservationCreate,SeatreservationRead
from app.utils.pageination import pageination
from app.services.SeatReservationService import SeatReservationService

router = APIRouter(
    prefix="/seatreservation",
    tags=["商品分类"]
)

class SeatreservationResponse(BaseModel):
    page : int
    total : int
    items : list[SeatreservationRead]

# 获取列表
@router.get("/",response_model=SeatreservationResponse)
def list_seatreservation(
    page_in : dict = Depends(pageination),
    db:Session = Depends(get_db)
):
    service = SeatReservationService(db)
    return service.get_seatreservation_list(
        page = page_in["page"],
        offset = page_in["offset"],
        limit = page_in["limit"]
    )

# 新增列表
@router.post("/add",response_model=SeatreservationRead,status_code=status.HTTP_201_CREATED)
def create_seatreservation(
    seatreservation_in : SeatreservationCreate,
    db:Session = Depends(get_db)
):
    service = SeatReservationService(db)
    return service.create_seatreservation(seatreservation_in)

# 删除
@router.delete("/{seatreservation_id}")
def delete_seatreservation(
    seatreservation_id : int,
    db:Session = Depends(get_db)
):
    service = SeatReservationService(db)
    return service.delete_seatreservation(seatreservation_id)

# 更新
@router.put("/{seatreservation_id}",response_model=SeatreservationRead)
def updata_seatreservation(
    seatreservation_id : int,
    seatreservation_in : SeatreservationUpdata,
    db:Session = Depends(get_db)
):
    service = SeatReservationService(db)
    return service.updata_seatreservation(
        seatreservation_id,seatreservation_in
    )

# 详情
@router.get("/{seatreservation_id}",response_model=SeatreservationRead)
def get_seatreservation_read(
    seatreservation_id : int,
    db:Session = Depends(get_db)
):
    service = SeatReservationService(db)
    return service.get_seatreservation_read(seatreservation_id)