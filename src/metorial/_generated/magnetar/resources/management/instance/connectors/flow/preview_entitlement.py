from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups:
    object: str
    id: str
    name: str
    via: str
@dataclass
class ManagementInstanceConnectorsFlowPreviewEntitlementOutputAudiences:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts:
    object: str
    id: str
    name: str
    is_default: bool
@dataclass
class ManagementInstanceConnectorsFlowPreviewEntitlementOutputProviders:
    object: str
    integration_provider_id: str
    status: str
    personal_connection_allowed: bool
    service_accounts: List[ManagementInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts]
    integration_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsFlowPreviewEntitlementOutput:
    object: str
    connector_id: str
    draft_revision: float
    draft_has_errors: bool
    consumer_groups: List[ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups]
    status: str
    audiences: List[ManagementInstanceConnectorsFlowPreviewEntitlementOutputAudiences]
    entrypoint_ids: List[str]
    providers: List[ManagementInstanceConnectorsFlowPreviewEntitlementOutputProviders]
    consumer_profile: Optional[ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile] = None


class mapManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile:
        return ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups:
        return ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        via=data.get('via')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowPreviewEntitlementOutputAudiences:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowPreviewEntitlementOutputAudiences:
        return ManagementInstanceConnectorsFlowPreviewEntitlementOutputAudiences(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowPreviewEntitlementOutputAudiences, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts:
        return ManagementInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowPreviewEntitlementOutputProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowPreviewEntitlementOutputProviders:
        return ManagementInstanceConnectorsFlowPreviewEntitlementOutputProviders(
        object=data.get('object'),
        integration_provider_id=data.get('integration_provider_id'),
        integration_id=data.get('integration_id'),
        status=data.get('status'),
        personal_connection_allowed=data.get('personal_connection_allowed'),
        service_accounts=[mapManagementInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts.from_dict(item) for item in data.get('service_accounts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowPreviewEntitlementOutputProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowPreviewEntitlementOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowPreviewEntitlementOutput:
        return ManagementInstanceConnectorsFlowPreviewEntitlementOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        draft_revision=data.get('draft_revision'),
        draft_has_errors=data.get('draft_has_errors'),
        consumer_profile=mapManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        consumer_groups=[mapManagementInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups.from_dict(item) for item in data.get('consumer_groups', []) if item],
        status=data.get('status'),
        audiences=[mapManagementInstanceConnectorsFlowPreviewEntitlementOutputAudiences.from_dict(item) for item in data.get('audiences', []) if item],
        entrypoint_ids=data.get('entrypoint_ids', []),
        providers=[mapManagementInstanceConnectorsFlowPreviewEntitlementOutputProviders.from_dict(item) for item in data.get('providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowPreviewEntitlementOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsFlowPreviewEntitlementBody:
    consumer_profile_id: Optional[str] = None
    consumer_group_ids: Optional[List[str]] = None


class mapManagementInstanceConnectorsFlowPreviewEntitlementBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowPreviewEntitlementBody:
        return ManagementInstanceConnectorsFlowPreviewEntitlementBody(
        consumer_profile_id=data.get('consumer_profile_id'),
        consumer_group_ids=data.get('consumer_group_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowPreviewEntitlementBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

