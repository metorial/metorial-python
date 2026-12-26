from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputRows:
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
    latency_ms: DashboardInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs
    time_to_first_token_ms: DashboardInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs
    key: Optional[str] = None
    label: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputOther:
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
    latency_ms: DashboardInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs
    time_to_first_token_ms: DashboardInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputTotal:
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
    latency_ms: DashboardInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs
    time_to_first_token_ms: DashboardInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotal:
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
    latency_ms: DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs
    time_to_first_token_ms: DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs
@dataclass
class DashboardInstanceAiGatewayUsageBreakdownOutput:
    object: str
    from_: datetime
    to: datetime
    rows: List[DashboardInstanceAiGatewayUsageBreakdownOutputRows]
    total: DashboardInstanceAiGatewayUsageBreakdownOutputTotal
    group_by: Optional[str] = None
    other: Optional[DashboardInstanceAiGatewayUsageBreakdownOutputOther] = None
    previous_total: Optional[DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotal] = None


class mapDashboardInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs:
        return DashboardInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs:
        return DashboardInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputRows:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputRows:
        return DashboardInstanceAiGatewayUsageBreakdownOutputRows(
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
        latency_ms=mapDashboardInstanceAiGatewayUsageBreakdownOutputRowsLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapDashboardInstanceAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputRows, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs:
        return DashboardInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs:
        return DashboardInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputOther:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputOther:
        return DashboardInstanceAiGatewayUsageBreakdownOutputOther(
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
        latency_ms=mapDashboardInstanceAiGatewayUsageBreakdownOutputOtherLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapDashboardInstanceAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputOther, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs:
        return DashboardInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs:
        return DashboardInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputTotal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputTotal:
        return DashboardInstanceAiGatewayUsageBreakdownOutputTotal(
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
        latency_ms=mapDashboardInstanceAiGatewayUsageBreakdownOutputTotalLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapDashboardInstanceAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputTotal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs:
        return DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs:
        return DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotal:
        return DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotal(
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
        latency_ms=mapDashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapDashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayUsageBreakdownOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownOutput:
        return DashboardInstanceAiGatewayUsageBreakdownOutput(
        object=data.get('object'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        group_by=data.get('group_by'),
        rows=[mapDashboardInstanceAiGatewayUsageBreakdownOutputRows.from_dict(item) for item in data.get('rows', []) if item],
        other=mapDashboardInstanceAiGatewayUsageBreakdownOutputOther.from_dict(data.get('other')) if data.get('other') else None,
        total=mapDashboardInstanceAiGatewayUsageBreakdownOutputTotal.from_dict(data.get('total')) if data.get('total') else None,
        previous_total=mapDashboardInstanceAiGatewayUsageBreakdownOutputPreviousTotal.from_dict(data.get('previous_total')) if data.get('previous_total') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayUsageBreakdownQuery:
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


class mapDashboardInstanceAiGatewayUsageBreakdownQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayUsageBreakdownQuery:
        return DashboardInstanceAiGatewayUsageBreakdownQuery(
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
    def to_dict(value: Union[DashboardInstanceAiGatewayUsageBreakdownQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

