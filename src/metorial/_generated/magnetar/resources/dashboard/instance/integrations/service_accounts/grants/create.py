from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput:
    object: str
    id: str
    service_account_id: str
    consumer_group: DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup
    is_default: bool
    created_at: datetime
    consumer_profile: Optional[DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile] = None


class mapDashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup:
        return DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile:
        return DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput:
        return DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        service_account_id=data.get('service_account_id'),
        consumer_group=mapDashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapDashboardInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        is_default=data.get('is_default'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsCreateBody:
    consumer_group_id: Optional[str] = None
    consumer_profile_id: Optional[str] = None
    is_default: Optional[bool] = None


class mapDashboardInstanceIntegrationsServiceAccountsGrantsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsCreateBody:
        return DashboardInstanceIntegrationsServiceAccountsGrantsCreateBody(
        consumer_group_id=data.get('consumer_group_id'),
        consumer_profile_id=data.get('consumer_profile_id'),
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

