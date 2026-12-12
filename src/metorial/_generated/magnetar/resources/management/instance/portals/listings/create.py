from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstancePortalsListingsCreateOutputGroups:
    id: str
    name: str
    index: float
    description: Optional[str] = None
@dataclass
class ManagementInstancePortalsListingsCreateOutput:
    object: str
    id: str
    name: str
    is_discoverable: bool
    access: Dict[str, Any]
    groups: List[ManagementInstancePortalsListingsCreateOutputGroups]
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    readme: Optional[str] = None
    integration_id: Optional[str] = None


class mapManagementInstancePortalsListingsCreateOutputGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstancePortalsListingsCreateOutputGroups:
        return ManagementInstancePortalsListingsCreateOutputGroups(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        index=data.get('index')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstancePortalsListingsCreateOutputGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstancePortalsListingsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstancePortalsListingsCreateOutput:
        return ManagementInstancePortalsListingsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        readme=data.get('readme'),
        is_discoverable=data.get('is_discoverable'),
        integration_id=data.get('integration_id'),
        access=data.get('access'),
        groups=[mapManagementInstancePortalsListingsCreateOutputGroups.from_dict(item) for item in data.get('groups', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstancePortalsListingsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstancePortalsListingsCreateBody:
    access: Dict[str, Any]
    name: Optional[str] = None
    description: Optional[str] = None
    readme: Optional[str] = None
    is_discoverable: Optional[bool] = None


class mapManagementInstancePortalsListingsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstancePortalsListingsCreateBody:
        return ManagementInstancePortalsListingsCreateBody(
        name=data.get('name'),
        description=data.get('description'),
        readme=data.get('readme'),
        is_discoverable=data.get('is_discoverable'),
        access=data.get('access')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstancePortalsListingsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

