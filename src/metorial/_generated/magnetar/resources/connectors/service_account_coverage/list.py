from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders:
    object: str
    id: str
    name: str
    integration_id: Optional[str] = None
@dataclass
class ConnectorsServiceAccountCoverageListOutputItems:
    object: str
    connector_id: str
    service_account_id: str
    service_account_name: str
    status: str
    integration_provider_ids: List[str]
    missing_integration_providers: List[ConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders]
    integration_id: Optional[str] = None
@dataclass
class ConnectorsServiceAccountCoverageListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ConnectorsServiceAccountCoverageListOutput:
    object: str
    items: List[ConnectorsServiceAccountCoverageListOutputItems]
    pagination: ConnectorsServiceAccountCoverageListOutputPagination


class mapConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders:
        return ConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        integration_id=data.get('integration_id')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsServiceAccountCoverageListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsServiceAccountCoverageListOutputItems:
        return ConnectorsServiceAccountCoverageListOutputItems(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        service_account_id=data.get('service_account_id'),
        service_account_name=data.get('service_account_name'),
        status=data.get('status'),
        integration_provider_ids=data.get('integration_provider_ids', []),
        missing_integration_providers=[mapConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders.from_dict(item) for item in data.get('missing_integration_providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsServiceAccountCoverageListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsServiceAccountCoverageListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsServiceAccountCoverageListOutputPagination:
        return ConnectorsServiceAccountCoverageListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsServiceAccountCoverageListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsServiceAccountCoverageListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsServiceAccountCoverageListOutput:
        return ConnectorsServiceAccountCoverageListOutput(
        object=data.get('object'),
        items=[mapConnectorsServiceAccountCoverageListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapConnectorsServiceAccountCoverageListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsServiceAccountCoverageListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsServiceAccountCoverageListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapConnectorsServiceAccountCoverageListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsServiceAccountCoverageListQuery:
        return ConnectorsServiceAccountCoverageListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsServiceAccountCoverageListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

