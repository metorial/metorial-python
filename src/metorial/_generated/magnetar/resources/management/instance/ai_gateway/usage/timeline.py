from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayUsageTimelineOutputKeys:
    key: str
    label: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayUsageTimelineOutputBucketsTotal:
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
class ManagementInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs:
    avg: Optional[float] = None
    p_50: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs:
    avg: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageTimelineOutputBuckets:
    start: datetime
    total: ManagementInstanceAiGatewayUsageTimelineOutputBucketsTotal
    series: Dict[str, Dict[str, Any]]
    latency_ms: ManagementInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs
    time_to_first_token_ms: ManagementInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs
@dataclass
class ManagementInstanceAiGatewayUsageTimelineOutput:
    object: str
    interval: str
    from_: datetime
    to: datetime
    keys: List[ManagementInstanceAiGatewayUsageTimelineOutputKeys]
    buckets: List[ManagementInstanceAiGatewayUsageTimelineOutputBuckets]
    group_by: Optional[str] = None


class mapManagementInstanceAiGatewayUsageTimelineOutputKeys:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageTimelineOutputKeys:
        return ManagementInstanceAiGatewayUsageTimelineOutputKeys(
        key=data.get('key'),
        label=data.get('label')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageTimelineOutputKeys, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageTimelineOutputBucketsTotal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageTimelineOutputBucketsTotal:
        return ManagementInstanceAiGatewayUsageTimelineOutputBucketsTotal(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageTimelineOutputBucketsTotal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs:
        return ManagementInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs(
        avg=data.get('avg'),
        p_50=data.get('p50')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs:
        return ManagementInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs(
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageTimelineOutputBuckets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageTimelineOutputBuckets:
        return ManagementInstanceAiGatewayUsageTimelineOutputBuckets(
        start=datetime.fromisoformat(data.get('start').replace('Z', '+00:00')) if data.get('start') else None,
        total=mapManagementInstanceAiGatewayUsageTimelineOutputBucketsTotal.from_dict(data.get('total')) if data.get('total') else None,
        series=data.get('series'),
        latency_ms=mapManagementInstanceAiGatewayUsageTimelineOutputBucketsLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapManagementInstanceAiGatewayUsageTimelineOutputBucketsTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageTimelineOutputBuckets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageTimelineOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageTimelineOutput:
        return ManagementInstanceAiGatewayUsageTimelineOutput(
        object=data.get('object'),
        interval=data.get('interval'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        group_by=data.get('group_by'),
        keys=[mapManagementInstanceAiGatewayUsageTimelineOutputKeys.from_dict(item) for item in data.get('keys', []) if item],
        buckets=[mapManagementInstanceAiGatewayUsageTimelineOutputBuckets.from_dict(item) for item in data.get('buckets', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageTimelineOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayUsageTimelineQuery:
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


class mapManagementInstanceAiGatewayUsageTimelineQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageTimelineQuery:
        return ManagementInstanceAiGatewayUsageTimelineQuery(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageTimelineQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

