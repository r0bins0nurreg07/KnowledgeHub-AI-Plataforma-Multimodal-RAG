import asyncio
from types import SimpleNamespace
from uuid import uuid4

import pytest

from app.core.exceptions import BadRequestException, NotFoundException
from app.rag.chunking import chunk_text
from app.services.chat_service import ChatService
from app.services.document_service import DocumentService


class FakeRepository:
    def __init__(self, item=None):
        self.item = item

    async def get_by_id(self, _):
        return self.item

    async def save(self, item):
        return item


class AllowAll:
    async def get(self, *_):
        return None


def test_chunking_divide_con_solapamiento():
    chunks = chunk_text("a" * 1800, chunk_size=1000, overlap=200)

    assert [len(chunk) for chunk in chunks] == [1000, 1000, 200]
    assert chunk_text("   ") == []


def test_renombrar_documento_conserva_la_extension():
    document = SimpleNamespace(filename="a.pdf", extension="pdf", workspace_id=uuid4())
    service = DocumentService(FakeRepository(document), AllowAll())

    result = asyncio.run(service.rename(uuid4(), uuid4(), "Politica de vacaciones"))

    assert result.filename == "Politica de vacaciones.pdf"


def test_subir_formato_no_soportado_falla():
    service = DocumentService(FakeRepository(), AllowAll())

    with pytest.raises(BadRequestException):
        asyncio.run(service.upload(uuid4(), uuid4(), "virus.exe", "application/x-msdownload", b"x"))


def test_renombrar_chat_inexistente_falla():
    service = ChatService(FakeRepository(None), None, AllowAll())

    with pytest.raises(NotFoundException):
        asyncio.run(service.rename(uuid4(), uuid4(), "nuevo"))
