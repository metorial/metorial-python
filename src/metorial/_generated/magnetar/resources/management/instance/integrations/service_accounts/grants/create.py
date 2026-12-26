from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutput:
    object: str
    id: str
    service_account_id: str
    consumer_group: ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup
    is_default: bool
    created_at: datetime
    consumer_profile: Optional[ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile] = None


class mapManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup:
        return ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile:
        return ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsServiceAccountsGrantsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutput:
        return ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        service_account_id=data.get('service_account_id'),
        consumer_group=mapManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapManagementInstanceIntegrationsServiceAccountsGrantsCreateOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        is_default=data.get('is_default'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsCreateBody:
    consumer_group_id: Optional[str] = None
    consumer_profile_id: Optional[str] = None
    is_default: Optional[bool] = None


class mapManagementInstanceIntegrationsServiceAccountsGrantsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsCreateBody:
        return ManagementInstanceIntegrationsServiceAccountsGrantsCreateBody(
        consumer_group_id=data.get('consumer_group_id'),
        consumer_profile_id=data.get('consumer_profile_id'),
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

