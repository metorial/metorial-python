from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsCredentialCoverageListOutputItemsConsumerGroup:
    object: str
    id: str
    name: str
@dataclass
class ConnectorsCredentialCoverageListOutputItemsIntegrationProviders:
    object: str
    integration_provider_id: str
    status: str
    integration_id: Optional[str] = None
@dataclass
class ConnectorsCredentialCoverageListOutputItems:
    object: str
    connector_id: str
    consumer_group: ConnectorsCredentialCoverageListOutputItemsConsumerGroup
    status: str
    integration_provider_ids: List[str]
    uncovered_integration_provider_ids: List[str]
    integration_providers: List[ConnectorsCredentialCoverageListOutputItemsIntegrationProviders]
@dataclass
class ConnectorsCredentialCoverageListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConnectorsCredentialCoverageListOutput:
    object: str
    items: List[ConnectorsCredentialCoverageListOutputItems]
    pagination: ConnectorsCredentialCoverageListOutputPagination


class mapConnectorsCredentialCoverageListOutputItemsConsumerGroup:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsCredentialCoverageListOutputItemsConsumerGroup:
        return ConnectorsCredentialCoverageListOutputItemsConsumerGroup(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsCredentialCoverageListOutputItemsConsumerGroup, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsCredentialCoverageListOutputItemsIntegrationProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsCredentialCoverageListOutputItemsIntegrationProviders:
        return ConnectorsCredentialCoverageListOutputItemsIntegrationProviders(
        object=data.get('object'),
        integration_provider_id=data.get('integration_provider_id'),
        integration_id=data.get('integration_id'),
        status=data.get('status')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsCredentialCoverageListOutputItemsIntegrationProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsCredentialCoverageListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsCredentialCoverageListOutputItems:
        return ConnectorsCredentialCoverageListOutputItems(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        consumer_group=mapConnectorsCredentialCoverageListOutputItemsConsumerGroup.from_dict(data.get('consumer_group')) if data.get('consumer_group') else None,
        status=data.get('status'),
        integration_provider_ids=data.get('integration_provider_ids', []),
        uncovered_integration_provider_ids=data.get('uncovered_integration_provider_ids', []),
        integration_providers=[mapConnectorsCredentialCoverageListOutputItemsIntegrationProviders.from_dict(item) for item in data.get('integration_providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsCredentialCoverageListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsCredentialCoverageListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsCredentialCoverageListOutputPagination:
        return ConnectorsCredentialCoverageListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsCredentialCoverageListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsCredentialCoverageListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsCredentialCoverageListOutput:
        return ConnectorsCredentialCoverageListOutput(
        object=data.get('object'),
        items=[mapConnectorsCredentialCoverageListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConnectorsCredentialCoverageListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsCredentialCoverageListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsCredentialCoverageListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapConnectorsCredentialCoverageListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsCredentialCoverageListQuery:
        return ConnectorsCredentialCoverageListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsCredentialCoverageListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

