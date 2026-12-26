from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutput:
    object: str
    id: str
    service_account_id: str
    consumer_group: ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup
    is_default: bool
    created_at: datetime
    consumer_profile: Optional[ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile] = None


class mapManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup:
        return ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile:
        return ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutput:
        return ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        service_account_id=data.get('service_account_id'),
        consumer_group=mapManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        is_default=data.get('is_default'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceIntegrationsServiceAccountsGrantsUpdateBody:
    is_default: Optional[bool] = None


class mapManagementInstanceIntegrationsServiceAccountsGrantsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceIntegrationsServiceAccountsGrantsUpdateBody:
        return ManagementInstanceIntegrationsServiceAccountsGrantsUpdateBody(
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceIntegrationsServiceAccountsGrantsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

