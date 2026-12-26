from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError:
    code: str
    message: str
    hint: Optional[str] = None
@dataclass
class ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck:
    status: str
    duration_ms: float
    checked_at: datetime
    message: Optional[str] = None
    error: Optional[ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError] = None
@dataclass
class ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets:
    bucket_start: datetime
    status: str
    healthy_count: float
    degraded_count: float
    unhealthy_count: float
@dataclass
class ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersions:
    provider_version_id: str
    name: str
    is_current: bool
    buckets: List[ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets]
    availability: Optional[float] = None
    latest_check: Optional[ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck] = None
@dataclass
class ManagementInstanceProviderDeploymentsHealthTimelineGetOutput:
    object: str
    provider_deployment_id: str
    from_: datetime
    to: datetime
    resolution_minutes: float
    versions: List[ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersions]


class mapManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError:
        return ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError(
        code=data.get('code'),
        message=data.get('message'),
        hint=data.get('hint')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck:
        return ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck(
        status=data.get('status'),
        message=data.get('message'),
        error=mapManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError.from_dict(data.get('error')) if data.get('error') else None,
        duration_ms=data.get('duration_ms'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets:
        return ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets(
        bucket_start=datetime.fromisoformat(data.get('bucket_start').replace('Z', '+00:00')) if data.get('bucket_start') else None,
        status=data.get('status'),
        healthy_count=data.get('healthy_count'),
        degraded_count=data.get('degraded_count'),
        unhealthy_count=data.get('unhealthy_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersions:
        return ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersions(
        provider_version_id=data.get('provider_version_id'),
        name=data.get('name'),
        is_current=data.get('is_current'),
        availability=data.get('availability'),
        latest_check=mapManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck.from_dict(data.get('latest_check')) if data.get('latest_check') else None,
        buckets=[mapManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets.from_dict(item) for item in data.get('buckets', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceProviderDeploymentsHealthTimelineGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderDeploymentsHealthTimelineGetOutput:
        return ManagementInstanceProviderDeploymentsHealthTimelineGetOutput(
        object=data.get('object'),
        provider_deployment_id=data.get('provider_deployment_id'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        resolution_minutes=data.get('resolution_minutes'),
        versions=[mapManagementInstanceProviderDeploymentsHealthTimelineGetOutputVersions.from_dict(item) for item in data.get('versions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderDeploymentsHealthTimelineGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceProviderDeploymentsHealthTimelineGetQuery:
    from_: Optional[datetime] = None
    to: Optional[datetime] = None


class mapManagementInstanceProviderDeploymentsHealthTimelineGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceProviderDeploymentsHealthTimelineGetQuery:
        return ManagementInstanceProviderDeploymentsHealthTimelineGetQuery(
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceProviderDeploymentsHealthTimelineGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

