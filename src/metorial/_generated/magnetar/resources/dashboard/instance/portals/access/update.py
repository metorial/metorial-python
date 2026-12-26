from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstancePortalsAccessUpdateOutputListing:
    id: str
    name: str
    is_discoverable: bool
    description: Optional[str] = None
@dataclass
class DashboardInstancePortalsAccessUpdateOutputConsumerGroup:
    object: str
    id: str
    status: str
    name: str
    is_default: bool
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
@dataclass
class DashboardInstancePortalsAccessUpdateOutput:
    object: str
    id: str
    origin: str
    name: str
    access: Dict[str, Any]
    consumer_group: DashboardInstancePortalsAccessUpdateOutputConsumerGroup
    created_at: datetime
    updated_at: datetime
    access_level: Optional[str] = None
    description: Optional[str] = None
    readme: Optional[str] = None
    integration_id: Optional[str] = None
    listing: Optional[DashboardInstancePortalsAccessUpdateOutputListing] = None


class mapDashboardInstancePortalsAccessUpdateOutputListing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstancePortalsAccessUpdateOutputListing:
        return DashboardInstancePortalsAccessUpdateOutputListing(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        is_discoverable=data.get('is_discoverable')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstancePortalsAccessUpdateOutputListing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstancePortalsAccessUpdateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstancePortalsAccessUpdateOutputConsumerGroup:
        return DashboardInstancePortalsAccessUpdateOutputConsumerGroup(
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
    def to_dict(value: Union[DashboardInstancePortalsAccessUpdateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstancePortalsAccessUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstancePortalsAccessUpdateOutput:
        return DashboardInstancePortalsAccessUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        access_level=data.get('access_level'),
        origin=data.get('origin'),
        name=data.get('name'),
        description=data.get('description'),
        readme=data.get('readme'),
        integration_id=data.get('integration_id'),
        listing=mapDashboardInstancePortalsAccessUpdateOutputListing.from_dict(data.get('listing')) if data.get('listing') else None,
        access=data.get('access'),
        consumer_group=mapDashboardInstancePortalsAccessUpdateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstancePortalsAccessUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstancePortalsAccessUpdateBody:
    name: Optional[str] = None
    description: Optional[str] = None
    readme: Optional[str] = None
    permission: Optional[str] = None


class mapDashboardInstancePortalsAccessUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstancePortalsAccessUpdateBody:
        return DashboardInstancePortalsAccessUpdateBody(
        name=data.get('name'),
        description=data.get('description'),
        readme=data.get('readme'),
        permission=data.get('permission')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstancePortalsAccessUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

