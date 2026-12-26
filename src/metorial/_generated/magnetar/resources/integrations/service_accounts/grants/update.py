from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class IntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class IntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class IntegrationsServiceAccountsGrantsUpdateOutput:
    object: str
    id: str
    service_account_id: str
    consumer_group: IntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup
    is_default: bool
    created_at: datetime
    consumer_profile: Optional[IntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile] = None


class mapIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup:
        return IntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile:
        return IntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapIntegrationsServiceAccountsGrantsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsUpdateOutput:
        return IntegrationsServiceAccountsGrantsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        service_account_id=data.get('service_account_id'),
        consumer_group=mapIntegrationsServiceAccountsGrantsUpdateOutputConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        consumer_profile=mapIntegrationsServiceAccountsGrantsUpdateOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        is_default=data.get('is_default'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class IntegrationsServiceAccountsGrantsUpdateBody:
    is_default: Optional[bool] = None


class mapIntegrationsServiceAccountsGrantsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsServiceAccountsGrantsUpdateBody:
        return IntegrationsServiceAccountsGrantsUpdateBody(
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsServiceAccountsGrantsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

