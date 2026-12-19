# noqa: CPY001
import io
from pathlib import Path
from typing import AsyncIterator

import fastapi
import uvicorn
from fastapi.concurrency import asynccontextmanager
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import StreamingResponse

from backend.src.core import settings
from backend.src.core.database import close_database
from backend.src.modules.actors import routes as actors_routes
from backend.src.modules.announcements import routes as announcements_routes
from backend.src.modules.bonus_logs import routes as bonus_routes
from backend.src.modules.films import routes as films_routes
from backend.src.modules.halls import routes as halls_routes
from backend.src.modules.offices import routes as offices_routes
from backend.src.modules.orders import routes as orders_routes
from backend.src.modules.payments import routes as payments_routes
from backend.src.modules.regions import routes as regions_routes
from backend.src.modules.schedule import routes as schedule_routes
from backend.src.modules.seats import routes as seats_routes
from backend.src.modules.users import routes as users_routes


@asynccontextmanager
async def lifespan(_: fastapi.FastAPI) -> AsyncIterator[None]:
    try:
        yield
    finally:
        await close_database()

app = fastapi.FastAPI(
    title="CineVision Backend",
    debug=settings.DEBUG,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/media/{file_path:path}/", name="Вывод media-файлов")
async def get_media(file_path: str) -> StreamingResponse:
    file_path = settings.MEDIA_ROOT / file_path
    if not file_path.is_file() or not file_path.exists():
        raise fastapi.HTTPException(
            status_code=404,
            detail="Файл не найден.",
        )
    with Path.open(file_path, "rb") as file:
        image_stream = io.BytesIO(file.read())

    return StreamingResponse(content=image_stream, media_type="image")


app.include_router(actors_routes.router)
app.include_router(schedule_routes.router)
app.include_router(bonus_routes.router)
app.include_router(films_routes.router)
app.include_router(halls_routes.router)
app.include_router(orders_routes.router)
app.include_router(regions_routes.router)
app.include_router(users_routes.router)
app.include_router(offices_routes.router)
app.include_router(payments_routes.router)
app.include_router(announcements_routes.router)
app.include_router(seats_routes.router)

if __name__ == "__main__":
    uvicorn.run(
        host=settings.HOST,
        port=settings.PORT,
        app=app,
    )
