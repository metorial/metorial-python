from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders:
    object: str
    id: str
    name: str
    integration_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsServiceAccountCoverageListOutputItems:
    object: str
    connector_id: str
    service_account_id: str
    service_account_name: str
    status: str
    integration_provider_ids: List[str]
    missing_integration_providers: List[ManagementInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders]
    integration_id: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsServiceAccountCoverageListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceConnectorsServiceAccountCoverageListOutput:
    object: str
    items: List[ManagementInstanceConnectorsServiceAccountCoverageListOutputItems]
    pagination: ManagementInstanceConnectorsServiceAccountCoverageListOutputPagination


class mapManagementInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders:
        return ManagementInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        integration_id=data.get('integration_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsServiceAccountCoverageListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsServiceAccountCoverageListOutputItems:
        return ManagementInstanceConnectorsServiceAccountCoverageListOutputItems(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        integration_id=data.get('integration_id'),
        service_account_id=data.get('service_account_id'),
        service_account_name=data.get('service_account_name'),
        status=data.get('status'),
        integration_provider_ids=data.get('integration_provider_ids', []),
        missing_integration_providers=[mapManagementInstanceConnectorsServiceAccountCoverageListOutputItemsMissingIntegrationProviders.from_dict(item) for item in data.get('missing_integration_providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsServiceAccountCoverageListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsServiceAccountCoverageListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsServiceAccountCoverageListOutputPagination:
        return ManagementInstanceConnectorsServiceAccountCoverageListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsServiceAccountCoverageListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsServiceAccountCoverageListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsServiceAccountCoverageListOutput:
        return ManagementInstanceConnectorsServiceAccountCoverageListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceConnectorsServiceAccountCoverageListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceConnectorsServiceAccountCoverageListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsServiceAccountCoverageListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsServiceAccountCoverageListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None


class mapManagementInstanceConnectorsServiceAccountCoverageListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsServiceAccountCoverageListQuery:
        return ManagementInstanceConnectorsServiceAccountCoverageListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsServiceAccountCoverageListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

