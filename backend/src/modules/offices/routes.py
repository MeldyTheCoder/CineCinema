# noqa: CPY001
import fastapi
from backend.src.modules.offices.dependencies import OfficesServiceDep
from backend.src.modules.offices.dto import OfficesListResponseDto

router = fastapi.APIRouter(
    prefix="/offices",
    tags=["Офисы и филиалы"],
)


@router.get("/by-region/{region_id}/", name="Вывод всех офисов региона")
async def get_offices(
    region_id: int, service: OfficesServiceDep,
) -> OfficesListResponseDto:
    return await service.get_offices_by_region(region_id=region_id)
