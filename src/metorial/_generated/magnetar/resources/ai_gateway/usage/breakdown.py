from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayUsageBreakdownOutputRowsLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class AiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class AiGatewayUsageBreakdownOutputRows:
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
    latency_ms: AiGatewayUsageBreakdownOutputRowsLatencyMs
    time_to_first_token_ms: AiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs
    key: Optional[str] = None
    label: Optional[str] = None
@dataclass
class AiGatewayUsageBreakdownOutputOtherLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class AiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class AiGatewayUsageBreakdownOutputOther:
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
    latency_ms: AiGatewayUsageBreakdownOutputOtherLatencyMs
    time_to_first_token_ms: AiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs
@dataclass
class AiGatewayUsageBreakdownOutputTotalLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class AiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class AiGatewayUsageBreakdownOutputTotal:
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
    latency_ms: AiGatewayUsageBreakdownOutputTotalLatencyMs
    time_to_first_token_ms: AiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs
@dataclass
class AiGatewayUsageBreakdownOutputPreviousTotalLatencyMs:
    p_50: Optional[float] = None
    p_95: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class AiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs:
    p_50: Optional[float] = None
    avg: Optional[float] = None
@dataclass
class AiGatewayUsageBreakdownOutputPreviousTotal:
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
    latency_ms: AiGatewayUsageBreakdownOutputPreviousTotalLatencyMs
    time_to_first_token_ms: AiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs
@dataclass
class AiGatewayUsageBreakdownOutput:
    object: str
    from_: datetime
    to: datetime
    rows: List[AiGatewayUsageBreakdownOutputRows]
    total: AiGatewayUsageBreakdownOutputTotal
    group_by: Optional[str] = None
    other: Optional[AiGatewayUsageBreakdownOutputOther] = None
    previous_total: Optional[AiGatewayUsageBreakdownOutputPreviousTotal] = None


class mapAiGatewayUsageBreakdownOutputRowsLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputRowsLatencyMs:
        return AiGatewayUsageBreakdownOutputRowsLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputRowsLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs:
        return AiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputRows:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputRows:
        return AiGatewayUsageBreakdownOutputRows(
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
        latency_ms=mapAiGatewayUsageBreakdownOutputRowsLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapAiGatewayUsageBreakdownOutputRowsTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputRows, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputOtherLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputOtherLatencyMs:
        return AiGatewayUsageBreakdownOutputOtherLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputOtherLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs:
        return AiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputOther:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputOther:
        return AiGatewayUsageBreakdownOutputOther(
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
        latency_ms=mapAiGatewayUsageBreakdownOutputOtherLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapAiGatewayUsageBreakdownOutputOtherTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputOther, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputTotalLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputTotalLatencyMs:
        return AiGatewayUsageBreakdownOutputTotalLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputTotalLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs:
        return AiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputTotal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputTotal:
        return AiGatewayUsageBreakdownOutputTotal(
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
        latency_ms=mapAiGatewayUsageBreakdownOutputTotalLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapAiGatewayUsageBreakdownOutputTotalTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputTotal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputPreviousTotalLatencyMs:
        return AiGatewayUsageBreakdownOutputPreviousTotalLatencyMs(
        p_50=data.get('p50'),
        p_95=data.get('p95'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputPreviousTotalLatencyMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs:
        return AiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs(
        p_50=data.get('p50'),
        avg=data.get('avg')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutputPreviousTotal:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutputPreviousTotal:
        return AiGatewayUsageBreakdownOutputPreviousTotal(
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
        latency_ms=mapAiGatewayUsageBreakdownOutputPreviousTotalLatencyMs.from_dict(data.get('latency_ms')) if data.get('latency_ms') else None,
        time_to_first_token_ms=mapAiGatewayUsageBreakdownOutputPreviousTotalTimeToFirstTokenMs.from_dict(data.get('time_to_first_token_ms')) if data.get('time_to_first_token_ms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutputPreviousTotal, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayUsageBreakdownOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownOutput:
        return AiGatewayUsageBreakdownOutput(
        object=data.get('object'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        group_by=data.get('group_by'),
        rows=[mapAiGatewayUsageBreakdownOutputRows.from_dict(item) for item in data.get('rows', []) if item],
        other=mapAiGatewayUsageBreakdownOutputOther.from_dict(data.get('other')) if data.get('other') else None,
        total=mapAiGatewayUsageBreakdownOutputTotal.from_dict(data.get('total')) if data.get('total') else None,
        previous_total=mapAiGatewayUsageBreakdownOutputPreviousTotal.from_dict(data.get('previous_total')) if data.get('previous_total') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayUsageBreakdownOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayUsageBreakdownQuery:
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


class mapAiGatewayUsageBreakdownQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayUsageBreakdownQuery:
        return AiGatewayUsageBreakdownQuery(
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
    def to_dict(value: Union[AiGatewayUsageBreakdownQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

