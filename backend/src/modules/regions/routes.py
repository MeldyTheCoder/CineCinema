# noqa: CPY001
import fastapi
from backend.src.modules.regions.dependencies import RegionsServiceDep
from backend.src.modules.regions.dto import RegionsListResponseDto

router = fastapi.APIRouter(
    prefix="/regions",
    tags=["Регионы"],
)


@router.get("/", name="Вывод всех регионов")
async def get_regions(service: RegionsServiceDep) -> RegionsListResponseDto:
    return await service.get_regions()
