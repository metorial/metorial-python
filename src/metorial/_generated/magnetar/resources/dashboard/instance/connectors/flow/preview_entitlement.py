from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups:
    object: str
    id: str
    name: str
    via: str
@dataclass
class DashboardInstanceConnectorsFlowPreviewEntitlementOutputAudiences:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts:
    object: str
    id: str
    name: str
    is_default: bool
@dataclass
class DashboardInstanceConnectorsFlowPreviewEntitlementOutputProviders:
    object: str
    integration_provider_id: str
    status: str
    personal_connection_allowed: bool
    service_accounts: List[DashboardInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts]
    integration_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsFlowPreviewEntitlementOutput:
    object: str
    connector_id: str
    draft_revision: float
    draft_has_errors: bool
    consumer_groups: List[DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups]
    status: str
    audiences: List[DashboardInstanceConnectorsFlowPreviewEntitlementOutputAudiences]
    entrypoint_ids: List[str]
    providers: List[DashboardInstanceConnectorsFlowPreviewEntitlementOutputProviders]
    consumer_profile: Optional[DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile] = None


class mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile:
        return DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups:
        return DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        via=data.get('via')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputAudiences:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPreviewEntitlementOutputAudiences:
        return DashboardInstanceConnectorsFlowPreviewEntitlementOutputAudiences(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPreviewEntitlementOutputAudiences, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts:
        return DashboardInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        is_default=data.get('is_default')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPreviewEntitlementOutputProviders:
        return DashboardInstanceConnectorsFlowPreviewEntitlementOutputProviders(
        object=data.get('object'),
        integration_provider_id=data.get('integration_provider_id'),
        integration_id=data.get('integration_id'),
        status=data.get('status'),
        personal_connection_allowed=data.get('personal_connection_allowed'),
        service_accounts=[mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputProvidersServiceAccounts.from_dict(item) for item in data.get('service_accounts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPreviewEntitlementOutputProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowPreviewEntitlementOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPreviewEntitlementOutput:
        return DashboardInstanceConnectorsFlowPreviewEntitlementOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        draft_revision=data.get('draft_revision'),
        draft_has_errors=data.get('draft_has_errors'),
        consumer_profile=mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerProfile.from_dict(data.get('consumer_profile')) if data.get('consumer_profile') else None,
        consumer_groups=[mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputConsumerGroups.from_dict(item) for item in data.get('consumer_groups', []) if item],
        status=data.get('status'),
        audiences=[mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputAudiences.from_dict(item) for item in data.get('audiences', []) if item],
        entrypoint_ids=data.get('entrypoint_ids', []),
        providers=[mapDashboardInstanceConnectorsFlowPreviewEntitlementOutputProviders.from_dict(item) for item in data.get('providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPreviewEntitlementOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsFlowPreviewEntitlementBody:
    consumer_profile_id: Optional[str] = None
    consumer_group_ids: Optional[List[str]] = None


class mapDashboardInstanceConnectorsFlowPreviewEntitlementBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowPreviewEntitlementBody:
        return DashboardInstanceConnectorsFlowPreviewEntitlementBody(
        consumer_profile_id=data.get('consumer_profile_id'),
        consumer_group_ids=data.get('consumer_group_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowPreviewEntitlementBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

