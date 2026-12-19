# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.payments.models import Payment


class PaymentsRepository(BaseRepository):
    model = Payment

