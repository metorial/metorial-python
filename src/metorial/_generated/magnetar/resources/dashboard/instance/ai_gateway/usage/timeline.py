from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayUsageTimelineOutputKeys:
    key: str
    label: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayUsageTimelineOutputBucketsTotal:
    requests: float
    succeeded: float
    failed: float
    rejected: float
    cancelled: float
    input_tokens: float
    output_tokens: float
    cost_usd: float
    metorial_cost_usd: float
@dataclass
class DashboardInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs:
    avg: Optional[float] = None
    p_50: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs:
    avg: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageTimelineOutputBuckets:
    start: datetime
    total: DashboardInstanceAiGatewayUsageTimelineOutputBucketsTotal
    series: Dict[str, Dict[str, Any]]
    latency_ms: DashboardInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs
    time_to_first_token_ms: DashboardInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs
@dataclass
class DashboardInstanceAiGatewayUsageTimelineOutput:
    object: str
    interval: str
    from_: datetime
    to: datetime
    keys: List[DashboardInstanceAiGatewayUsageTimelineOutputKeys]
    buckets: List[DashboardInstanceAiGatewayUsageTimelineOutputBuckets]
    group_by: Optional[str] = None


class mapDashboardInstanceAiGatewayUsageTimelineOutputKeys:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageTimelineOutputKeys:
        return DashboardInstanceAiGatewayUsageTimelineOutputKeys(
        key=data.get('key'),
        label=data.get('label')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageTimelineOutputKeys, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageTimelineOutputBucketsTotal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageTimelineOutputBucketsTotal:
        return DashboardInstanceAiGatewayUsageTimelineOutputBucketsTotal(
        requests=data.get('requests'),
        succeeded=data.get('succeeded'),
        failed=data.get('failed'),
        rejected=data.get('rejected'),
        cancelled=data.get('cancelled'),
        input_tokens=data.get('input_tokens'),
        output_tokens=data.get('output_tokens'),
        cost_usd=data.get('cost_usd'),
        metorial_cost_usd=data.get('metorial_cost_usd')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageTimelineOutputBucketsTotal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs:
        return DashboardInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs(
        avg=data.get('avg'),
        p_50=data.get('p50')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs:
        return DashboardInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs(
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageTimelineOutputBuckets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageTimelineOutputBuckets:
        return DashboardInstanceAiGatewayUsageTimelineOutputBuckets(
        start=datetime.fromisoformat(data.get('start').replace('Z', '+00:00')) if data.get('start') else None,
        total=mapDashboardInstanceAiGatewayUsageTimelineOutputBucketsTotal.from_dict(data.get('total')) if data.get('total') else None,
        series=data.get('series'),
        latency_ms=mapDashboardInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapDashboardInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageTimelineOutputBuckets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageTimelineOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageTimelineOutput:
        return DashboardInstanceAiGatewayUsageTimelineOutput(
        object=data.get('object'),
        interval=data.get('interval'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        group_by=data.get('group_by'),
        keys=[mapDashboardInstanceAiGatewayUsageTimelineOutputKeys.from_dict(item) for item in data.get('keys', []) if item],
        buckets=[mapDashboardInstanceAiGatewayUsageTimelineOutputBuckets.from_dict(item) for item in data.get('buckets', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageTimelineOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayUsageTimelineQuery:
    from_: datetime
    to: datetime
    token_id: Optional[Union[str, List[str]]] = None
    consumer_id: Optional[Union[str, List[str]]] = None
    session_id: Optional[Union[str, List[str]]] = None
    conversation_id: Optional[Union[str, List[str]]] = None
    request_class: Optional[Union[str, List[str]]] = None
    unattributed_background: Optional[bool] = None
    model: Optional[Union[str, List[str]]] = None
    virtual_model_id: Optional[Union[str, List[str]]] = None
    rule_id: Optional[Union[str, List[str]]] = None
    provider: Optional[Union[str, List[str]]] = None
    provider_connection_id: Optional[Union[str, List[str]]] = None
    status: Optional[Union[str, List[str]]] = None
    source: Optional[Union[str, List[str]]] = None
    cache_hit: Optional[bool] = None
    guardrail_check: Optional[str] = None
    guardrail_action: Optional[str] = None
    interval: Optional[str] = None
    group_by: Optional[str] = None


class mapDashboardInstanceAiGatewayUsageTimelineQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageTimelineQuery:
        return DashboardInstanceAiGatewayUsageTimelineQuery(
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        session_id=data.get('session_id'),
        conversation_id=data.get('conversation_id'),
        request_class=data.get('request_class'),
        unattributed_background=data.get('unattributed_background'),
        model=data.get('model'),
        virtual_model_id=data.get('virtual_model_id'),
        rule_id=data.get('rule_id'),
        provider=data.get('provider'),
        provider_connection_id=data.get('provider_connection_id'),
        status=data.get('status'),
        source=data.get('source'),
        cache_hit=data.get('cache_hit'),
        guardrail_check=data.get('guardrail_check'),
        guardrail_action=data.get('guardrail_action'),
        interval=data.get('interval'),
        group_by=data.get('group_by')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageTimelineQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

