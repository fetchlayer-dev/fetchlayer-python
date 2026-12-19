"""Base class of every response model."""

from __future__ import annotations

import warnings
from typing import Any, Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    PrivateAttr,
    ValidationError,
    ValidationInfo,
    ValidatorFunctionWrapHandler,
    field_validator,
)

__all__ = ["FetchLayerModel", "FetchLayerSchemaWarning"]


class FetchLayerSchemaWarning(UserWarning):
    """A response field did not match its declared type; the raw value was kept."""


_warned: set[tuple[str, str]] = set()


class FetchLayerModel(BaseModel):
    """A FetchLayer response object.

    * Attributes are snake_case; the API's own camelCase names work too
      (``model.next_cursor`` and ``Model.model_validate({"nextCursor": ...})``).
    * Fields the API adds after this SDK was released are kept, never rejected:
      read them from ``model.model_extra`` or with ``model["newField"]``.
    * A field whose value does not match its declared type keeps the raw value
      (and emits a :class:`FetchLayerSchemaWarning`) instead of failing the call.
    * ``model.to_dict()`` returns the JSON exactly as the API sent it.
    """

    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
        protected_namespaces=(),
        use_attribute_docstrings=True,
        arbitrary_types_allowed=True,
    )

    _request_id: Optional[str] = PrivateAttr(default=None)

    @field_validator("*", mode="wrap")
    @classmethod
    def _lenient(cls, value: Any, handler: ValidatorFunctionWrapHandler, info: ValidationInfo) -> Any:
        try:
            return handler(value)
        except ValidationError:
            key = (cls.__name__, info.field_name or "?")
            if key not in _warned:
                _warned.add(key)
                warnings.warn(
                    f"FetchLayer: {cls.__name__}.{info.field_name} had an unexpected type "
                    f"({type(value).__name__}); keeping the raw value.",
                    FetchLayerSchemaWarning,
                    stacklevel=2,
                )
            return value

    @property
    def request_id(self) -> Optional[str]:
        """The X-Request-Id of the response this object came from (quote it in support requests)."""
        return self._request_id

    def to_dict(self) -> dict[str, Any]:
        """The object as JSON-ready data, with the API's own field names."""
        return self.model_dump(mode="json", by_alias=True, exclude_unset=True)

    def __getitem__(self, key: str) -> Any:
        """Look a field up by its API name (``tweet["favoriteCount"]``), including new fields."""
        for name, info in type(self).model_fields.items():
            if key == name or key == info.alias:
                return getattr(self, name)
        extra = self.model_extra or {}
        if key in extra:
            return extra[key]
        raise KeyError(key)

    def get(self, key: str, default: Any = None) -> Any:
        """Like :meth:`__getitem__`, with a default."""
        try:
            return self[key]
        except KeyError:
            return default
