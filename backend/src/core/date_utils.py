# noqa: CPY001
from datetime import datetime, time, timedelta

from backend.src.core import settings


def get_now() -> datetime:
    """Получить текущее время."""
    return datetime.now(tz=settings.TIMEZONE)

def get_day_start_end(date: datetime) -> tuple[datetime, datetime]:
    """Получить начало и конец дня в виде дат."""
    start_of_day = datetime.combine(date, time.min)
    end_of_day = datetime.combine(date, time.max)
    return start_of_day, end_of_day

def get_month_start_end(date: datetime) -> tuple[datetime, datetime]:
    """Получить начало и конец месяца в виде дат."""
    start_of_month = datetime(date.year, date.month, 1, tzinfo=settings.TIMEZONE)
    next_month = start_of_month.replace(day=28) + timedelta(days=4)
    end_of_month = next_month - timedelta(days=next_month.day)
    return start_of_month, end_of_month

def get_year_start_end(date: datetime) -> tuple[datetime, datetime]:
    """Получить начало и конец года в виде дат."""
    start_of_year = datetime(date.year, 1, 1, tzinfo=settings.TIMEZONE)
    end_of_year = datetime(
        date.year, 12, 31, 23, 59, 59, 999999, tzinfo=settings.TIMEZONE,
    )
    return start_of_year, end_of_year

def day_of_year(date: datetime) -> int:
    """Получить порядковый номер дня в году от указанной даты."""
    return date.timetuple().tm_yday

def seconds_since_start_of_day(date: datetime) -> int:
    """Получить кол-во пройденных секунд с начала суток от указанной даты."""  # noqa: RUF002
    return date.hour * 3600 + date.minute * 60 + date.second

def create_datetime(day_id: int, year: int, time_seconds: int) -> datetime:
    """Конструктор дат по порядковому номера дня в году."""
    base_date = datetime(year, 1, 1, tzinfo=settings.TIMEZONE)
    target_date = base_date + timedelta(days=day_id - 1)

    return (target_date + timedelta(seconds=time_seconds)).replace(
        tzinfo=settings.TIMEZONE,
    )
