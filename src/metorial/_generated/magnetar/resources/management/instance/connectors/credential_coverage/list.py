from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ManagementInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders:
    object: str
    integration_provider_id: str
    status: str
    integration_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsCredentialCoverageListOutputItems:
    object: str
    connector_id: str
    consumer_group: ManagementInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup
    status: str
    integration_provider_ids: List[str]
    uncovered_integration_provider_ids: List[str]
    integration_providers: List[ManagementInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders]
@dataclass
class ManagementInstanceConnectorsCredentialCoverageListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsCredentialCoverageListOutput:
    object: str
    items: List[ManagementInstanceConnectorsCredentialCoverageListOutputItems]
    pagination: ManagementInstanceConnectorsCredentialCoverageListOutputPagination


class mapManagementInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup:
        return ManagementInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders:
        return ManagementInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders(
        object=data.get('object'),
        integration_provider_id=data.get('integration_provider_id'),
        integration_id=data.get('integration_id'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsCredentialCoverageListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsCredentialCoverageListOutputItems:
        return ManagementInstanceConnectorsCredentialCoverageListOutputItems(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        consumer_group=mapManagementInstanceConnectorsCredentialCoverageListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        status=data.get('status'),
        integration_provider_ids=data.get('integration_provider_ids', []),
        uncovered_integration_provider_ids=data.get('uncovered_integration_provider_ids', []),
        integration_providers=[mapManagementInstanceConnectorsCredentialCoverageListOutputItemsIntegrationProviders.from_dict(item) for item in data.get('integration_providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsCredentialCoverageListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsCredentialCoverageListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsCredentialCoverageListOutputPagination:
        return ManagementInstanceConnectorsCredentialCoverageListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsCredentialCoverageListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsCredentialCoverageListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsCredentialCoverageListOutput:
        return ManagementInstanceConnectorsCredentialCoverageListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConnectorsCredentialCoverageListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConnectorsCredentialCoverageListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsCredentialCoverageListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsCredentialCoverageListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapManagementInstanceConnectorsCredentialCoverageListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsCredentialCoverageListQuery:
        return ManagementInstanceConnectorsCredentialCoverageListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsCredentialCoverageListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

