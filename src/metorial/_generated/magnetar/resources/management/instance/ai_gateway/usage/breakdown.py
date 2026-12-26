from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputRows:
    requests: float
    succeeded: float
    failed: float
    rejected: float
    cancelled: float
    input_tokens: float
    output_tokens: float
    cost_usd: float
    metorial_cost_usd: float
    cache_read_tokens: float
    cache_write_tokens: float
    reasoning_tokens: float
    customer_cost_usd: float
    decision_cost_usd: float
    cache_hits: float
    saved_usd: float
    served_input_tokens: float
    served_output_tokens: float
    guardrail_blocked: float
    guardrail_flagged: float
    latency_ms: ManagementInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs
    time_to_first_token_ms: ManagementInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs
    key: Optional[str] = None
    label: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputOther:
    requests: float
    succeeded: float
    failed: float
    rejected: float
    cancelled: float
    input_tokens: float
    output_tokens: float
    cost_usd: float
    metorial_cost_usd: float
    cache_read_tokens: float
    cache_write_tokens: float
    reasoning_tokens: float
    customer_cost_usd: float
    decision_cost_usd: float
    cache_hits: float
    saved_usd: float
    served_input_tokens: float
    served_output_tokens: float
    guardrail_blocked: float
    guardrail_flagged: float
    latency_ms: ManagementInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs
    time_to_first_token_ms: ManagementInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputTotal:
    requests: float
    succeeded: float
    failed: float
    rejected: float
    cancelled: float
    input_tokens: float
    output_tokens: float
    cost_usd: float
    metorial_cost_usd: float
    cache_read_tokens: float
    cache_write_tokens: float
    reasoning_tokens: float
    customer_cost_usd: float
    decision_cost_usd: float
    cache_hits: float
    saved_usd: float
    served_input_tokens: float
    served_output_tokens: float
    guardrail_blocked: float
    guardrail_flagged: float
    latency_ms: ManagementInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs
    time_to_first_token_ms: ManagementInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotal:
    requests: float
    succeeded: float
    failed: float
    rejected: float
    cancelled: float
    input_tokens: float
    output_tokens: float
    cost_usd: float
    metorial_cost_usd: float
    cache_read_tokens: float
    cache_write_tokens: float
    reasoning_tokens: float
    customer_cost_usd: float
    decision_cost_usd: float
    cache_hits: float
    saved_usd: float
    served_input_tokens: float
    served_output_tokens: float
    guardrail_blocked: float
    guardrail_flagged: float
    latency_ms: ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs
    time_to_first_token_ms: ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs
@dataclass
class ManagementInstanceAiGatewayUsageBreakdownOutput:
    object: str
    from_: datetime
    to: datetime
    rows: List[ManagementInstanceAiGatewayUsageBreakdownOutputRows]
    total: ManagementInstanceAiGatewayUsageBreakdownOutputTotal
    group_by: Optional[str] = None
    other: Optional[ManagementInstanceAiGatewayUsageBreakdownOutputOther] = None
    previous_total: Optional[ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotal] = None


class mapManagementInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs:
        return ManagementInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs:
        return ManagementInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputRows:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputRows:
        return ManagementInstanceAiGatewayUsageBreakdownOutputRows(
        key=data.get('key'),
        label=data.get('label'),
        requests=data.get('requests'),
        succeeded=data.get('succeeded'),
        failed=data.get('failed'),
        rejected=data.get('rejected'),
        cancelled=data.get('cancelled'),
        input_tokens=data.get('input_tokens'),
        output_tokens=data.get('output_tokens'),
        cost_usd=data.get('cost_usd'),
        metorial_cost_usd=data.get('metorial_cost_usd'),
        cache_read_tokens=data.get('cache_read_tokens'),
        cache_write_tokens=data.get('cache_write_tokens'),
        reasoning_tokens=data.get('reasoning_tokens'),
        customer_cost_usd=data.get('customer_cost_usd'),
        decision_cost_usd=data.get('decision_cost_usd'),
        cache_hits=data.get('cache_hits'),
        saved_usd=data.get('saved_usd'),
        served_input_tokens=data.get('served_input_tokens'),
        served_output_tokens=data.get('served_output_tokens'),
        guardrail_blocked=data.get('guardrail_blocked'),
        guardrail_flagged=data.get('guardrail_flagged'),
        latency_ms=mapManagementInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapManagementInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputRows, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs:
        return ManagementInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs:
        return ManagementInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputOther:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputOther:
        return ManagementInstanceAiGatewayUsageBreakdownOutputOther(
        requests=data.get('requests'),
        succeeded=data.get('succeeded'),
        failed=data.get('failed'),
        rejected=data.get('rejected'),
        cancelled=data.get('cancelled'),
        input_tokens=data.get('input_tokens'),
        output_tokens=data.get('output_tokens'),
        cost_usd=data.get('cost_usd'),
        metorial_cost_usd=data.get('metorial_cost_usd'),
        cache_read_tokens=data.get('cache_read_tokens'),
        cache_write_tokens=data.get('cache_write_tokens'),
        reasoning_tokens=data.get('reasoning_tokens'),
        customer_cost_usd=data.get('customer_cost_usd'),
        decision_cost_usd=data.get('decision_cost_usd'),
        cache_hits=data.get('cache_hits'),
        saved_usd=data.get('saved_usd'),
        served_input_tokens=data.get('served_input_tokens'),
        served_output_tokens=data.get('served_output_tokens'),
        guardrail_blocked=data.get('guardrail_blocked'),
        guardrail_flagged=data.get('guardrail_flagged'),
        latency_ms=mapManagementInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapManagementInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputOther, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs:
        return ManagementInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs:
        return ManagementInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputTotal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputTotal:
        return ManagementInstanceAiGatewayUsageBreakdownOutputTotal(
        requests=data.get('requests'),
        succeeded=data.get('succeeded'),
        failed=data.get('failed'),
        rejected=data.get('rejected'),
        cancelled=data.get('cancelled'),
        input_tokens=data.get('input_tokens'),
        output_tokens=data.get('output_tokens'),
        cost_usd=data.get('cost_usd'),
        metorial_cost_usd=data.get('metorial_cost_usd'),
        cache_read_tokens=data.get('cache_read_tokens'),
        cache_write_tokens=data.get('cache_write_tokens'),
        reasoning_tokens=data.get('reasoning_tokens'),
        customer_cost_usd=data.get('customer_cost_usd'),
        decision_cost_usd=data.get('decision_cost_usd'),
        cache_hits=data.get('cache_hits'),
        saved_usd=data.get('saved_usd'),
        served_input_tokens=data.get('served_input_tokens'),
        served_output_tokens=data.get('served_output_tokens'),
        guardrail_blocked=data.get('guardrail_blocked'),
        guardrail_flagged=data.get('guardrail_flagged'),
        latency_ms=mapManagementInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapManagementInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputTotal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs:
        return ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs:
        return ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotal:
        return ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotal(
        requests=data.get('requests'),
        succeeded=data.get('succeeded'),
        failed=data.get('failed'),
        rejected=data.get('rejected'),
        cancelled=data.get('cancelled'),
        input_tokens=data.get('input_tokens'),
        output_tokens=data.get('output_tokens'),
        cost_usd=data.get('cost_usd'),
        metorial_cost_usd=data.get('metorial_cost_usd'),
        cache_read_tokens=data.get('cache_read_tokens'),
        cache_write_tokens=data.get('cache_write_tokens'),
        reasoning_tokens=data.get('reasoning_tokens'),
        customer_cost_usd=data.get('customer_cost_usd'),
        decision_cost_usd=data.get('decision_cost_usd'),
        cache_hits=data.get('cache_hits'),
        saved_usd=data.get('saved_usd'),
        served_input_tokens=data.get('served_input_tokens'),
        served_output_tokens=data.get('served_output_tokens'),
        guardrail_blocked=data.get('guardrail_blocked'),
        guardrail_flagged=data.get('guardrail_flagged'),
        latency_ms=mapManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayUsageBreakdownOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownOutput:
        return ManagementInstanceAiGatewayUsageBreakdownOutput(
        object=data.get('object'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        group_by=data.get('group_by'),
        rows=[mapManagementInstanceAiGatewayUsageBreakdownOutputRows.from_dict(item) for item in data.get('rows', []) if item],
        other=mapManagementInstanceAiGatewayUsageBreakdownOutputOther.from_dict(data.get('other')) if data.get('other') else None,
        total=mapManagementInstanceAiGatewayUsageBreakdownOutputTotal.from_dict(data.get('total')) if data.get('total') else None,
        previous_total=mapManagementInstanceAiGatewayUsageBreakdownOutputPreviousTotal.from_dict(data.get('previous_total')) if data.get('previous_total') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayUsageBreakdownQuery:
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
    group_by: Optional[str] = None
    order_by: Optional[str] = None
    limit: Optional[float] = None
    compare_to_previous: Optional[bool] = None


class mapManagementInstanceAiGatewayUsageBreakdownQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayUsageBreakdownQuery:
        return ManagementInstanceAiGatewayUsageBreakdownQuery(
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
        group_by=data.get('group_by'),
        order_by=data.get('order_by'),
        limit=data.get('limit'),
        compare_to_previous=data.get('compare_to_previous')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayUsageBreakdownQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

