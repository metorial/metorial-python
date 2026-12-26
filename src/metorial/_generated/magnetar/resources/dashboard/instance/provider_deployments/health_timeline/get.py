from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError:
    code: str
    message: str
    hint: Optional[str] = None
@dataclass
class DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck:
    status: str
    duration_ms: float
    checked_at: datetime
    message: Optional[str] = None
    error: Optional[DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError] = None
@dataclass
class DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets:
    bucket_start: datetime
    status: str
    healthy_count: float
    degraded_count: float
    unhealthy_count: float
@dataclass
class DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersions:
    provider_version_id: str
    name: str
    is_current: bool
    buckets: List[DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets]
    availability: Optional[float] = None
    latest_check: Optional[DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck] = None
@dataclass
class DashboardInstanceProviderDeploymentsHealthTimelineGetOutput:
    object: str
    provider_deployment_id: str
    from_: datetime
    to: datetime
    resolution_minutes: float
    versions: List[DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersions]


class mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError:
        return DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError(
        code=data.get('code'),
        message=data.get('message'),
        hint=data.get('hint')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck:
        return DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck(
        status=data.get('status'),
        message=data.get('message'),
        error=mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheckError.from_dict(data.get('error')) if data.get('error') else None,
        duration_ms=data.get('duration_ms'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets:
        return DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets(
        bucket_start=datetime.fromisoformat(data.get('bucket_start').replace('Z', '+00:00')) if data.get('bucket_start') else None,
        status=data.get('status'),
        healthy_count=data.get('healthy_count'),
        degraded_count=data.get('degraded_count'),
        unhealthy_count=data.get('unhealthy_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersions:
        return DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersions(
        provider_version_id=data.get('provider_version_id'),
        name=data.get('name'),
        is_current=data.get('is_current'),
        availability=data.get('availability'),
        latest_check=mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsLatestCheck.from_dict(data.get('latest_check')) if data.get('latest_check') else None,
        buckets=[mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersionsBuckets.from_dict(item) for item in data.get('buckets', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsHealthTimelineGetOutput:
        return DashboardInstanceProviderDeploymentsHealthTimelineGetOutput(
        object=data.get('object'),
        provider_deployment_id=data.get('provider_deployment_id'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        resolution_minutes=data.get('resolution_minutes'),
        versions=[mapDashboardInstanceProviderDeploymentsHealthTimelineGetOutputVersions.from_dict(item) for item in data.get('versions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsHealthTimelineGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceProviderDeploymentsHealthTimelineGetQuery:
    from_: Optional[datetime] = None
    to: Optional[datetime] = None


class mapDashboardInstanceProviderDeploymentsHealthTimelineGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsHealthTimelineGetQuery:
        return DashboardInstanceProviderDeploymentsHealthTimelineGetQuery(
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsHealthTimelineGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

