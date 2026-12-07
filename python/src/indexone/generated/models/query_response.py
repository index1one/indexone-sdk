from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.query_response_figi_symbols import QueryResponseFigiSymbols
    from ..models.query_response_items_item import QueryResponseItemsItem


T = TypeVar("T", bound="QueryResponse")


@_attrs_define
class QueryResponse:
    """Response envelope of `GET /query`.

    Attributes:
        items (list[QueryResponseItemsItem] | Unset): The matching rows, in sort-key order (ascending unless
            `order=descending`).
        count (int | Unset): Number of rows in `items` (not the total matching count).
        cursor (None | str | Unset): Opaque base64 continuation token. Present only when `limit` was reached and more
            rows exist; pass it back as `cursor` to resume. `null` means the partition was exhausted.
        figi_symbols (QueryResponseFigiSymbols | Unset): Only present when `map_symbols=true`: FIGI to ticker-symbol
            lookup covering every identifier found anywhere in `items`.
    """

    items: list[QueryResponseItemsItem] | Unset = UNSET
    count: int | Unset = UNSET
    cursor: None | str | Unset = UNSET
    figi_symbols: QueryResponseFigiSymbols | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        count = self.count

        cursor: None | str | Unset
        if isinstance(self.cursor, Unset):
            cursor = UNSET
        else:
            cursor = self.cursor

        figi_symbols: dict[str, Any] | Unset = UNSET
        if not isinstance(self.figi_symbols, Unset):
            figi_symbols = self.figi_symbols.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items
        if count is not UNSET:
            field_dict["count"] = count
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if figi_symbols is not UNSET:
            field_dict["figi_symbols"] = figi_symbols

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.query_response_figi_symbols import QueryResponseFigiSymbols
        from ..models.query_response_items_item import QueryResponseItemsItem

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[QueryResponseItemsItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = QueryResponseItemsItem.from_dict(items_item_data)

                items.append(items_item)

        count = d.pop("count", UNSET)

        def _parse_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cursor = _parse_cursor(d.pop("cursor", UNSET))

        _figi_symbols = d.pop("figi_symbols", UNSET)
        figi_symbols: QueryResponseFigiSymbols | Unset
        if isinstance(_figi_symbols, Unset):
            figi_symbols = UNSET
        else:
            figi_symbols = QueryResponseFigiSymbols.from_dict(_figi_symbols)

        query_response = cls(
            items=items,
            count=count,
            cursor=cursor,
            figi_symbols=figi_symbols,
        )

        query_response.additional_properties = d
        return query_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
