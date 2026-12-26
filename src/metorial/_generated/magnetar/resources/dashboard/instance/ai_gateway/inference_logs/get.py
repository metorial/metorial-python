from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputToken:
    object: str
    id: str
    name: str
    prefix: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputModel:
    slug: str
    lab_slug: str
    id: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelTrace:
    rule_id: str
    outcome: str
    error: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets:
    model: str
    reason: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection:
    id: str
    scope: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionError:
    code: str
    message: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecision:
    model: str
    cached: bool
    forced: List[str]
    latency_ms: float
    input_tokens: float
    cost_usd: float
    source: Optional[str] = None
    connection: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection] = None
    signals: Optional[Dict[str, Any]] = None
    error: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionError] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModel:
    id: str
    slug: str
    version_id: str
    version_number: float
    reason: str
    trace: List[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelTrace]
    targets: List[str]
    skipped_targets: List[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets]
    rule_id: Optional[str] = None
    decision: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecision] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputRoute:
    provider: str
    connection_owner: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputAttemptsError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputAttempts:
    provider: str
    connection_owner: str
    started_at: datetime
    duration_ms: float
    outcome: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
    error: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputAttemptsError] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputToolCalls:
    received: float
    delivered: float
    rejected: float
    rejection_reasons: List[str]
    patch_outcomes: List[str]
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputClientToolResults:
    reported: float
    errors: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts:
    tool_use_id: str
    outcome: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReview:
    model: str
    duration_ms: float
    verdicts: List[DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts]
    request_id: Optional[str] = None
    cost_usd: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWrite:
    total: float
    by_ttl: List[DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl]
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWrite
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputUsage:
    web_search_calls: float
    input: DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInput
    output: DashboardInstanceAiGatewayInferenceLogsGetOutputUsageOutput
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputCost:
    total_usd: float
    customer_usd: float
    metorial_usd: float
    decision_usd: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCostComponents:
    input: float
    cache_read: float
    cache_write: float
    output: float
    reasoning: float
    web_search: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCost:
    currency: str
    priced: bool
    unpriced_components: List[str]
    total_usd: float
    components: DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCostComponents
    pricing_source: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite:
    total: float
    by_ttl: List[DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl]
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsage:
    web_search_calls: float
    input: DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInput
    output: DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageOutput
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputCache:
    hit: bool
    source_log_id: str
    age_ms: float
    saved_usd: float
    served_usage: DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsage
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrailsMatches:
    check: str
    type: str
    direction: str
    action: str
    count: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrails:
    blocked: bool
    matches: List[DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrailsMatches]
    truncated: bool
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputTiming:
    received_at: datetime
    completed_at: datetime
    total_ms: float
    upstream_started_at: Optional[datetime] = None
    first_token_at: Optional[datetime] = None
    upstream_ms: Optional[float] = None
    time_to_first_token_ms: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputRequest:
    message_count: Optional[float] = None
    tool_count: Optional[float] = None
    max_output_tokens: Optional[float] = None
    user_agent: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutputContent:
    request: Dict[str, Any]
    response: Optional[Dict[str, Any]] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetOutput:
    object: str
    id: str
    token_id: str
    source: str
    dialect: str
    operation: str
    requested_model: str
    metadata: Dict[str, str]
    attempts: List[DashboardInstanceAiGatewayInferenceLogsGetOutputAttempts]
    status: str
    cost: DashboardInstanceAiGatewayInferenceLogsGetOutputCost
    rulesets: List[DashboardInstanceAiGatewayInferenceLogsGetOutputRulesets]
    timing: DashboardInstanceAiGatewayInferenceLogsGetOutputTiming
    request: DashboardInstanceAiGatewayInferenceLogsGetOutputRequest
    has_content: bool
    expires_at: datetime
    created_at: datetime
    token: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputToken] = None
    consumer: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputConsumer] = None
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
    model: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputModel] = None
    virtual_model: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModel] = None
    route: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputRoute] = None
    finish_reason: Optional[str] = None
    error: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputError] = None
    tool_calls: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputToolCalls] = None
    client_tool_results: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputClientToolResults] = None
    safeguard_review: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReview] = None
    safeguard_parent_id: Optional[str] = None
    usage: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputUsage] = None
    token_charge_status: Optional[str] = None
    billed_cost: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCost] = None
    cache: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputCache] = None
    guardrails: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrails] = None
    content: Optional[DashboardInstanceAiGatewayInferenceLogsGetOutputContent] = None
    replay_body: Optional[Dict[str, Any]] = None


class mapDashboardInstanceAiGatewayInferenceLogsGetOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputToken:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputToken(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        prefix=data.get('prefix')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputConsumer:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputModel:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputModel(
        id=data.get('id'),
        slug=data.get('slug'),
        lab_slug=data.get('lab_slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelTrace:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelTrace:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelTrace(
        rule_id=data.get('rule_id'),
        outcome=data.get('outcome'),
        error=data.get('error')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelTrace, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets(
        model=data.get('model'),
        reason=data.get('reason')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection(
        id=data.get('id'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionError:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionError(
        code=data.get('code'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecision:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecision(
        model=data.get('model'),
        source=data.get('source'),
        connection=mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        cached=data.get('cached'),
        forced=data.get('forced', []),
        latency_ms=data.get('latency_ms'),
        input_tokens=data.get('input_tokens'),
        cost_usd=data.get('cost_usd'),
        signals=data.get('signals'),
        error=mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecisionError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModel:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModel(
        id=data.get('id'),
        slug=data.get('slug'),
        version_id=data.get('version_id'),
        version_number=data.get('version_number'),
        rule_id=data.get('rule_id'),
        reason=data.get('reason'),
        trace=[mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelTrace.from_dict(item) for item in data.get('trace', []) if item],
        targets=data.get('targets', []),
        skipped_targets=[mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelSkippedTargets.from_dict(item) for item in data.get('skipped_targets', []) if item],
        decision=mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModelDecision.from_dict(data.get('decision')) if data.get('decision') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputRoute:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputRoute:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputRoute(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputRoute, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputAttemptsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputAttemptsError:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputAttemptsError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputAttemptsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputAttempts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputAttempts:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputAttempts(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id'),
        started_at=datetime.fromisoformat(data.get('started_at').replace('Z', '+00:00')) if data.get('started_at') else None,
        duration_ms=data.get('duration_ms'),
        outcome=data.get('outcome'),
        error=mapDashboardInstanceAiGatewayInferenceLogsGetOutputAttemptsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputAttempts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputError:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputToolCalls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputToolCalls:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputToolCalls(
        received=data.get('received'),
        delivered=data.get('delivered'),
        rejected=data.get('rejected'),
        rejection_reasons=data.get('rejection_reasons', []),
        patch_outcomes=data.get('patch_outcomes', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputToolCalls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputClientToolResults:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputClientToolResults:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputClientToolResults(
        reported=data.get('reported'),
        errors=data.get('errors')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputClientToolResults, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts(
        tool_use_id=data.get('tool_use_id'),
        outcome=data.get('outcome')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReview:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReview:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReview(
        model=data.get('model'),
        request_id=data.get('request_id'),
        duration_ms=data.get('duration_ms'),
        cost_usd=data.get('cost_usd'),
        verdicts=[mapDashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReviewVerdicts.from_dict(item) for item in data.get('verdicts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReview, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWrite:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInput:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputUsageOutput:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputUsage:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputCost:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputCost(
        total_usd=data.get('total_usd'),
        customer_usd=data.get('customer_usd'),
        metorial_usd=data.get('metorial_usd'),
        decision_usd=data.get('decision_usd')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputBilledCostComponents:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCostComponents:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCostComponents(
        input=data.get('input'),
        cache_read=data.get('cache_read'),
        cache_write=data.get('cache_write'),
        output=data.get('output'),
        reasoning=data.get('reasoning'),
        web_search=data.get('web_search')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCostComponents, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputBilledCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCost:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCost(
        currency=data.get('currency'),
        priced=data.get('priced'),
        unpriced_components=data.get('unpriced_components', []),
        total_usd=data.get('total_usd'),
        components=mapDashboardInstanceAiGatewayInferenceLogsGetOutputBilledCostComponents.from_dict(data.get('components')) if data.get('components') else None,
        pricing_source=data.get('pricing_source')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputBilledCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInput:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageOutput:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsage:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputCache:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputCache(
        hit=data.get('hit'),
        source_log_id=data.get('source_log_id'),
        age_ms=data.get('age_ms'),
        saved_usd=data.get('saved_usd'),
        served_usage=mapDashboardInstanceAiGatewayInferenceLogsGetOutputCacheServedUsage.from_dict(data.get('served_usage')) if data.get('served_usage') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputGuardrailsMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrailsMatches:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrailsMatches(
        check=data.get('check'),
        type=data.get('type'),
        direction=data.get('direction'),
        action=data.get('action'),
        count=data.get('count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrailsMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrails:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrails(
        blocked=data.get('blocked'),
        matches=[mapDashboardInstanceAiGatewayInferenceLogsGetOutputGuardrailsMatches.from_dict(item) for item in data.get('matches', []) if item],
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputRulesets:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputTiming:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputTiming:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputTiming(
        received_at=datetime.fromisoformat(data.get('received_at').replace('Z', '+00:00')) if data.get('received_at') else None,
        upstream_started_at=datetime.fromisoformat(data.get('upstream_started_at').replace('Z', '+00:00')) if data.get('upstream_started_at') else None,
        first_token_at=datetime.fromisoformat(data.get('first_token_at').replace('Z', '+00:00')) if data.get('first_token_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        total_ms=data.get('total_ms'),
        upstream_ms=data.get('upstream_ms'),
        time_to_first_token_ms=data.get('time_to_first_token_ms')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputTiming, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputRequest:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputRequest(
        message_count=data.get('message_count'),
        tool_count=data.get('tool_count'),
        max_output_tokens=data.get('max_output_tokens'),
        user_agent=data.get('user_agent')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutputContent:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutputContent:
        return DashboardInstanceAiGatewayInferenceLogsGetOutputContent(
        request=data.get('request'),
        response=data.get('response')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutputContent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetOutput:
        return DashboardInstanceAiGatewayInferenceLogsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        token_id=data.get('token_id'),
        token=mapDashboardInstanceAiGatewayInferenceLogsGetOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayInferenceLogsGetOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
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
        model=mapDashboardInstanceAiGatewayInferenceLogsGetOutputModel.from_dict(data.get('model')) if data.get('model') else None,
        virtual_model=mapDashboardInstanceAiGatewayInferenceLogsGetOutputVirtualModel.from_dict(data.get('virtual_model')) if data.get('virtual_model') else None,
        metadata=data.get('metadata'),
        route=mapDashboardInstanceAiGatewayInferenceLogsGetOutputRoute.from_dict(data.get('route')) if data.get('route') else None,
        attempts=[mapDashboardInstanceAiGatewayInferenceLogsGetOutputAttempts.from_dict(item) for item in data.get('attempts', []) if item],
        status=data.get('status'),
        finish_reason=data.get('finish_reason'),
        error=mapDashboardInstanceAiGatewayInferenceLogsGetOutputError.from_dict(data.get('error')) if data.get('error') else None,
        tool_calls=mapDashboardInstanceAiGatewayInferenceLogsGetOutputToolCalls.from_dict(data.get('tool_calls')) if data.get('tool_calls') else None,
        client_tool_results=mapDashboardInstanceAiGatewayInferenceLogsGetOutputClientToolResults.from_dict(data.get('client_tool_results')) if data.get('client_tool_results') else None,
        safeguard_review=mapDashboardInstanceAiGatewayInferenceLogsGetOutputSafeguardReview.from_dict(data.get('safeguard_review')) if data.get('safeguard_review') else None,
        safeguard_parent_id=data.get('safeguard_parent_id'),
        usage=mapDashboardInstanceAiGatewayInferenceLogsGetOutputUsage.from_dict(data.get('usage')) if data.get('usage') else None,
        token_charge_status=data.get('token_charge_status'),
        cost=mapDashboardInstanceAiGatewayInferenceLogsGetOutputCost.from_dict(data.get('cost')) if data.get('cost') else None,
        billed_cost=mapDashboardInstanceAiGatewayInferenceLogsGetOutputBilledCost.from_dict(data.get('billed_cost')) if data.get('billed_cost') else None,
        cache=mapDashboardInstanceAiGatewayInferenceLogsGetOutputCache.from_dict(data.get('cache')) if data.get('cache') else None,
        guardrails=mapDashboardInstanceAiGatewayInferenceLogsGetOutputGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        rulesets=[mapDashboardInstanceAiGatewayInferenceLogsGetOutputRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        timing=mapDashboardInstanceAiGatewayInferenceLogsGetOutputTiming.from_dict(data.get('timing')) if data.get('timing') else None,
        request=mapDashboardInstanceAiGatewayInferenceLogsGetOutputRequest.from_dict(data.get('request')) if data.get('request') else None,
        has_content=data.get('has_content'),
        content=mapDashboardInstanceAiGatewayInferenceLogsGetOutputContent.from_dict(data.get('content')) if data.get('content') else None,
        replay_body=data.get('replay_body'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayInferenceLogsGetQuery:
    include_content: Optional[bool] = None


class mapDashboardInstanceAiGatewayInferenceLogsGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsGetQuery:
        return DashboardInstanceAiGatewayInferenceLogsGetQuery(
        include_content=data.get('include_content')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

