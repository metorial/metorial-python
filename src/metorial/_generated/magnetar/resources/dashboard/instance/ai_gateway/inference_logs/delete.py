from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputToken:
    object: str
    id: str
    name: str
    prefix: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputModel:
    slug: str
    lab_slug: str
    id: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace:
    rule_id: str
    outcome: str
    error: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets:
    model: str
    reason: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection:
    id: str
    scope: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError:
    code: str
    message: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision:
    model: str
    cached: bool
    forced: List[str]
    latency_ms: float
    input_tokens: float
    cost_usd: float
    source: Optional[str] = None
    connection: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection] = None
    signals: Optional[Dict[str, Any]] = None
    error: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel:
    id: str
    slug: str
    version_id: str
    version_number: float
    reason: str
    trace: List[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace]
    targets: List[str]
    skipped_targets: List[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets]
    rule_id: Optional[str] = None
    decision: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputRoute:
    provider: str
    connection_owner: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttempts:
    provider: str
    connection_owner: str
    started_at: datetime
    duration_ms: float
    outcome: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
    error: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputToolCalls:
    received: float
    delivered: float
    rejected: float
    rejection_reasons: List[str]
    patch_outcomes: List[str]
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults:
    reported: float
    errors: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts:
    tool_use_id: str
    outcome: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview:
    model: str
    duration_ms: float
    verdicts: List[DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts]
    request_id: Optional[str] = None
    cost_usd: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite:
    total: float
    by_ttl: List[DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl]
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsage:
    web_search_calls: float
    input: DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInput
    output: DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputCost:
    total_usd: float
    customer_usd: float
    metorial_usd: float
    decision_usd: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents:
    input: float
    cache_read: float
    cache_write: float
    output: float
    reasoning: float
    web_search: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCost:
    currency: str
    priced: bool
    unpriced_components: List[str]
    total_usd: float
    components: DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents
    pricing_source: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite:
    total: float
    by_ttl: List[DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl]
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage:
    web_search_calls: float
    input: DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput
    output: DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputCache:
    hit: bool
    source_log_id: str
    age_ms: float
    saved_usd: float
    served_usage: DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches:
    check: str
    type: str
    direction: str
    action: str
    count: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrails:
    blocked: bool
    matches: List[DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches]
    truncated: bool
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputTiming:
    received_at: datetime
    completed_at: datetime
    total_ms: float
    upstream_started_at: Optional[datetime] = None
    first_token_at: Optional[datetime] = None
    upstream_ms: Optional[float] = None
    time_to_first_token_ms: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputRequest:
    message_count: Optional[float] = None
    tool_count: Optional[float] = None
    max_output_tokens: Optional[float] = None
    user_agent: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutputContent:
    request: Dict[str, Any]
    response: Optional[Dict[str, Any]] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsDeleteOutput:
    object: str
    id: str
    token_id: str
    source: str
    dialect: str
    operation: str
    requested_model: str
    metadata: Dict[str, str]
    attempts: List[DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttempts]
    status: str
    cost: DashboardInstanceAiGatewayInferenceLogsDeleteOutputCost
    rulesets: List[DashboardInstanceAiGatewayInferenceLogsDeleteOutputRulesets]
    timing: DashboardInstanceAiGatewayInferenceLogsDeleteOutputTiming
    request: DashboardInstanceAiGatewayInferenceLogsDeleteOutputRequest
    has_content: bool
    expires_at: datetime
    created_at: datetime
    token: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputToken] = None
    consumer: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputConsumer] = None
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
    model: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputModel] = None
    virtual_model: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel] = None
    route: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputRoute] = None
    finish_reason: Optional[str] = None
    error: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputError] = None
    tool_calls: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputToolCalls] = None
    client_tool_results: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults] = None
    safeguard_review: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview] = None
    safeguard_parent_id: Optional[str] = None
    usage: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsage] = None
    token_charge_status: Optional[str] = None
    billed_cost: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCost] = None
    cache: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputCache] = None
    guardrails: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrails] = None
    content: Optional[DashboardInstanceAiGatewayInferenceLogsDeleteOutputContent] = None
    replay_body: Optional[Dict[str, Any]] = None


class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputToken:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputToken(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        prefix=data.get('prefix')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputConsumer:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputModel:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputModel(
        id=data.get('id'),
        slug=data.get('slug'),
        lab_slug=data.get('lab_slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace(
        rule_id=data.get('rule_id'),
        outcome=data.get('outcome'),
        error=data.get('error')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets(
        model=data.get('model'),
        reason=data.get('reason')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection(
        id=data.get('id'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError(
        code=data.get('code'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision(
        model=data.get('model'),
        source=data.get('source'),
        connection=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        cached=data.get('cached'),
        forced=data.get('forced', []),
        latency_ms=data.get('latency_ms'),
        input_tokens=data.get('input_tokens'),
        cost_usd=data.get('cost_usd'),
        signals=data.get('signals'),
        error=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel(
        id=data.get('id'),
        slug=data.get('slug'),
        version_id=data.get('version_id'),
        version_number=data.get('version_number'),
        rule_id=data.get('rule_id'),
        reason=data.get('reason'),
        trace=[mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace.from_dict(item) for item in data.get('trace', []) if item],
        targets=data.get('targets', []),
        skipped_targets=[mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets.from_dict(item) for item in data.get('skipped_targets', []) if item],
        decision=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision.from_dict(data.get('decision')) if data.get('decision') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputRoute:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputRoute:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputRoute(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputRoute, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputAttempts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttempts:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttempts(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id'),
        started_at=datetime.fromisoformat(data.get('started_at').replace('Z', '+00:00')) if data.get('started_at') else None,
        duration_ms=data.get('duration_ms'),
        outcome=data.get('outcome'),
        error=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputAttempts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputError:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputToolCalls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputToolCalls:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputToolCalls(
        received=data.get('received'),
        delivered=data.get('delivered'),
        rejected=data.get('rejected'),
        rejection_reasons=data.get('rejection_reasons', []),
        patch_outcomes=data.get('patch_outcomes', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputToolCalls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults(
        reported=data.get('reported'),
        errors=data.get('errors')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts(
        tool_use_id=data.get('tool_use_id'),
        outcome=data.get('outcome')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview(
        model=data.get('model'),
        request_id=data.get('request_id'),
        duration_ms=data.get('duration_ms'),
        cost_usd=data.get('cost_usd'),
        verdicts=[mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts.from_dict(item) for item in data.get('verdicts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInput:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsage:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputCost:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputCost(
        total_usd=data.get('total_usd'),
        customer_usd=data.get('customer_usd'),
        metorial_usd=data.get('metorial_usd'),
        decision_usd=data.get('decision_usd')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents(
        input=data.get('input'),
        cache_read=data.get('cache_read'),
        cache_write=data.get('cache_write'),
        output=data.get('output'),
        reasoning=data.get('reasoning'),
        web_search=data.get('web_search')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCost:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCost(
        currency=data.get('currency'),
        priced=data.get('priced'),
        unpriced_components=data.get('unpriced_components', []),
        total_usd=data.get('total_usd'),
        components=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents.from_dict(data.get('components')) if data.get('components') else None,
        pricing_source=data.get('pricing_source')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputCache:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputCache(
        hit=data.get('hit'),
        source_log_id=data.get('source_log_id'),
        age_ms=data.get('age_ms'),
        saved_usd=data.get('saved_usd'),
        served_usage=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage.from_dict(data.get('served_usage')) if data.get('served_usage') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches(
        check=data.get('check'),
        type=data.get('type'),
        direction=data.get('direction'),
        action=data.get('action'),
        count=data.get('count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrails:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrails(
        blocked=data.get('blocked'),
        matches=[mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches.from_dict(item) for item in data.get('matches', []) if item],
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputRulesets:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputTiming:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputTiming:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputTiming(
        received_at=datetime.fromisoformat(data.get('received_at').replace('Z', '+00:00')) if data.get('received_at') else None,
        upstream_started_at=datetime.fromisoformat(data.get('upstream_started_at').replace('Z', '+00:00')) if data.get('upstream_started_at') else None,
        first_token_at=datetime.fromisoformat(data.get('first_token_at').replace('Z', '+00:00')) if data.get('first_token_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        total_ms=data.get('total_ms'),
        upstream_ms=data.get('upstream_ms'),
        time_to_first_token_ms=data.get('time_to_first_token_ms')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputTiming, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputRequest:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputRequest(
        message_count=data.get('message_count'),
        tool_count=data.get('tool_count'),
        max_output_tokens=data.get('max_output_tokens'),
        user_agent=data.get('user_agent')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputContent:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutputContent:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutputContent(
        request=data.get('request'),
        response=data.get('response')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutputContent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsDeleteOutput:
        return DashboardInstanceAiGatewayInferenceLogsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        token_id=data.get('token_id'),
        token=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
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
        model=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputModel.from_dict(data.get('model')) if data.get('model') else None,
        virtual_model=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel.from_dict(data.get('virtual_model')) if data.get('virtual_model') else None,
        metadata=data.get('metadata'),
        route=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputRoute.from_dict(data.get('route')) if data.get('route') else None,
        attempts=[mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputAttempts.from_dict(item) for item in data.get('attempts', []) if item],
        status=data.get('status'),
        finish_reason=data.get('finish_reason'),
        error=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputError.from_dict(data.get('error')) if data.get('error') else None,
        tool_calls=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputToolCalls.from_dict(data.get('tool_calls')) if data.get('tool_calls') else None,
        client_tool_results=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults.from_dict(data.get('client_tool_results')) if data.get('client_tool_results') else None,
        safeguard_review=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview.from_dict(data.get('safeguard_review')) if data.get('safeguard_review') else None,
        safeguard_parent_id=data.get('safeguard_parent_id'),
        usage=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputUsage.from_dict(data.get('usage')) if data.get('usage') else None,
        token_charge_status=data.get('token_charge_status'),
        cost=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCost.from_dict(data.get('cost')) if data.get('cost') else None,
        billed_cost=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputBilledCost.from_dict(data.get('billed_cost')) if data.get('billed_cost') else None,
        cache=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputCache.from_dict(data.get('cache')) if data.get('cache') else None,
        guardrails=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        rulesets=[mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        timing=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputTiming.from_dict(data.get('timing')) if data.get('timing') else None,
        request=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputRequest.from_dict(data.get('request')) if data.get('request') else None,
        has_content=data.get('has_content'),
        content=mapDashboardInstanceAiGatewayInferenceLogsDeleteOutputContent.from_dict(data.get('content')) if data.get('content') else None,
        replay_body=data.get('replay_body'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

