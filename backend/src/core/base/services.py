# noqa: CPY001
import functools
import typing

import sqlalchemy

Params = typing.ParamSpec("Params")
Returns = typing.TypeVar("Returns")

def transaction_only(
    func: typing.Callable[Params, Returns],
) -> typing.Callable[Params, Returns]:
    @functools.wraps(func)
    async def wrapper(cls, *args: Params.args, **kwargs: Params.kwargs) -> Returns:  # noqa: ANN001
        if not cls.repository.session.in_transaction():
            msg = f"{func.__qualname__} должна быть вызвана в транзакции."
            raise RuntimeError(
                msg,
            )

        return await func(cls, *args, **kwargs)

    return wrapper

class BaseService[RepositoryType]:
    repository_class: RepositoryType = RepositoryType

    def __init__(self, session: sqlalchemy.ext.asyncio.AsyncSession) -> None:
        """Initialize the service with a database session."""
        if not session or not self.repository_class:
            return

        self.repository: RepositoryType = self.repository_class(session)

    @classmethod
    async def get_service(
        cls,
        session: sqlalchemy.ext.asyncio.AsyncSession,
    ) -> typing.Self:
        """Get an instance of the service with the provided database session."""
        return cls(session)
