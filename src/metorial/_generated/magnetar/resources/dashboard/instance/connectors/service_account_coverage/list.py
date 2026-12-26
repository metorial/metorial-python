from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders:
    object: str
    id: str
    name: str
    integration_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsServiceAccountCoverageListOutputItems:
    object: str
    connector_id: str
    service_account_id: str
    service_account_name: str
    status: str
    integration_provider_ids: List[str]
    missing_integration_providers: List[DashboardInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders]
    integration_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsServiceAccountCoverageListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsServiceAccountCoverageListOutput:
    object: str
    items: List[DashboardInstanceConnectorsServiceAccountCoverageListOutputItems]
    pagination: DashboardInstanceConnectorsServiceAccountCoverageListOutputPagination


class mapDashboardInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders:
        return DashboardInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        integration_id=data.get('integration_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsServiceAccountCoverageListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsServiceAccountCoverageListOutputItems:
        return DashboardInstanceConnectorsServiceAccountCoverageListOutputItems(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        service_account_id=data.get('service_account_id'),
        service_account_name=data.get('service_account_name'),
        status=data.get('status'),
        integration_provider_ids=data.get('integration_provider_ids', []),
        missing_integration_providers=[mapDashboardInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders.from_dict(item) for item in data.get('missing_integration_providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsServiceAccountCoverageListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsServiceAccountCoverageListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsServiceAccountCoverageListOutputPagination:
        return DashboardInstanceConnectorsServiceAccountCoverageListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsServiceAccountCoverageListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsServiceAccountCoverageListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsServiceAccountCoverageListOutput:
        return DashboardInstanceConnectorsServiceAccountCoverageListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceConnectorsServiceAccountCoverageListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceConnectorsServiceAccountCoverageListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsServiceAccountCoverageListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsServiceAccountCoverageListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapDashboardInstanceConnectorsServiceAccountCoverageListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsServiceAccountCoverageListQuery:
        return DashboardInstanceConnectorsServiceAccountCoverageListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsServiceAccountCoverageListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

