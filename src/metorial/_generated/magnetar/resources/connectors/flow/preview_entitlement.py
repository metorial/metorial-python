from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsFlowPreviewEntitlementOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ConnectorsFlowPreviewEntitlementOutputConsumerGroups:
    object: str
    id: str
    name: str
    via: str
@dataclass
class ConnectorsFlowPreviewEntitlementOutputAudiences:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts:
    object: str
    id: str
    name: str
    is_default: bool
@dataclass
class ConnectorsFlowPreviewEntitlementOutputProviders:
    object: str
    integration_provider_id: str
    status: str
    personal_connection_allowed: bool
    service_accounts: List[ConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts]
    integration_id: Optional[str] = None
@dataclass
class ConnectorsFlowPreviewEntitlementOutput:
    object: str
    connector_id: str
    draft_revision: float
    draft_has_errors: bool
    consumer_groups: List[ConnectorsFlowPreviewEntitlementOutputConsumerGroups]
    status: str
    audiences: List[ConnectorsFlowPreviewEntitlementOutputAudiences]
    entrypoint_ids: List[str]
    providers: List[ConnectorsFlowPreviewEntitlementOutputProviders]
    consumer_profile: Optional[ConnectorsFlowPreviewEntitlementOutputConsumerProfile] = None


class mapConnectorsFlowPreviewEntitlementOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPreviewEntitlementOutputConsumerProfile:
        return ConnectorsFlowPreviewEntitlementOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPreviewEntitlementOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPreviewEntitlementOutputConsumerGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPreviewEntitlementOutputConsumerGroups:
        return ConnectorsFlowPreviewEntitlementOutputConsumerGroups(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        via=data.get('via')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPreviewEntitlementOutputConsumerGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPreviewEntitlementOutputAudiences:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPreviewEntitlementOutputAudiences:
        return ConnectorsFlowPreviewEntitlementOutputAudiences(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPreviewEntitlementOutputAudiences, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts:
        return ConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPreviewEntitlementOutputProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPreviewEntitlementOutputProviders:
        return ConnectorsFlowPreviewEntitlementOutputProviders(
        object=data.get('object'),
        integration_provider_id=data.get('integration_provider_id'),
        integration_id=data.get('integration_id'),
        status=data.get('status'),
        personal_connection_allowed=data.get('personal_connection_allowed'),
        service_accounts=[mapConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts.from_dict(item) for item in data.get('service_accounts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPreviewEntitlementOutputProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowPreviewEntitlementOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPreviewEntitlementOutput:
        return ConnectorsFlowPreviewEntitlementOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        draft_revision=data.get('draft_revision'),
        draft_has_errors=data.get('draft_has_errors'),
        consumer_profile=mapConnectorsFlowPreviewEntitlementOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        consumer_groups=[mapConnectorsFlowPreviewEntitlementOutputConsumerGroups.from_dict(item) for item in data.get('consumer_groups', []) if item],
        status=data.get('status'),
        audiences=[mapConnectorsFlowPreviewEntitlementOutputAudiences.from_dict(item) for item in data.get('audiences', []) if item],
        entrypoint_ids=data.get('entrypoint_ids', []),
        providers=[mapConnectorsFlowPreviewEntitlementOutputProviders.from_dict(item) for item in data.get('providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPreviewEntitlementOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsFlowPreviewEntitlementBody:
    consumer_profile_id: Optional[str] = None
    consumer_group_ids: Optional[List[str]] = None


class mapConnectorsFlowPreviewEntitlementBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowPreviewEntitlementBody:
        return ConnectorsFlowPreviewEntitlementBody(
        consumer_profile_id=data.get('consumer_profile_id'),
        consumer_group_ids=data.get('consumer_group_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowPreviewEntitlementBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

