from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class PortalsAccessDeleteOutputListing:
    id: str
    name: str
    is_discoverable: bool
    description: Optional[str] = None
@dataclass
class PortalsAccessDeleteOutputConsumerGroup:
    object: str
    id: str
    status: str
    name: str
    is_default: bool
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
@dataclass
class PortalsAccessDeleteOutput:
    object: str
    id: str
    origin: str
    name: str
    access: Dict[str, Any]
    consumer_group: PortalsAccessDeleteOutputConsumerGroup
    created_at: datetime
    updated_at: datetime
    access_level: Optional[str] = None
    description: Optional[str] = None
    readme: Optional[str] = None
    integration_id: Optional[str] = None
    listing: Optional[PortalsAccessDeleteOutputListing] = None


class mapPortalsAccessDeleteOutputListing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> PortalsAccessDeleteOutputListing:
        return PortalsAccessDeleteOutputListing(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        is_discoverable=data.get('is_discoverable')
        )

    @staticmethod
    def to_dict(value: Union[PortalsAccessDeleteOutputListing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapPortalsAccessDeleteOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> PortalsAccessDeleteOutputConsumerGroup:
        return PortalsAccessDeleteOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        name=data.get('name'),
        description=data.get('description'),
        is_default=data.get('is_default'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[PortalsAccessDeleteOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapPortalsAccessDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> PortalsAccessDeleteOutput:
        return PortalsAccessDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        access_level=data.get('access_level'),
        origin=data.get('origin'),
        name=data.get('name'),
        description=data.get('description'),
        readme=data.get('readme'),
        integration_id=data.get('integration_id'),
        listing=mapPortalsAccessDeleteOutputListing.from_dict(data.get('listing')) if data.get('listing') else None,
        access=data.get('access'),
        consumer_group=mapPortalsAccessDeleteOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[PortalsAccessDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

