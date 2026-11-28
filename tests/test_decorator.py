from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from aiohttp_autodocs import PathParam, QueryParam, docs
from aiohttp_autodocs.decorator import OPENAPI_META_ATTR
from tests.conftest import SampleItem


def test_docs_decorator_default_attributes():
    @docs()
    async def handler(request):
        pass

    meta = getattr(handler, OPENAPI_META_ATTR, None)
    assert meta is not None
    assert meta["summary"] == ""
    assert meta["description"] == ""
    assert meta["tags"] == []
    assert meta["request_body"] is None
    assert meta["response"] is None
    assert meta["response_list"] is False
    assert meta["responses"] == {}
    assert meta["query_params"] == []
    assert meta["path_params"] == []
    assert meta["security"] is None
    assert meta["deprecated"] is False
    assert meta["include_in_schema"] is True
    assert meta["operation_id"] is None


def test_docs_decorator_custom_attributes():
    qp = QueryParam("filter", openapi_type="string", description="Filter item", required=False)
    pp = PathParam("item_id", openapi_type="integer", description="ID")

    @docs(
        summary="Get item",
        description="Detailed description",
        tags=["Items"],
        request_body=SampleItem,
        response=SampleItem,
        response_list=True,
        responses={200: SampleItem, 404: None},
        query_params=[qp],
        path_params=[pp],
        security=["BearerAuth"],
        deprecated=True,
        include_in_schema=False,
        operation_id="customGetItem",
    )
    async def handler(request):
        pass

    meta = getattr(handler, OPENAPI_META_ATTR)
    assert meta["summary"] == "Get item"
    assert meta["description"] == "Detailed description"
    assert meta["tags"] == ["Items"]
    assert meta["request_body"] is SampleItem
    assert meta["response"] is SampleItem
    assert meta["response_list"] is True
    assert meta["responses"] == {200: SampleItem, 404: None}
    assert meta["query_params"] == [qp]
    assert meta["path_params"] == [pp]
    assert meta["security"] == ["BearerAuth"]
    assert meta["deprecated"] is True
    assert meta["include_in_schema"] is False
    assert meta["operation_id"] == "customGetItem"


def test_param_dataclasses_defaults_and_immutability():
    qp = QueryParam("severity")
    assert qp.name == "severity"
    assert qp.openapi_type == "string"
    assert qp.description == ""
    assert qp.required is False

    pp = PathParam("alarm_id")
    assert pp.name == "alarm_id"
    assert pp.openapi_type == "string"
    assert pp.description == ""

    with pytest.raises(FrozenInstanceError):
        qp.name = "other"  # type: ignore[misc]
    with pytest.raises(FrozenInstanceError):
        pp.openapi_type = "integer"  # type: ignore[misc]


def test_docs_rejects_bare_tuples():
    with pytest.raises(TypeError, match="QueryParam"):
        docs(query_params=[("severity", "string", "Filter by severity", False)])  # type: ignore[list-item]

    with pytest.raises(TypeError, match="PathParam"):
        docs(path_params=[("alarm_id", "integer", "The PK")])  # type: ignore[list-item]
