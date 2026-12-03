from sqlmodel import SQLModel,Field

class SeatReservation(SQLModel,table=True):
    __tablename__ = "seatreservation"

    id : int | None = Field(default=None,primary_key=True)
    name : str = Field(index=True,max_length=255)
    price : float = Field(index=True,max_length=255)
    author : str = Field(index=True,max_length=255)