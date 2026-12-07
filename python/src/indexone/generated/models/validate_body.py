from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.validate_body_mutation import ValidateBodyMutation
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.validate_body_index_parameters import ValidateBodyIndexParameters
    from ..models.validate_body_schema import ValidateBodySchema


T = TypeVar("T", bound="ValidateBody")


@_attrs_define
class ValidateBody:
    """
    Attributes:
        dataset_id (str | Unset): Validate this dataset. Omit to validate a workflow instead. Example: dst_R4mVnQ8xL27p.
        source (str | Unset): s3 uri/key of an uploaded file to check BEFORE committing it. Omit to check the dataset's
            current data. Example: s3://prod-core-i1-datasets/dst_R4mVnQ8xL27p/fil_9c2/holdings.csv.
        mutation (ValidateBodyMutation | Unset): How `source` would be committed. `append` compares against the stored
            rows, so new dates and duplicates are visible; `replace` judges the file on its own. Default:
            ValidateBodyMutation.APPEND.
        schema (ValidateBodySchema | Unset): Column meanings to check against; defaults to the dataset's own. Omit on a
            dataset with no schema to get a `suggested_schema` back.
        resolve (bool | Unset): Confirm identifiers against the securities reference. `false` checks shape only and is
            much faster. Default: True.
        preview_rows (float | Unset): Rows of the incoming data to return with the report. Default: 10.0.
        index_parameters (ValidateBodyIndexParameters | Unset): Workflow to validate, when no `dataset_id` is given.
    """

    dataset_id: str | Unset = UNSET
    source: str | Unset = UNSET
    mutation: ValidateBodyMutation | Unset = ValidateBodyMutation.APPEND
    schema: ValidateBodySchema | Unset = UNSET
    resolve: bool | Unset = True
    preview_rows: float | Unset = 10.0
    index_parameters: ValidateBodyIndexParameters | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dataset_id = self.dataset_id

        source = self.source

        mutation: str | Unset = UNSET
        if not isinstance(self.mutation, Unset):
            mutation = self.mutation.value

        schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schema, Unset):
            schema = self.schema.to_dict()

        resolve = self.resolve

        preview_rows = self.preview_rows

        index_parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.index_parameters, Unset):
            index_parameters = self.index_parameters.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dataset_id is not UNSET:
            field_dict["dataset_id"] = dataset_id
        if source is not UNSET:
            field_dict["source"] = source
        if mutation is not UNSET:
            field_dict["mutation"] = mutation
        if schema is not UNSET:
            field_dict["schema"] = schema
        if resolve is not UNSET:
            field_dict["resolve"] = resolve
        if preview_rows is not UNSET:
            field_dict["preview_rows"] = preview_rows
        if index_parameters is not UNSET:
            field_dict["index_parameters"] = index_parameters

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.validate_body_index_parameters import ValidateBodyIndexParameters
        from ..models.validate_body_schema import ValidateBodySchema

        d = dict(src_dict)
        dataset_id = d.pop("dataset_id", UNSET)

        source = d.pop("source", UNSET)

        _mutation = d.pop("mutation", UNSET)
        mutation: ValidateBodyMutation | Unset
        if isinstance(_mutation, Unset):
            mutation = UNSET
        else:
            mutation = ValidateBodyMutation(_mutation)

        _schema = d.pop("schema", UNSET)
        schema: ValidateBodySchema | Unset
        if isinstance(_schema, Unset):
            schema = UNSET
        else:
            schema = ValidateBodySchema.from_dict(_schema)

        resolve = d.pop("resolve", UNSET)

        preview_rows = d.pop("preview_rows", UNSET)

        _index_parameters = d.pop("index_parameters", UNSET)
        index_parameters: ValidateBodyIndexParameters | Unset
        if isinstance(_index_parameters, Unset):
            index_parameters = UNSET
        else:
            index_parameters = ValidateBodyIndexParameters.from_dict(_index_parameters)

        validate_body = cls(
            dataset_id=dataset_id,
            source=source,
            mutation=mutation,
            schema=schema,
            resolve=resolve,
            preview_rows=preview_rows,
            index_parameters=index_parameters,
        )

        validate_body.additional_properties = d
        return validate_body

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
