from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceProviderDeploymentsLatencyGetOutputSummary:
    call_count: float
    error_count: float
    timeout_count: float
    error_rate: Optional[float] = None
    average_ms: Optional[float] = None
    p_50_ms: Optional[float] = None
    p_95_ms: Optional[float] = None
    p_99_ms: Optional[float] = None
@dataclass
class DashboardInstanceProviderDeploymentsLatencyGetOutputBuckets:
    bucket_start: datetime
    call_count: float
    error_count: float
    timeout_count: float
    error_rate: Optional[float] = None
    average_ms: Optional[float] = None
    p_50_ms: Optional[float] = None
    p_95_ms: Optional[float] = None
    p_99_ms: Optional[float] = None
@dataclass
class DashboardInstanceProviderDeploymentsLatencyGetOutputTools:
    tool_key: str
    call_count: float
    error_count: float
    timeout_count: float
    error_rate: Optional[float] = None
    average_ms: Optional[float] = None
    p_50_ms: Optional[float] = None
    p_95_ms: Optional[float] = None
    p_99_ms: Optional[float] = None
@dataclass
class DashboardInstanceProviderDeploymentsLatencyGetOutput:
    object: str
    provider_deployment_id: str
    from_: datetime
    to: datetime
    resolution_minutes: float
    summary: DashboardInstanceProviderDeploymentsLatencyGetOutputSummary
    buckets: List[DashboardInstanceProviderDeploymentsLatencyGetOutputBuckets]
    tools: List[DashboardInstanceProviderDeploymentsLatencyGetOutputTools]
    provider_version_id: Optional[str] = None


class mapDashboardInstanceProviderDeploymentsLatencyGetOutputSummary:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsLatencyGetOutputSummary:
        return DashboardInstanceProviderDeploymentsLatencyGetOutputSummary(
        call_count=data.get('call_count'),
        error_count=data.get('error_count'),
        timeout_count=data.get('timeout_count'),
        error_rate=data.get('error_rate'),
        average_ms=data.get('average_ms'),
        p_50_ms=data.get('p50_ms'),
        p_95_ms=data.get('p95_ms'),
        p_99_ms=data.get('p99_ms')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsLatencyGetOutputSummary, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceProviderDeploymentsLatencyGetOutputBuckets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsLatencyGetOutputBuckets:
        return DashboardInstanceProviderDeploymentsLatencyGetOutputBuckets(
        bucket_start=datetime.fromisoformat(data.get('bucket_start').replace('Z', '+00:00')) if data.get('bucket_start') else None,
        call_count=data.get('call_count'),
        error_count=data.get('error_count'),
        timeout_count=data.get('timeout_count'),
        error_rate=data.get('error_rate'),
        average_ms=data.get('average_ms'),
        p_50_ms=data.get('p50_ms'),
        p_95_ms=data.get('p95_ms'),
        p_99_ms=data.get('p99_ms')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsLatencyGetOutputBuckets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceProviderDeploymentsLatencyGetOutputTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsLatencyGetOutputTools:
        return DashboardInstanceProviderDeploymentsLatencyGetOutputTools(
        tool_key=data.get('tool_key'),
        call_count=data.get('call_count'),
        error_count=data.get('error_count'),
        timeout_count=data.get('timeout_count'),
        error_rate=data.get('error_rate'),
        average_ms=data.get('average_ms'),
        p_50_ms=data.get('p50_ms'),
        p_95_ms=data.get('p95_ms'),
        p_99_ms=data.get('p99_ms')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsLatencyGetOutputTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceProviderDeploymentsLatencyGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsLatencyGetOutput:
        return DashboardInstanceProviderDeploymentsLatencyGetOutput(
        object=data.get('object'),
        provider_deployment_id=data.get('provider_deployment_id'),
        provider_version_id=data.get('provider_version_id'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        resolution_minutes=data.get('resolution_minutes'),
        summary=mapDashboardInstanceProviderDeploymentsLatencyGetOutputSummary.from_dict(data.get('summary')) if data.get('summary') else None,
        buckets=[mapDashboardInstanceProviderDeploymentsLatencyGetOutputBuckets.from_dict(item) for item in data.get('buckets', []) if item],
        tools=[mapDashboardInstanceProviderDeploymentsLatencyGetOutputTools.from_dict(item) for item in data.get('tools', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsLatencyGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceProviderDeploymentsLatencyGetQuery:
    from_: Optional[datetime] = None
    to: Optional[datetime] = None
    provider_version_id: Optional[str] = None


class mapDashboardInstanceProviderDeploymentsLatencyGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceProviderDeploymentsLatencyGetQuery:
        return DashboardInstanceProviderDeploymentsLatencyGetQuery(
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        provider_version_id=data.get('provider_version_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceProviderDeploymentsLatencyGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

