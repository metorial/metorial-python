from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayInferenceLogsGetOutputToken:
    object: str
    id: str
    name: str
    prefix: str
@dataclass
class AiGatewayInferenceLogsGetOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayInferenceLogsGetOutputModel:
    slug: str
    lab_slug: str
    id: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsGetOutputVirtualModelTrace:
    rule_id: str
    outcome: str
    error: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets:
    model: str
    reason: str
@dataclass
class AiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection:
    id: str
    scope: str
@dataclass
class AiGatewayInferenceLogsGetOutputVirtualModelDecisionError:
    code: str
    message: str
@dataclass
class AiGatewayInferenceLogsGetOutputVirtualModelDecision:
    model: str
    cached: bool
    forced: List[str]
    latency_ms: float
    input_tokens: float
    cost_usd: float
    source: Optional[str] = None
    connection: Optional[AiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection] = None
    signals: Optional[Dict[str, Any]] = None
    error: Optional[AiGatewayInferenceLogsGetOutputVirtualModelDecisionError] = None
@dataclass
class AiGatewayInferenceLogsGetOutputVirtualModel:
    id: str
    slug: str
    version_id: str
    version_number: float
    reason: str
    trace: List[AiGatewayInferenceLogsGetOutputVirtualModelTrace]
    targets: List[str]
    skipped_targets: List[AiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets]
    rule_id: Optional[str] = None
    decision: Optional[AiGatewayInferenceLogsGetOutputVirtualModelDecision] = None
@dataclass
class AiGatewayInferenceLogsGetOutputRoute:
    provider: str
    connection_owner: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsGetOutputAttemptsError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsGetOutputAttempts:
    provider: str
    connection_owner: str
    started_at: datetime
    duration_ms: float
    outcome: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
    error: Optional[AiGatewayInferenceLogsGetOutputAttemptsError] = None
@dataclass
class AiGatewayInferenceLogsGetOutputError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsGetOutputToolCalls:
    received: float
    delivered: float
    rejected: float
    rejection_reasons: List[str]
    patch_outcomes: List[str]
@dataclass
class AiGatewayInferenceLogsGetOutputClientToolResults:
    reported: float
    errors: float
@dataclass
class AiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts:
    tool_use_id: str
    outcome: str
@dataclass
class AiGatewayInferenceLogsGetOutputSafeguardReview:
    model: str
    duration_ms: float
    verdicts: List[AiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts]
    request_id: Optional[str] = None
    cost_usd: Optional[float] = None
@dataclass
class AiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsGetOutputUsageInputCacheWrite:
    total: float
    by_ttl: List[AiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl]
@dataclass
class AiGatewayInferenceLogsGetOutputUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: AiGatewayInferenceLogsGetOutputUsageInputCacheWrite
@dataclass
class AiGatewayInferenceLogsGetOutputUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class AiGatewayInferenceLogsGetOutputUsage:
    web_search_calls: float
    input: AiGatewayInferenceLogsGetOutputUsageInput
    output: AiGatewayInferenceLogsGetOutputUsageOutput
@dataclass
class AiGatewayInferenceLogsGetOutputCost:
    total_usd: float
    customer_usd: float
    metorial_usd: float
    decision_usd: float
@dataclass
class AiGatewayInferenceLogsGetOutputBilledCostComponents:
    input: float
    cache_read: float
    cache_write: float
    output: float
    reasoning: float
    web_search: float
@dataclass
class AiGatewayInferenceLogsGetOutputBilledCost:
    currency: str
    priced: bool
    unpriced_components: List[str]
    total_usd: float
    components: AiGatewayInferenceLogsGetOutputBilledCostComponents
    pricing_source: str
@dataclass
class AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite:
    total: float
    by_ttl: List[AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl]
@dataclass
class AiGatewayInferenceLogsGetOutputCacheServedUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite
@dataclass
class AiGatewayInferenceLogsGetOutputCacheServedUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class AiGatewayInferenceLogsGetOutputCacheServedUsage:
    web_search_calls: float
    input: AiGatewayInferenceLogsGetOutputCacheServedUsageInput
    output: AiGatewayInferenceLogsGetOutputCacheServedUsageOutput
@dataclass
class AiGatewayInferenceLogsGetOutputCache:
    hit: bool
    source_log_id: str
    age_ms: float
    saved_usd: float
    served_usage: AiGatewayInferenceLogsGetOutputCacheServedUsage
@dataclass
class AiGatewayInferenceLogsGetOutputGuardrailsMatches:
    check: str
    type: str
    direction: str
    action: str
    count: float
@dataclass
class AiGatewayInferenceLogsGetOutputGuardrails:
    blocked: bool
    matches: List[AiGatewayInferenceLogsGetOutputGuardrailsMatches]
    truncated: bool
@dataclass
class AiGatewayInferenceLogsGetOutputRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsGetOutputTiming:
    received_at: datetime
    completed_at: datetime
    total_ms: float
    upstream_started_at: Optional[datetime] = None
    first_token_at: Optional[datetime] = None
    upstream_ms: Optional[float] = None
    time_to_first_token_ms: Optional[float] = None
@dataclass
class AiGatewayInferenceLogsGetOutputRequest:
    message_count: Optional[float] = None
    tool_count: Optional[float] = None
    max_output_tokens: Optional[float] = None
    user_agent: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsGetOutputContent:
    request: Dict[str, Any]
    response: Optional[Dict[str, Any]] = None
@dataclass
class AiGatewayInferenceLogsGetOutput:
    object: str
    id: str
    token_id: str
    source: str
    dialect: str
    operation: str
    requested_model: str
    metadata: Dict[str, str]
    attempts: List[AiGatewayInferenceLogsGetOutputAttempts]
    status: str
    cost: AiGatewayInferenceLogsGetOutputCost
    rulesets: List[AiGatewayInferenceLogsGetOutputRulesets]
    timing: AiGatewayInferenceLogsGetOutputTiming
    request: AiGatewayInferenceLogsGetOutputRequest
    has_content: bool
    expires_at: datetime
    created_at: datetime
    token: Optional[AiGatewayInferenceLogsGetOutputToken] = None
    consumer: Optional[AiGatewayInferenceLogsGetOutputConsumer] = None
    actor_id: Optional[str] = None
    request_id: Optional[str] = None
    request_class: Optional[str] = None
    session_id: Optional[str] = None
    session_source: Optional[str] = None
    conversation_id: Optional[str] = None
    thread_id: Optional[str] = None
    turn_id: Optional[str] = None
    agent_id: Optional[str] = None
    parent_agent_id: Optional[str] = None
    parent_thread_id: Optional[str] = None
    parent_turn_id: Optional[str] = None
    root_turn_id: Optional[str] = None
    model: Optional[AiGatewayInferenceLogsGetOutputModel] = None
    virtual_model: Optional[AiGatewayInferenceLogsGetOutputVirtualModel] = None
    route: Optional[AiGatewayInferenceLogsGetOutputRoute] = None
    finish_reason: Optional[str] = None
    error: Optional[AiGatewayInferenceLogsGetOutputError] = None
    tool_calls: Optional[AiGatewayInferenceLogsGetOutputToolCalls] = None
    client_tool_results: Optional[AiGatewayInferenceLogsGetOutputClientToolResults] = None
    safeguard_review: Optional[AiGatewayInferenceLogsGetOutputSafeguardReview] = None
    safeguard_parent_id: Optional[str] = None
    usage: Optional[AiGatewayInferenceLogsGetOutputUsage] = None
    token_charge_status: Optional[str] = None
    billed_cost: Optional[AiGatewayInferenceLogsGetOutputBilledCost] = None
    cache: Optional[AiGatewayInferenceLogsGetOutputCache] = None
    guardrails: Optional[AiGatewayInferenceLogsGetOutputGuardrails] = None
    content: Optional[AiGatewayInferenceLogsGetOutputContent] = None
    replay_body: Optional[Dict[str, Any]] = None


class mapAiGatewayInferenceLogsGetOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputToken:
        return AiGatewayInferenceLogsGetOutputToken(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        prefix=data.get('prefix')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputConsumer:
        return AiGatewayInferenceLogsGetOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputModel:
        return AiGatewayInferenceLogsGetOutputModel(
        id=data.get('id'),
        slug=data.get('slug'),
        lab_slug=data.get('lab_slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputVirtualModelTrace:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputVirtualModelTrace:
        return AiGatewayInferenceLogsGetOutputVirtualModelTrace(
        rule_id=data.get('rule_id'),
        outcome=data.get('outcome'),
        error=data.get('error')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputVirtualModelTrace, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets:
        return AiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets(
        model=data.get('model'),
        reason=data.get('reason')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection:
        return AiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection(
        id=data.get('id'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputVirtualModelDecisionError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputVirtualModelDecisionError:
        return AiGatewayInferenceLogsGetOutputVirtualModelDecisionError(
        code=data.get('code'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputVirtualModelDecisionError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputVirtualModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputVirtualModelDecision:
        return AiGatewayInferenceLogsGetOutputVirtualModelDecision(
        model=data.get('model'),
        source=data.get('source'),
        connection=mapAiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        cached=data.get('cached'),
        forced=data.get('forced', []),
        latency_ms=data.get('latency_ms'),
        input_tokens=data.get('input_tokens'),
        cost_usd=data.get('cost_usd'),
        signals=data.get('signals'),
        error=mapAiGatewayInferenceLogsGetOutputVirtualModelDecisionError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputVirtualModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputVirtualModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputVirtualModel:
        return AiGatewayInferenceLogsGetOutputVirtualModel(
        id=data.get('id'),
        slug=data.get('slug'),
        version_id=data.get('version_id'),
        version_number=data.get('version_number'),
        rule_id=data.get('rule_id'),
        reason=data.get('reason'),
        trace=[mapAiGatewayInferenceLogsGetOutputVirtualModelTrace.from_dict(item) for item in data.get('trace', []) if item],
        targets=data.get('targets', []),
        skipped_targets=[mapAiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets.from_dict(item) for item in data.get('skipped_targets', []) if item],
        decision=mapAiGatewayInferenceLogsGetOutputVirtualModelDecision.from_dict(data.get('decision')) if data.get('decision') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputVirtualModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputRoute:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputRoute:
        return AiGatewayInferenceLogsGetOutputRoute(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputRoute, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputAttemptsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputAttemptsError:
        return AiGatewayInferenceLogsGetOutputAttemptsError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputAttemptsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputAttempts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputAttempts:
        return AiGatewayInferenceLogsGetOutputAttempts(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id'),
        started_at=datetime.fromisoformat(data.get('started_at').replace('Z', '+00:00')) if data.get('started_at') else None,
        duration_ms=data.get('duration_ms'),
        outcome=data.get('outcome'),
        error=mapAiGatewayInferenceLogsGetOutputAttemptsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputAttempts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputError:
        return AiGatewayInferenceLogsGetOutputError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputToolCalls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputToolCalls:
        return AiGatewayInferenceLogsGetOutputToolCalls(
        received=data.get('received'),
        delivered=data.get('delivered'),
        rejected=data.get('rejected'),
        rejection_reasons=data.get('rejection_reasons', []),
        patch_outcomes=data.get('patch_outcomes', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputToolCalls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputClientToolResults:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputClientToolResults:
        return AiGatewayInferenceLogsGetOutputClientToolResults(
        reported=data.get('reported'),
        errors=data.get('errors')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputClientToolResults, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts:
        return AiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts(
        tool_use_id=data.get('tool_use_id'),
        outcome=data.get('outcome')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputSafeguardReview:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputSafeguardReview:
        return AiGatewayInferenceLogsGetOutputSafeguardReview(
        model=data.get('model'),
        request_id=data.get('request_id'),
        duration_ms=data.get('duration_ms'),
        cost_usd=data.get('cost_usd'),
        verdicts=[mapAiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts.from_dict(item) for item in data.get('verdicts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputSafeguardReview, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl:
        return AiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputUsageInputCacheWrite:
        return AiGatewayInferenceLogsGetOutputUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapAiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputUsageInput:
        return AiGatewayInferenceLogsGetOutputUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapAiGatewayInferenceLogsGetOutputUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputUsageOutput:
        return AiGatewayInferenceLogsGetOutputUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputUsage:
        return AiGatewayInferenceLogsGetOutputUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapAiGatewayInferenceLogsGetOutputUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapAiGatewayInferenceLogsGetOutputUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputCost:
        return AiGatewayInferenceLogsGetOutputCost(
        total_usd=data.get('total_usd'),
        customer_usd=data.get('customer_usd'),
        metorial_usd=data.get('metorial_usd'),
        decision_usd=data.get('decision_usd')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputBilledCostComponents:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputBilledCostComponents:
        return AiGatewayInferenceLogsGetOutputBilledCostComponents(
        input=data.get('input'),
        cache_read=data.get('cache_read'),
        cache_write=data.get('cache_write'),
        output=data.get('output'),
        reasoning=data.get('reasoning'),
        web_search=data.get('web_search')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputBilledCostComponents, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputBilledCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputBilledCost:
        return AiGatewayInferenceLogsGetOutputBilledCost(
        currency=data.get('currency'),
        priced=data.get('priced'),
        unpriced_components=data.get('unpriced_components', []),
        total_usd=data.get('total_usd'),
        components=mapAiGatewayInferenceLogsGetOutputBilledCostComponents.from_dict(data.get('components')) if data.get('components') else None,
        pricing_source=data.get('pricing_source')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputBilledCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl:
        return AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite:
        return AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputCacheServedUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputCacheServedUsageInput:
        return AiGatewayInferenceLogsGetOutputCacheServedUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputCacheServedUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputCacheServedUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputCacheServedUsageOutput:
        return AiGatewayInferenceLogsGetOutputCacheServedUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputCacheServedUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputCacheServedUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputCacheServedUsage:
        return AiGatewayInferenceLogsGetOutputCacheServedUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapAiGatewayInferenceLogsGetOutputCacheServedUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapAiGatewayInferenceLogsGetOutputCacheServedUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputCacheServedUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputCache:
        return AiGatewayInferenceLogsGetOutputCache(
        hit=data.get('hit'),
        source_log_id=data.get('source_log_id'),
        age_ms=data.get('age_ms'),
        saved_usd=data.get('saved_usd'),
        served_usage=mapAiGatewayInferenceLogsGetOutputCacheServedUsage.from_dict(data.get('served_usage')) if data.get('served_usage') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputGuardrailsMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputGuardrailsMatches:
        return AiGatewayInferenceLogsGetOutputGuardrailsMatches(
        check=data.get('check'),
        type=data.get('type'),
        direction=data.get('direction'),
        action=data.get('action'),
        count=data.get('count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputGuardrailsMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputGuardrails:
        return AiGatewayInferenceLogsGetOutputGuardrails(
        blocked=data.get('blocked'),
        matches=[mapAiGatewayInferenceLogsGetOutputGuardrailsMatches.from_dict(item) for item in data.get('matches', []) if item],
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputRulesets:
        return AiGatewayInferenceLogsGetOutputRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputTiming:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputTiming:
        return AiGatewayInferenceLogsGetOutputTiming(
        received_at=datetime.fromisoformat(data.get('received_at').replace('Z', '+00:00')) if data.get('received_at') else None,
        upstream_started_at=datetime.fromisoformat(data.get('upstream_started_at').replace('Z', '+00:00')) if data.get('upstream_started_at') else None,
        first_token_at=datetime.fromisoformat(data.get('first_token_at').replace('Z', '+00:00')) if data.get('first_token_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        total_ms=data.get('total_ms'),
        upstream_ms=data.get('upstream_ms'),
        time_to_first_token_ms=data.get('time_to_first_token_ms')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputTiming, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputRequest:
        return AiGatewayInferenceLogsGetOutputRequest(
        message_count=data.get('message_count'),
        tool_count=data.get('tool_count'),
        max_output_tokens=data.get('max_output_tokens'),
        user_agent=data.get('user_agent')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutputContent:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutputContent:
        return AiGatewayInferenceLogsGetOutputContent(
        request=data.get('request'),
        response=data.get('response')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutputContent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetOutput:
        return AiGatewayInferenceLogsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        token_id=data.get('token_id'),
        token=mapAiGatewayInferenceLogsGetOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayInferenceLogsGetOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
        source=data.get('source'),
        actor_id=data.get('actor_id'),
        dialect=data.get('dialect'),
        operation=data.get('operation'),
        request_id=data.get('request_id'),
        request_class=data.get('request_class'),
        session_id=data.get('session_id'),
        session_source=data.get('session_source'),
        conversation_id=data.get('conversation_id'),
        thread_id=data.get('thread_id'),
        turn_id=data.get('turn_id'),
        agent_id=data.get('agent_id'),
        parent_agent_id=data.get('parent_agent_id'),
        parent_thread_id=data.get('parent_thread_id'),
        parent_turn_id=data.get('parent_turn_id'),
        root_turn_id=data.get('root_turn_id'),
        requested_model=data.get('requested_model'),
        model=mapAiGatewayInferenceLogsGetOutputModel.from_dict(data.get('model')) if data.get('model') else None,
        virtual_model=mapAiGatewayInferenceLogsGetOutputVirtualModel.from_dict(data.get('virtual_model')) if data.get('virtual_model') else None,
        metadata=data.get('metadata'),
        route=mapAiGatewayInferenceLogsGetOutputRoute.from_dict(data.get('route')) if data.get('route') else None,
        attempts=[mapAiGatewayInferenceLogsGetOutputAttempts.from_dict(item) for item in data.get('attempts', []) if item],
        status=data.get('status'),
        finish_reason=data.get('finish_reason'),
        error=mapAiGatewayInferenceLogsGetOutputError.from_dict(data.get('error')) if data.get('error') else None,
        tool_calls=mapAiGatewayInferenceLogsGetOutputToolCalls.from_dict(data.get('tool_calls')) if data.get('tool_calls') else None,
        client_tool_results=mapAiGatewayInferenceLogsGetOutputClientToolResults.from_dict(data.get('client_tool_results')) if data.get('client_tool_results') else None,
        safeguard_review=mapAiGatewayInferenceLogsGetOutputSafeguardReview.from_dict(data.get('safeguard_review')) if data.get('safeguard_review') else None,
        safeguard_parent_id=data.get('safeguard_parent_id'),
        usage=mapAiGatewayInferenceLogsGetOutputUsage.from_dict(data.get('usage')) if data.get('usage') else None,
        token_charge_status=data.get('token_charge_status'),
        cost=mapAiGatewayInferenceLogsGetOutputCost.from_dict(data.get('cost')) if data.get('cost') else None,
        billed_cost=mapAiGatewayInferenceLogsGetOutputBilledCost.from_dict(data.get('billed_cost')) if data.get('billed_cost') else None,
        cache=mapAiGatewayInferenceLogsGetOutputCache.from_dict(data.get('cache')) if data.get('cache') else None,
        guardrails=mapAiGatewayInferenceLogsGetOutputGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        rulesets=[mapAiGatewayInferenceLogsGetOutputRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        timing=mapAiGatewayInferenceLogsGetOutputTiming.from_dict(data.get('timing')) if data.get('timing') else None,
        request=mapAiGatewayInferenceLogsGetOutputRequest.from_dict(data.get('request')) if data.get('request') else None,
        has_content=data.get('has_content'),
        content=mapAiGatewayInferenceLogsGetOutputContent.from_dict(data.get('content')) if data.get('content') else None,
        replay_body=data.get('replay_body'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayInferenceLogsGetQuery:
    include_content: Optional[bool] = None


class mapAiGatewayInferenceLogsGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsGetQuery:
        return AiGatewayInferenceLogsGetQuery(
        include_content=data.get('include_content')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

