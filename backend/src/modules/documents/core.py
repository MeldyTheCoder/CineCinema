# noqa: CPY001
from pathlib import Path

import jinja2
from backend.src.core import settings
from backend.src.modules.documents.types import ReceiptTemplateData, TicketTemplateData


class BaseDocument[TemplateDataType]:
    template_filename: str = None

    @classmethod
    def get_template(cls) -> jinja2.Template:
        with Path.open(
            settings.PROJECT_ROOT
            / "storage"
            / "document_templates"
            / cls.template_filename,
        ) as file:
            return jinja2.Template(file.read(), enable_async=True)

    @classmethod
    async def render(cls, data: TemplateDataType) -> str | bytes:
        return await cls.get_template().render_async(**data)


class TicketDocument(BaseDocument[TicketTemplateData]):
    template_filename = "ticket.html"

class ReceiptDocument(BaseDocument[ReceiptTemplateData]):
    template_filename = "receipt.html"
