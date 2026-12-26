from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerProvidersFiltersGetOutputFiltersOptions:
    object: str
    id: str
    name: str
    type: str
@dataclass
class ConsumerProvidersFiltersGetOutputFilters:
    object: str
    id: str
    name: str
    options: List[ConsumerProvidersFiltersGetOutputFiltersOptions]
@dataclass
class ConsumerProvidersFiltersGetOutput:
    object: str
    filters: List[ConsumerProvidersFiltersGetOutputFilters]


class mapConsumerProvidersFiltersGetOutputFiltersOptions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerProvidersFiltersGetOutputFiltersOptions:
        return ConsumerProvidersFiltersGetOutputFiltersOptions(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        type=data.get('type')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerProvidersFiltersGetOutputFiltersOptions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerProvidersFiltersGetOutputFilters:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerProvidersFiltersGetOutputFilters:
        return ConsumerProvidersFiltersGetOutputFilters(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        options=[mapConsumerProvidersFiltersGetOutputFiltersOptions.from_dict(item) for item in data.get('options', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerProvidersFiltersGetOutputFilters, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerProvidersFiltersGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerProvidersFiltersGetOutput:
        return ConsumerProvidersFiltersGetOutput(
        object=data.get('object'),
        filters=[mapConsumerProvidersFiltersGetOutputFilters.from_dict(item) for item in data.get('filters', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerProvidersFiltersGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

