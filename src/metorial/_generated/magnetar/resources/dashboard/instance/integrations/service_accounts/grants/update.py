from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput:
    object: str
    id: str
    service_account_id: str
    consumer_group: DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup
    is_default: bool
    created_at: datetime
    consumer_profile: Optional[DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile] = None


class mapDashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup:
        return DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile:
        return DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput:
        return DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        service_account_id=data.get('service_account_id'),
        consumer_group=mapDashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapDashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        is_default=data.get('is_default'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceIntegrationsServiceAccountsGrantsUpdateBody:
    is_default: Optional[bool] = None


class mapDashboardInstanceIntegrationsServiceAccountsGrantsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceIntegrationsServiceAccountsGrantsUpdateBody:
        return DashboardInstanceIntegrationsServiceAccountsGrantsUpdateBody(
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceIntegrationsServiceAccountsGrantsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

