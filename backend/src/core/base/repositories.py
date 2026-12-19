# noqa: CPY001
from typing import Any

from sqlalchemy import Sequence, delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession, AsyncSessionTransaction
from sqlalchemy.orm.interfaces import ORMOption
from sqlalchemy.sql.elements import ColumnElement


class BaseRepository[ModelClass]:
    model: ModelClass

    def __init__(self, session: AsyncSession) -> None:
        """Инициализация репозитория сессией базы данных."""
        self.session = session

    def get_model(self) -> type[ModelClass]:
        return self.model

    async def fetch_all(
        self,
        *conditions: ColumnElement[bool],
        options: Sequence[ORMOption] = (),
        order_by: Sequence[ColumnElement[Any]] = (),
    ) -> list[ModelClass]:
        stmt = (
            select(self.model).where(*conditions).order_by(*order_by).options(*options)
        )
        result = await self.session.scalars(stmt)
        return list(result.all())

    async def fetch_one_or_none(
        self,
        *conditions: ColumnElement[bool],
        with_for_update: bool = False,
        options: Sequence[ORMOption] = (),
        order_by: Sequence[ColumnElement[Any]] = (),
    ) -> ModelClass | None:
        stmt = (
            select(self.model).where(*conditions).order_by(*order_by).options(*options)
        )
        if with_for_update:
            stmt = stmt.with_for_update()
        return await self.session.scalar(stmt)

    async def create(self, **kwargs: dict[str, Any]) -> ModelClass:
        instance = self.model(**kwargs)
        await self.session.add(instance=instance)
        await self.session.flush()
        await self.session.refresh(instance=instance)
        return instance

    async def delete(
        self,
        *conditions: ColumnElement[bool],
        options: Sequence[ORMOption] = (),
    ) -> ModelClass | None:
        stmt = delete(self.model).where(*conditions).options(*options)
        result = await self.session.execute(stmt)
        await self.session.flush()
        return result.scalar_one_or_none()

    async def update(
        self,
        *conditions: ColumnElement[bool],
        options: Sequence[ORMOption] = (),
        **kwargs: dict[str, Any],
    ) -> ModelClass | None:
        instance = await self.fetch_one_or_none(*conditions, options=options)
        if not instance:
            return None

        for key, val in kwargs.items():
            setattr(instance, key, val)

        await self.session.flush()
        return instance

    async def calculate_sum(
        self,
        column: ColumnElement[Any],
        *conditions: ColumnElement[bool],
    ) -> int:
        stmt = select(func.sum(column)).select_from(self.model).where(*conditions)

        result = await self.session.scalar(stmt)
        return result or 0

    async def fetch_all_annotated[AnnotationType](
        self,
        *conditions: ColumnElement[bool],
        annotations: Sequence[ColumnElement[AnnotationType]],
        options: Sequence[ORMOption] = (),
        order_by: Sequence[ColumnElement[Any]] = (),
    ) -> list[tuple[ModelClass, AnnotationType]]:
        stmt = (
            select(self.model, *annotations)
            .where(*conditions)
            .order_by(*order_by)
            .options(*options)
        )

        result = await self.session.execute(stmt)

        return list(result.all())

    async def commit(self) -> None:
        return self.session.commit()

    def transaction(self, *, nested: bool = False) -> AsyncSessionTransaction:
        """Взод в транзакцию."""
        if nested or self.session.in_transaction():
            return self.session.begin_nested()
        return self.session.begin()

