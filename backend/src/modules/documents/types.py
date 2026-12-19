# noqa: CPY001

from datetime import datetime
from typing import TypedDict

from backend.src.modules.seats.models import SeatType


class TicketTemplateData(TypedDict):
    region: str
    branch_name: str
    branch_address: str
    movie_title: str
    showtime_date: datetime
    showtime_time: datetime
    seats: list[str]

class TicketSeatTemplateData(TypedDict):
    row: int
    column: int
    type: SeatType
    price: int

class ReceiptTemplateData(TypedDict):
    region: str
    branch_name: str
    branch_address: str
    hall_name: str
    hall_type: str # Хуйня какая-то, не помню что это
    movie_title: str
    show_date: datetime
    show_time: datetime
    tickets: list[TicketSeatTemplateData]
    total: int
    payment_method: str
    payment_date: datetime
    payment_time: datetime
    transaction_id: str
    generated_at: datetime
