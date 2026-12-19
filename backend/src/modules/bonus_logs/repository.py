# noqa: CPY001
import sqlalchemy
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.bonus_logs.models import BonusLogs, BonusLogType


class BonusLogsRepository(BaseRepository[BonusLogs]):
    model_class = BonusLogs

    async def calculate_bonuses_balance(
        self, *conditions: sqlalchemy.ColumnElement[bool],
    ) -> list[BonusLogs]:
        deposit_sum = sqlalchemy.func.coalesce(
            sqlalchemy.func.sum(
                sqlalchemy.case(
                    (BonusLogs.type == BonusLogType.DEPOSIT, BonusLogs.bonuses),
                    else_=0,
                ),
            ),
            0,
        )

        withdrawal_sum = sqlalchemy.func.coalesce(
            sqlalchemy.func.sum(
                sqlalchemy.case(
                    (BonusLogs.type == BonusLogType.WITHDRAWAL, BonusLogs.bonuses),
                    else_=0,
                ),
            ),
            0,
        )
        stmt = (
            sqlalchemy.select(deposit_sum - withdrawal_sum)
            .where(*conditions)
            .with_for_update()
        )
        return await self.session.scalar(stmt) or 0
