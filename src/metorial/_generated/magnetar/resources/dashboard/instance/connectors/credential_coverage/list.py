from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class DashboardInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders:
    object: str
    integration_provider_id: str
    status: str
    integration_id: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsCredentialCoverageListOutputItems:
    object: str
    connector_id: str
    consumer_group: DashboardInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup
    status: str
    integration_provider_ids: List[str]
    uncovered_integration_provider_ids: List[str]
    integration_providers: List[DashboardInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders]
@dataclass
class DashboardInstanceConnectorsCredentialCoverageListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceConnectorsCredentialCoverageListOutput:
    object: str
    items: List[DashboardInstanceConnectorsCredentialCoverageListOutputItems]
    pagination: DashboardInstanceConnectorsCredentialCoverageListOutputPagination


class mapDashboardInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup:
        return DashboardInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders:
        return DashboardInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders(
        object=data.get('object'),
        integration_provider_id=data.get('integration_provider_id'),
        integration_id=data.get('integration_id'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsCredentialCoverageListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCredentialCoverageListOutputItems:
        return DashboardInstanceConnectorsCredentialCoverageListOutputItems(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        consumer_group=mapDashboardInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        status=data.get('status'),
        integration_provider_ids=data.get('integration_provider_ids', []),
        uncovered_integration_provider_ids=data.get('uncovered_integration_provider_ids', []),
        integration_providers=[mapDashboardInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders.from_dict(item) for item in data.get('integration_providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCredentialCoverageListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsCredentialCoverageListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCredentialCoverageListOutputPagination:
        return DashboardInstanceConnectorsCredentialCoverageListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCredentialCoverageListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsCredentialCoverageListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCredentialCoverageListOutput:
        return DashboardInstanceConnectorsCredentialCoverageListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceConnectorsCredentialCoverageListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceConnectorsCredentialCoverageListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCredentialCoverageListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsCredentialCoverageListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapDashboardInstanceConnectorsCredentialCoverageListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsCredentialCoverageListQuery:
        return DashboardInstanceConnectorsCredentialCoverageListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsCredentialCoverageListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

