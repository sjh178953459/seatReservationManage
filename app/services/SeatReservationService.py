from sqlmodel import Session,select
from sqlalchemy import func
from fastapi import HTTPException
from app.models.seatreservation import SeatReservation
from app.schemas.seatreservation import SeatreservationCreate,SeatreservationUpdata

class SeatReservationService:
    def __init__(self,db:Session):
        self.db = db

    # 获取列表
    def get_seatreservation_list(
            self,
            page:int,
            offset:int,
            limit:int
    ) -> dict:
        base_query = select(SeatReservation)
        total = self.db.exec(select(func.count()).select_from(base_query.subquery())).one()
        rows = self.db.exec(base_query.offset(offset).limit(limit)).all()
        return {
            "total" : total,
            "page" : page,
            "items" : rows
        }

    # 添加列表
    def create_seatreservation(
            self,
            seatreeservation_in : SeatreservationCreate
    ):
        db_seatreservation = SeatReservation(**seatreeservation_in.model_dump())
        self.db.add(db_seatreservation)
        self.db.commit()
        self.db.refresh(db_seatreservation)
        return db_seatreservation

    # 删除列表
    def delete_seatreservation(
            self,
            seatreeservation_id : int
    ):
        seatreeservation = self.db.get(SeatReservation,seatreeservation_id)
        if not seatreeservation_id:
            raise HTTPException(status_code=404,detail="座位不存在")
        self.db.delete(seatreeservation_id)
        self.db.commit()
        return {
            "code" : 200,
            "message" : "删除成功"
        }

    # 更新列表
    def updata_seatreservation(
            self,
            seatreeservation_id : int,
            seatreeservation_in : SeatreservationUpdata
    ):
        seatreeservation = self.db.get(SeatReservation,seatreeservation_id)
        if not seatreeservation_id:
            raise HTTPException(status_code=404,detail="座位不存在")
        for key,value in seatreeservation_in.model_dump().items():
            setattr(seatreeservation,key,value)
        self.db.add(seatreeservation)
        self.db.commit()
        self.db.refresh(seatreeservation)
        return seatreeservation

    # 详情接口
    def get_seatreservation_read(
            self,
            seatreeservation_id : int
    ):
        seatreeservation = self.db.get(SeatReservation,seatreeservation_id)
        if not seatreeservation_id:
            raise HTTPException(status_code=404,detail="座位不存在")
        return seatreeservation