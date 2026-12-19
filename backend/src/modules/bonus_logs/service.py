# noqa: CPY001
import math

from backend.src.core.base.services import BaseService, transaction_only
from backend.src.core.settings import BONUS_LOG_PRICE_PERCENT
from backend.src.modules.bonus_logs import exceptions
from backend.src.modules.bonus_logs.models import BonusLogs, BonusLogType
from backend.src.modules.bonus_logs.repository import BonusLogsRepository
from sqlalchemy import desc

BASE_XP = 100
RATIO = 1.5


class BonusLogsService(BaseService[BonusLogsRepository]):
    repository_class = BonusLogsRepository

    async def get_info_for_user(self, user_id: int):  # noqa: ANN201
        bonuses_sum = await self.repository.calculate_sum(
            BonusLogs.bonuses,
            user_id=user_id,
        )
        total_xp = bonuses_sum // 100 * 2

        return {
            "level_info": self.calculate_level_info(total_xp),
            "available_bonuses": await self.get_user_balance(user_id=user_id),
        }

    async def get_user_balance(self, user_id: int) -> int:
        return await self.repository.calculate_bonuses_balance(
            BonusLogs.user_id == user_id,
        )

    async def get_user_logs(self, user_id: int) -> list[BonusLogs]:
        return await self.repository.fetch_all(
            BonusLogs.user_id == user_id,
            order_by=(desc(BonusLogs.date_created)),
        )

    def calculate_level(self, total_bonuses: int) -> int:
        """Рассчитывает уровень на основе общего количества бонусов."""
        if total_bonuses < BASE_XP:
            return 1

        return math.floor(math.log(total_bonuses / BASE_XP, RATIO)) + 1

    def xp_for_level(self, level: int) -> int:
        """Возвращает необходимый опыт для достижения указанного уровня."""
        return math.ceil(BASE_XP * (RATIO ** (level - 1)))

    def calculate_progress_percentage(self, total_xp: int) -> float:
        """Рассчитывает процент прогресса до следующего уровня."""
        current_level = self.calculate_level(total_xp)

        if current_level == 0:
            return (total_xp / BASE_XP) * 100  # Прогресс до 1 уровня

        current_level_xp = self.xp_for_level(current_level)
        next_level_xp = self.xp_for_level(current_level + 1)

        percentage = (
            (total_xp - current_level_xp) / (next_level_xp - current_level_xp)
        ) * 100
        if percentage < 0:
            return 0

        return percentage

    def calculate_level_info(self, total_bonuses: int) -> dict:
        """Возвращает полную информацию о прогрессе."""  # noqa: RUF002
        current_level = self.calculate_level(total_bonuses)
        next_level_xp = self.xp_for_level(current_level + 1)
        progress = self.calculate_progress_percentage(total_bonuses)

        return {
            "level": current_level,
            "current_xp": total_bonuses,
            "next_level_xp": next_level_xp,
            "progress": progress,  # в процентах
        }

    @transaction_only
    async def withdrawal_bonuses(
        self,
        order_id: int,
        user_id: int,
        amount: int,
    ) -> BonusLogs:
        current_user_bonuses = await self.get_user_balance(user_id=user_id)

        if current_user_bonuses < amount:
            raise exceptions.NOT_ENOUGH_BONUSES

        return await self.repository.create(
            bonuses=amount,
            type=BonusLogType.WITHDRAWAL,
            order_id=order_id,
            user_id=user_id,
        )

    @transaction_only
    async def deposit_bonuses(
        self,
        order_id: int,
        user_id: int,
        price_sum: int,
    ) -> BonusLogs:
        return await self.repository.create(
            bonuses=price_sum // 100 * BONUS_LOG_PRICE_PERCENT,
            type=BonusLogType.DEPOSIT,
            order_id=order_id,
            user_id=user_id,
        )
