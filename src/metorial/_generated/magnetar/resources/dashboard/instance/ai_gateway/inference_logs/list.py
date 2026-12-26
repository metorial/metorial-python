from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsToken:
    object: str
    id: str
    name: str
    prefix: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsModel:
    slug: str
    lab_slug: str
    id: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace:
    rule_id: str
    outcome: str
    error: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets:
    model: str
    reason: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection:
    id: str
    scope: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError:
    code: str
    message: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision:
    model: str
    cached: bool
    forced: List[str]
    latency_ms: float
    input_tokens: float
    cost_usd: float
    source: Optional[str] = None
    connection: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection] = None
    signals: Optional[Dict[str, Any]] = None
    error: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel:
    id: str
    slug: str
    version_id: str
    version_number: float
    reason: str
    trace: List[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace]
    targets: List[str]
    skipped_targets: List[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets]
    rule_id: Optional[str] = None
    decision: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsRoute:
    provider: str
    connection_owner: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttempts:
    provider: str
    connection_owner: str
    started_at: datetime
    duration_ms: float
    outcome: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
    error: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsToolCalls:
    received: float
    delivered: float
    rejected: float
    rejection_reasons: List[str]
    patch_outcomes: List[str]
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults:
    reported: float
    errors: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts:
    tool_use_id: str
    outcome: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview:
    model: str
    duration_ms: float
    verdicts: List[DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts]
    request_id: Optional[str] = None
    cost_usd: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite:
    total: float
    by_ttl: List[DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl]
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsage:
    web_search_calls: float
    input: DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInput
    output: DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsCost:
    total_usd: float
    customer_usd: float
    metorial_usd: float
    decision_usd: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents:
    input: float
    cache_read: float
    cache_write: float
    output: float
    reasoning: float
    web_search: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCost:
    currency: str
    priced: bool
    unpriced_components: List[str]
    total_usd: float
    components: DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents
    pricing_source: str
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite:
    total: float
    by_ttl: List[DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl]
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage:
    web_search_calls: float
    input: DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput
    output: DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsCache:
    hit: bool
    source_log_id: str
    age_ms: float
    saved_usd: float
    served_usage: DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches:
    check: str
    type: str
    direction: str
    action: str
    count: float
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrails:
    blocked: bool
    matches: List[DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches]
    truncated: bool
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsTiming:
    received_at: datetime
    completed_at: datetime
    total_ms: float
    upstream_started_at: Optional[datetime] = None
    first_token_at: Optional[datetime] = None
    upstream_ms: Optional[float] = None
    time_to_first_token_ms: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsRequest:
    message_count: Optional[float] = None
    tool_count: Optional[float] = None
    max_output_tokens: Optional[float] = None
    user_agent: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItemsContent:
    request: Dict[str, Any]
    response: Optional[Dict[str, Any]] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputItems:
    object: str
    id: str
    token_id: str
    source: str
    dialect: str
    operation: str
    requested_model: str
    metadata: Dict[str, str]
    attempts: List[DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttempts]
    status: str
    cost: DashboardInstanceAiGatewayInferenceLogsListOutputItemsCost
    rulesets: List[DashboardInstanceAiGatewayInferenceLogsListOutputItemsRulesets]
    timing: DashboardInstanceAiGatewayInferenceLogsListOutputItemsTiming
    request: DashboardInstanceAiGatewayInferenceLogsListOutputItemsRequest
    has_content: bool
    expires_at: datetime
    created_at: datetime
    token: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsToken] = None
    consumer: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsConsumer] = None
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
    model: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsModel] = None
    virtual_model: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel] = None
    route: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsRoute] = None
    finish_reason: Optional[str] = None
    error: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsError] = None
    tool_calls: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsToolCalls] = None
    client_tool_results: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults] = None
    safeguard_review: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview] = None
    safeguard_parent_id: Optional[str] = None
    usage: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsage] = None
    token_charge_status: Optional[str] = None
    billed_cost: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCost] = None
    cache: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsCache] = None
    guardrails: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrails] = None
    content: Optional[DashboardInstanceAiGatewayInferenceLogsListOutputItemsContent] = None
    replay_body: Optional[Dict[str, Any]] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayInferenceLogsListOutput:
    object: str
    items: List[DashboardInstanceAiGatewayInferenceLogsListOutputItems]
    pagination: DashboardInstanceAiGatewayInferenceLogsListOutputPagination


class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsToken:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsToken(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        prefix=data.get('prefix')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsConsumer:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsModel:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsModel(
        id=data.get('id'),
        slug=data.get('slug'),
        lab_slug=data.get('lab_slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace(
        rule_id=data.get('rule_id'),
        outcome=data.get('outcome'),
        error=data.get('error')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets(
        model=data.get('model'),
        reason=data.get('reason')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection(
        id=data.get('id'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError(
        code=data.get('code'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision(
        model=data.get('model'),
        source=data.get('source'),
        connection=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        cached=data.get('cached'),
        forced=data.get('forced', []),
        latency_ms=data.get('latency_ms'),
        input_tokens=data.get('input_tokens'),
        cost_usd=data.get('cost_usd'),
        signals=data.get('signals'),
        error=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel(
        id=data.get('id'),
        slug=data.get('slug'),
        version_id=data.get('version_id'),
        version_number=data.get('version_number'),
        rule_id=data.get('rule_id'),
        reason=data.get('reason'),
        trace=[mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace.from_dict(item) for item in data.get('trace', []) if item],
        targets=data.get('targets', []),
        skipped_targets=[mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets.from_dict(item) for item in data.get('skipped_targets', []) if item],
        decision=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision.from_dict(data.get('decision')) if data.get('decision') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsRoute:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsRoute:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsRoute(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsRoute, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsAttempts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttempts:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttempts(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id'),
        started_at=datetime.fromisoformat(data.get('started_at').replace('Z', '+00:00')) if data.get('started_at') else None,
        duration_ms=data.get('duration_ms'),
        outcome=data.get('outcome'),
        error=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsAttempts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsError:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsToolCalls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsToolCalls:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsToolCalls(
        received=data.get('received'),
        delivered=data.get('delivered'),
        rejected=data.get('rejected'),
        rejection_reasons=data.get('rejection_reasons', []),
        patch_outcomes=data.get('patch_outcomes', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsToolCalls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults(
        reported=data.get('reported'),
        errors=data.get('errors')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts(
        tool_use_id=data.get('tool_use_id'),
        outcome=data.get('outcome')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview(
        model=data.get('model'),
        request_id=data.get('request_id'),
        duration_ms=data.get('duration_ms'),
        cost_usd=data.get('cost_usd'),
        verdicts=[mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts.from_dict(item) for item in data.get('verdicts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInput:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsage:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsCost:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsCost(
        total_usd=data.get('total_usd'),
        customer_usd=data.get('customer_usd'),
        metorial_usd=data.get('metorial_usd'),
        decision_usd=data.get('decision_usd')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents(
        input=data.get('input'),
        cache_read=data.get('cache_read'),
        cache_write=data.get('cache_write'),
        output=data.get('output'),
        reasoning=data.get('reasoning'),
        web_search=data.get('web_search')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCost:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCost(
        currency=data.get('currency'),
        priced=data.get('priced'),
        unpriced_components=data.get('unpriced_components', []),
        total_usd=data.get('total_usd'),
        components=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents.from_dict(data.get('components')) if data.get('components') else None,
        pricing_source=data.get('pricing_source')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsCache:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsCache(
        hit=data.get('hit'),
        source_log_id=data.get('source_log_id'),
        age_ms=data.get('age_ms'),
        saved_usd=data.get('saved_usd'),
        served_usage=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage.from_dict(data.get('served_usage')) if data.get('served_usage') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches(
        check=data.get('check'),
        type=data.get('type'),
        direction=data.get('direction'),
        action=data.get('action'),
        count=data.get('count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrails:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrails(
        blocked=data.get('blocked'),
        matches=[mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches.from_dict(item) for item in data.get('matches', []) if item],
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsRulesets:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsTiming:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsTiming:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsTiming(
        received_at=datetime.fromisoformat(data.get('received_at').replace('Z', '+00:00')) if data.get('received_at') else None,
        upstream_started_at=datetime.fromisoformat(data.get('upstream_started_at').replace('Z', '+00:00')) if data.get('upstream_started_at') else None,
        first_token_at=datetime.fromisoformat(data.get('first_token_at').replace('Z', '+00:00')) if data.get('first_token_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        total_ms=data.get('total_ms'),
        upstream_ms=data.get('upstream_ms'),
        time_to_first_token_ms=data.get('time_to_first_token_ms')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsTiming, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsRequest:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsRequest(
        message_count=data.get('message_count'),
        tool_count=data.get('tool_count'),
        max_output_tokens=data.get('max_output_tokens'),
        user_agent=data.get('user_agent')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsContent:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItemsContent:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItemsContent(
        request=data.get('request'),
        response=data.get('response')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItemsContent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputItems:
        return DashboardInstanceAiGatewayInferenceLogsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        token_id=data.get('token_id'),
        token=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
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
        model=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsModel.from_dict(data.get('model')) if data.get('model') else None,
        virtual_model=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel.from_dict(data.get('virtual_model')) if data.get('virtual_model') else None,
        metadata=data.get('metadata'),
        route=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsRoute.from_dict(data.get('route')) if data.get('route') else None,
        attempts=[mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsAttempts.from_dict(item) for item in data.get('attempts', []) if item],
        status=data.get('status'),
        finish_reason=data.get('finish_reason'),
        error=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsError.from_dict(data.get('error')) if data.get('error') else None,
        tool_calls=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsToolCalls.from_dict(data.get('tool_calls')) if data.get('tool_calls') else None,
        client_tool_results=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults.from_dict(data.get('client_tool_results')) if data.get('client_tool_results') else None,
        safeguard_review=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview.from_dict(data.get('safeguard_review')) if data.get('safeguard_review') else None,
        safeguard_parent_id=data.get('safeguard_parent_id'),
        usage=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsUsage.from_dict(data.get('usage')) if data.get('usage') else None,
        token_charge_status=data.get('token_charge_status'),
        cost=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCost.from_dict(data.get('cost')) if data.get('cost') else None,
        billed_cost=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsBilledCost.from_dict(data.get('billed_cost')) if data.get('billed_cost') else None,
        cache=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsCache.from_dict(data.get('cache')) if data.get('cache') else None,
        guardrails=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        rulesets=[mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        timing=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsTiming.from_dict(data.get('timing')) if data.get('timing') else None,
        request=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsRequest.from_dict(data.get('request')) if data.get('request') else None,
        has_content=data.get('has_content'),
        content=mapDashboardInstanceAiGatewayInferenceLogsListOutputItemsContent.from_dict(data.get('content')) if data.get('content') else None,
        replay_body=data.get('replay_body'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutputPagination:
        return DashboardInstanceAiGatewayInferenceLogsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayInferenceLogsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListOutput:
        return DashboardInstanceAiGatewayInferenceLogsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayInferenceLogsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayInferenceLogsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayInferenceLogsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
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
    id: Optional[Union[str, List[str]]] = None
    from_: Optional[datetime] = None
    to: Optional[datetime] = None
    request_id: Optional[str] = None


class mapDashboardInstanceAiGatewayInferenceLogsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayInferenceLogsListQuery:
        return DashboardInstanceAiGatewayInferenceLogsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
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
        id=data.get('id'),
        from_=datetime.fromisoformat(data.get('from').replace('Z', '+00:00')) if data.get('from') else None,
        to=datetime.fromisoformat(data.get('to').replace('Z', '+00:00')) if data.get('to') else None,
        request_id=data.get('request_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayInferenceLogsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

