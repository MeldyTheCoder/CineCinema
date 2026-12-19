# noqa: CPY001
import fastapi
from backend.src.modules.announcements.dependencies import AnnouncementsServiceDep

router = fastapi.APIRouter(
    prefix="/announcements",
    tags=["Анонсы фильмов"],
)


@router.get("/", name="Вывод всех карточек премьер")
async def get_announcements(service: AnnouncementsServiceDep):  # noqa: ANN201
    return await service.get_active_announcements()
