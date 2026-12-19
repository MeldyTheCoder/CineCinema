import datetime as dt  # noqa: CPY001
import secrets

import jwt
import redis.asyncio as redis
from backend.src.core import settings
from backend.src.core.base.services import BaseService
from backend.src.modules.users import exceptions

REDIS_HOST, REDIS_PORT = settings.REDIS_URL.split(":", 2)
DIGEST = "sha256"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


class SsoService(BaseService):
    repository_class = None

    redis_client = redis.Redis(
        host=REDIS_HOST,
        port=REDIS_PORT,
        db=0,
        decode_responses=True,
    )

    async def generate_phone_code(self, phone: str) -> str:
        otp = f"{secrets.randbelow(1_000_000):06d}"
        code_sent = await self.redis_client.get(phone)
        if code_sent:
            return str(code_sent)

        await self.redis_client.setex(phone, 300, otp)
        return otp

    async def check_phone_code(self, phone: str, code_input: str) -> bool:
        code_exact = await self.redis_client.get(phone)
        if not code_exact:
            return False

        code_valid = code_exact == code_input
        if code_valid:
            await self.redis_client.delete(phone)

        return code_valid

    def check_user_auth(self, token: str) -> str:
        try:
            payload = jwt.decode(token, settings.PRIVATE_KEY, algorithms=[ALGORITHM])
            phone: str = payload.get("sub")

            if phone is None:
                raise exceptions.INCORRECT_LOGIN_DATA_EXCEPTION

        except jwt.exceptions.PyJWTError as error:
            raise exceptions.INCORRECT_LOGIN_DATA_EXCEPTION from error

        return phone

    def create_access_token(
        self,
        phone: str,
    ) -> tuple[str, str]:
        expire = dt.datetime.now(dt.UTC) + dt.timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES,
        )
        to_encode = {"sub": phone, "exp": expire}
        access_token = jwt.encode(
            to_encode,
            settings.PRIVATE_KEY,
            algorithm=ALGORITHM,
        )

        return access_token, "Bearer"
