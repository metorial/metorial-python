from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayInferenceLogsDeleteOutputToken:
    object: str
    id: str
    name: str
    prefix: str
@dataclass
class AiGatewayInferenceLogsDeleteOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class AiGatewayInferenceLogsDeleteOutputModel:
    slug: str
    lab_slug: str
    id: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputVirtualModelTrace:
    rule_id: str
    outcome: str
    error: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets:
    model: str
    reason: str
@dataclass
class AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection:
    id: str
    scope: str
@dataclass
class AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError:
    code: str
    message: str
@dataclass
class AiGatewayInferenceLogsDeleteOutputVirtualModelDecision:
    model: str
    cached: bool
    forced: List[str]
    latency_ms: float
    input_tokens: float
    cost_usd: float
    source: Optional[str] = None
    connection: Optional[AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection] = None
    signals: Optional[Dict[str, Any]] = None
    error: Optional[AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputVirtualModel:
    id: str
    slug: str
    version_id: str
    version_number: float
    reason: str
    trace: List[AiGatewayInferenceLogsDeleteOutputVirtualModelTrace]
    targets: List[str]
    skipped_targets: List[AiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets]
    rule_id: Optional[str] = None
    decision: Optional[AiGatewayInferenceLogsDeleteOutputVirtualModelDecision] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputRoute:
    provider: str
    connection_owner: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputAttemptsError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputAttempts:
    provider: str
    connection_owner: str
    started_at: datetime
    duration_ms: float
    outcome: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
    error: Optional[AiGatewayInferenceLogsDeleteOutputAttemptsError] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputToolCalls:
    received: float
    delivered: float
    rejected: float
    rejection_reasons: List[str]
    patch_outcomes: List[str]
@dataclass
class AiGatewayInferenceLogsDeleteOutputClientToolResults:
    reported: float
    errors: float
@dataclass
class AiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts:
    tool_use_id: str
    outcome: str
@dataclass
class AiGatewayInferenceLogsDeleteOutputSafeguardReview:
    model: str
    duration_ms: float
    verdicts: List[AiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts]
    request_id: Optional[str] = None
    cost_usd: Optional[float] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite:
    total: float
    by_ttl: List[AiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl]
@dataclass
class AiGatewayInferenceLogsDeleteOutputUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: AiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite
@dataclass
class AiGatewayInferenceLogsDeleteOutputUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class AiGatewayInferenceLogsDeleteOutputUsage:
    web_search_calls: float
    input: AiGatewayInferenceLogsDeleteOutputUsageInput
    output: AiGatewayInferenceLogsDeleteOutputUsageOutput
@dataclass
class AiGatewayInferenceLogsDeleteOutputCost:
    total_usd: float
    customer_usd: float
    metorial_usd: float
    decision_usd: float
@dataclass
class AiGatewayInferenceLogsDeleteOutputBilledCostComponents:
    input: float
    cache_read: float
    cache_write: float
    output: float
    reasoning: float
    web_search: float
@dataclass
class AiGatewayInferenceLogsDeleteOutputBilledCost:
    currency: str
    priced: bool
    unpriced_components: List[str]
    total_usd: float
    components: AiGatewayInferenceLogsDeleteOutputBilledCostComponents
    pricing_source: str
@dataclass
class AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite:
    total: float
    by_ttl: List[AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl]
@dataclass
class AiGatewayInferenceLogsDeleteOutputCacheServedUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite
@dataclass
class AiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class AiGatewayInferenceLogsDeleteOutputCacheServedUsage:
    web_search_calls: float
    input: AiGatewayInferenceLogsDeleteOutputCacheServedUsageInput
    output: AiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput
@dataclass
class AiGatewayInferenceLogsDeleteOutputCache:
    hit: bool
    source_log_id: str
    age_ms: float
    saved_usd: float
    served_usage: AiGatewayInferenceLogsDeleteOutputCacheServedUsage
@dataclass
class AiGatewayInferenceLogsDeleteOutputGuardrailsMatches:
    check: str
    type: str
    direction: str
    action: str
    count: float
@dataclass
class AiGatewayInferenceLogsDeleteOutputGuardrails:
    blocked: bool
    matches: List[AiGatewayInferenceLogsDeleteOutputGuardrailsMatches]
    truncated: bool
@dataclass
class AiGatewayInferenceLogsDeleteOutputRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputTiming:
    received_at: datetime
    completed_at: datetime
    total_ms: float
    upstream_started_at: Optional[datetime] = None
    first_token_at: Optional[datetime] = None
    upstream_ms: Optional[float] = None
    time_to_first_token_ms: Optional[float] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputRequest:
    message_count: Optional[float] = None
    tool_count: Optional[float] = None
    max_output_tokens: Optional[float] = None
    user_agent: Optional[str] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutputContent:
    request: Dict[str, Any]
    response: Optional[Dict[str, Any]] = None
@dataclass
class AiGatewayInferenceLogsDeleteOutput:
    object: str
    id: str
    token_id: str
    source: str
    dialect: str
    operation: str
    requested_model: str
    metadata: Dict[str, str]
    attempts: List[AiGatewayInferenceLogsDeleteOutputAttempts]
    status: str
    cost: AiGatewayInferenceLogsDeleteOutputCost
    rulesets: List[AiGatewayInferenceLogsDeleteOutputRulesets]
    timing: AiGatewayInferenceLogsDeleteOutputTiming
    request: AiGatewayInferenceLogsDeleteOutputRequest
    has_content: bool
    expires_at: datetime
    created_at: datetime
    token: Optional[AiGatewayInferenceLogsDeleteOutputToken] = None
    consumer: Optional[AiGatewayInferenceLogsDeleteOutputConsumer] = None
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
    model: Optional[AiGatewayInferenceLogsDeleteOutputModel] = None
    virtual_model: Optional[AiGatewayInferenceLogsDeleteOutputVirtualModel] = None
    route: Optional[AiGatewayInferenceLogsDeleteOutputRoute] = None
    finish_reason: Optional[str] = None
    error: Optional[AiGatewayInferenceLogsDeleteOutputError] = None
    tool_calls: Optional[AiGatewayInferenceLogsDeleteOutputToolCalls] = None
    client_tool_results: Optional[AiGatewayInferenceLogsDeleteOutputClientToolResults] = None
    safeguard_review: Optional[AiGatewayInferenceLogsDeleteOutputSafeguardReview] = None
    safeguard_parent_id: Optional[str] = None
    usage: Optional[AiGatewayInferenceLogsDeleteOutputUsage] = None
    token_charge_status: Optional[str] = None
    billed_cost: Optional[AiGatewayInferenceLogsDeleteOutputBilledCost] = None
    cache: Optional[AiGatewayInferenceLogsDeleteOutputCache] = None
    guardrails: Optional[AiGatewayInferenceLogsDeleteOutputGuardrails] = None
    content: Optional[AiGatewayInferenceLogsDeleteOutputContent] = None
    replay_body: Optional[Dict[str, Any]] = None


class mapAiGatewayInferenceLogsDeleteOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputToken:
        return AiGatewayInferenceLogsDeleteOutputToken(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        prefix=data.get('prefix')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputConsumer:
        return AiGatewayInferenceLogsDeleteOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputModel:
        return AiGatewayInferenceLogsDeleteOutputModel(
        id=data.get('id'),
        slug=data.get('slug'),
        lab_slug=data.get('lab_slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputVirtualModelTrace:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputVirtualModelTrace:
        return AiGatewayInferenceLogsDeleteOutputVirtualModelTrace(
        rule_id=data.get('rule_id'),
        outcome=data.get('outcome'),
        error=data.get('error')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputVirtualModelTrace, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets:
        return AiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets(
        model=data.get('model'),
        reason=data.get('reason')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection:
        return AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection(
        id=data.get('id'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError:
        return AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError(
        code=data.get('code'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputVirtualModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputVirtualModelDecision:
        return AiGatewayInferenceLogsDeleteOutputVirtualModelDecision(
        model=data.get('model'),
        source=data.get('source'),
        connection=mapAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        cached=data.get('cached'),
        forced=data.get('forced', []),
        latency_ms=data.get('latency_ms'),
        input_tokens=data.get('input_tokens'),
        cost_usd=data.get('cost_usd'),
        signals=data.get('signals'),
        error=mapAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputVirtualModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputVirtualModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputVirtualModel:
        return AiGatewayInferenceLogsDeleteOutputVirtualModel(
        id=data.get('id'),
        slug=data.get('slug'),
        version_id=data.get('version_id'),
        version_number=data.get('version_number'),
        rule_id=data.get('rule_id'),
        reason=data.get('reason'),
        trace=[mapAiGatewayInferenceLogsDeleteOutputVirtualModelTrace.from_dict(item) for item in data.get('trace', []) if item],
        targets=data.get('targets', []),
        skipped_targets=[mapAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets.from_dict(item) for item in data.get('skipped_targets', []) if item],
        decision=mapAiGatewayInferenceLogsDeleteOutputVirtualModelDecision.from_dict(data.get('decision')) if data.get('decision') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputVirtualModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputRoute:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputRoute:
        return AiGatewayInferenceLogsDeleteOutputRoute(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputRoute, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputAttemptsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputAttemptsError:
        return AiGatewayInferenceLogsDeleteOutputAttemptsError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputAttemptsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputAttempts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputAttempts:
        return AiGatewayInferenceLogsDeleteOutputAttempts(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id'),
        started_at=datetime.fromisoformat(data.get('started_at').replace('Z', '+00:00')) if data.get('started_at') else None,
        duration_ms=data.get('duration_ms'),
        outcome=data.get('outcome'),
        error=mapAiGatewayInferenceLogsDeleteOutputAttemptsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputAttempts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputError:
        return AiGatewayInferenceLogsDeleteOutputError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputToolCalls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputToolCalls:
        return AiGatewayInferenceLogsDeleteOutputToolCalls(
        received=data.get('received'),
        delivered=data.get('delivered'),
        rejected=data.get('rejected'),
        rejection_reasons=data.get('rejection_reasons', []),
        patch_outcomes=data.get('patch_outcomes', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputToolCalls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputClientToolResults:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputClientToolResults:
        return AiGatewayInferenceLogsDeleteOutputClientToolResults(
        reported=data.get('reported'),
        errors=data.get('errors')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputClientToolResults, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts:
        return AiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts(
        tool_use_id=data.get('tool_use_id'),
        outcome=data.get('outcome')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputSafeguardReview:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputSafeguardReview:
        return AiGatewayInferenceLogsDeleteOutputSafeguardReview(
        model=data.get('model'),
        request_id=data.get('request_id'),
        duration_ms=data.get('duration_ms'),
        cost_usd=data.get('cost_usd'),
        verdicts=[mapAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts.from_dict(item) for item in data.get('verdicts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputSafeguardReview, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl:
        return AiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite:
        return AiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputUsageInput:
        return AiGatewayInferenceLogsDeleteOutputUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputUsageOutput:
        return AiGatewayInferenceLogsDeleteOutputUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputUsage:
        return AiGatewayInferenceLogsDeleteOutputUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapAiGatewayInferenceLogsDeleteOutputUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapAiGatewayInferenceLogsDeleteOutputUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputCost:
        return AiGatewayInferenceLogsDeleteOutputCost(
        total_usd=data.get('total_usd'),
        customer_usd=data.get('customer_usd'),
        metorial_usd=data.get('metorial_usd'),
        decision_usd=data.get('decision_usd')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputBilledCostComponents:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputBilledCostComponents:
        return AiGatewayInferenceLogsDeleteOutputBilledCostComponents(
        input=data.get('input'),
        cache_read=data.get('cache_read'),
        cache_write=data.get('cache_write'),
        output=data.get('output'),
        reasoning=data.get('reasoning'),
        web_search=data.get('web_search')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputBilledCostComponents, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputBilledCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputBilledCost:
        return AiGatewayInferenceLogsDeleteOutputBilledCost(
        currency=data.get('currency'),
        priced=data.get('priced'),
        unpriced_components=data.get('unpriced_components', []),
        total_usd=data.get('total_usd'),
        components=mapAiGatewayInferenceLogsDeleteOutputBilledCostComponents.from_dict(data.get('components')) if data.get('components') else None,
        pricing_source=data.get('pricing_source')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputBilledCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl:
        return AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite:
        return AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputCacheServedUsageInput:
        return AiGatewayInferenceLogsDeleteOutputCacheServedUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputCacheServedUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput:
        return AiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputCacheServedUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputCacheServedUsage:
        return AiGatewayInferenceLogsDeleteOutputCacheServedUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputCacheServedUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputCache:
        return AiGatewayInferenceLogsDeleteOutputCache(
        hit=data.get('hit'),
        source_log_id=data.get('source_log_id'),
        age_ms=data.get('age_ms'),
        saved_usd=data.get('saved_usd'),
        served_usage=mapAiGatewayInferenceLogsDeleteOutputCacheServedUsage.from_dict(data.get('served_usage')) if data.get('served_usage') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputGuardrailsMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputGuardrailsMatches:
        return AiGatewayInferenceLogsDeleteOutputGuardrailsMatches(
        check=data.get('check'),
        type=data.get('type'),
        direction=data.get('direction'),
        action=data.get('action'),
        count=data.get('count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputGuardrailsMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputGuardrails:
        return AiGatewayInferenceLogsDeleteOutputGuardrails(
        blocked=data.get('blocked'),
        matches=[mapAiGatewayInferenceLogsDeleteOutputGuardrailsMatches.from_dict(item) for item in data.get('matches', []) if item],
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputRulesets:
        return AiGatewayInferenceLogsDeleteOutputRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputTiming:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputTiming:
        return AiGatewayInferenceLogsDeleteOutputTiming(
        received_at=datetime.fromisoformat(data.get('received_at').replace('Z', '+00:00')) if data.get('received_at') else None,
        upstream_started_at=datetime.fromisoformat(data.get('upstream_started_at').replace('Z', '+00:00')) if data.get('upstream_started_at') else None,
        first_token_at=datetime.fromisoformat(data.get('first_token_at').replace('Z', '+00:00')) if data.get('first_token_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        total_ms=data.get('total_ms'),
        upstream_ms=data.get('upstream_ms'),
        time_to_first_token_ms=data.get('time_to_first_token_ms')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputTiming, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputRequest:
        return AiGatewayInferenceLogsDeleteOutputRequest(
        message_count=data.get('message_count'),
        tool_count=data.get('tool_count'),
        max_output_tokens=data.get('max_output_tokens'),
        user_agent=data.get('user_agent')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutputContent:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutputContent:
        return AiGatewayInferenceLogsDeleteOutputContent(
        request=data.get('request'),
        response=data.get('response')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutputContent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayInferenceLogsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayInferenceLogsDeleteOutput:
        return AiGatewayInferenceLogsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        token_id=data.get('token_id'),
        token=mapAiGatewayInferenceLogsDeleteOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayInferenceLogsDeleteOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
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
        model=mapAiGatewayInferenceLogsDeleteOutputModel.from_dict(data.get('model')) if data.get('model') else None,
        virtual_model=mapAiGatewayInferenceLogsDeleteOutputVirtualModel.from_dict(data.get('virtual_model')) if data.get('virtual_model') else None,
        metadata=data.get('metadata'),
        route=mapAiGatewayInferenceLogsDeleteOutputRoute.from_dict(data.get('route')) if data.get('route') else None,
        attempts=[mapAiGatewayInferenceLogsDeleteOutputAttempts.from_dict(item) for item in data.get('attempts', []) if item],
        status=data.get('status'),
        finish_reason=data.get('finish_reason'),
        error=mapAiGatewayInferenceLogsDeleteOutputError.from_dict(data.get('error')) if data.get('error') else None,
        tool_calls=mapAiGatewayInferenceLogsDeleteOutputToolCalls.from_dict(data.get('tool_calls')) if data.get('tool_calls') else None,
        client_tool_results=mapAiGatewayInferenceLogsDeleteOutputClientToolResults.from_dict(data.get('client_tool_results')) if data.get('client_tool_results') else None,
        safeguard_review=mapAiGatewayInferenceLogsDeleteOutputSafeguardReview.from_dict(data.get('safeguard_review')) if data.get('safeguard_review') else None,
        safeguard_parent_id=data.get('safeguard_parent_id'),
        usage=mapAiGatewayInferenceLogsDeleteOutputUsage.from_dict(data.get('usage')) if data.get('usage') else None,
        token_charge_status=data.get('token_charge_status'),
        cost=mapAiGatewayInferenceLogsDeleteOutputCost.from_dict(data.get('cost')) if data.get('cost') else None,
        billed_cost=mapAiGatewayInferenceLogsDeleteOutputBilledCost.from_dict(data.get('billed_cost')) if data.get('billed_cost') else None,
        cache=mapAiGatewayInferenceLogsDeleteOutputCache.from_dict(data.get('cache')) if data.get('cache') else None,
        guardrails=mapAiGatewayInferenceLogsDeleteOutputGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        rulesets=[mapAiGatewayInferenceLogsDeleteOutputRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        timing=mapAiGatewayInferenceLogsDeleteOutputTiming.from_dict(data.get('timing')) if data.get('timing') else None,
        request=mapAiGatewayInferenceLogsDeleteOutputRequest.from_dict(data.get('request')) if data.get('request') else None,
        has_content=data.get('has_content'),
        content=mapAiGatewayInferenceLogsDeleteOutputContent.from_dict(data.get('content')) if data.get('content') else None,
        replay_body=data.get('replay_body'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayInferenceLogsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

