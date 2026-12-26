from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsToken:
    object: str
    id: str
    name: str
    prefix: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsModel:
    slug: str
    lab_slug: str
    id: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace:
    rule_id: str
    outcome: str
    error: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets:
    model: str
    reason: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection:
    id: str
    scope: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError:
    code: str
    message: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision:
    model: str
    cached: bool
    forced: List[str]
    latency_ms: float
    input_tokens: float
    cost_usd: float
    source: Optional[str] = None
    connection: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection] = None
    signals: Optional[Dict[str, Any]] = None
    error: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel:
    id: str
    slug: str
    version_id: str
    version_number: float
    reason: str
    trace: List[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace]
    targets: List[str]
    skipped_targets: List[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets]
    rule_id: Optional[str] = None
    decision: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsRoute:
    provider: str
    connection_owner: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttempts:
    provider: str
    connection_owner: str
    started_at: datetime
    duration_ms: float
    outcome: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
    error: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsToolCalls:
    received: float
    delivered: float
    rejected: float
    rejection_reasons: List[str]
    patch_outcomes: List[str]
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults:
    reported: float
    errors: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts:
    tool_use_id: str
    outcome: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview:
    model: str
    duration_ms: float
    verdicts: List[ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts]
    request_id: Optional[str] = None
    cost_usd: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite:
    total: float
    by_ttl: List[ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl]
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsage:
    web_search_calls: float
    input: ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInput
    output: ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsCost:
    total_usd: float
    customer_usd: float
    metorial_usd: float
    decision_usd: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents:
    input: float
    cache_read: float
    cache_write: float
    output: float
    reasoning: float
    web_search: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCost:
    currency: str
    priced: bool
    unpriced_components: List[str]
    total_usd: float
    components: ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents
    pricing_source: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite:
    total: float
    by_ttl: List[ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl]
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage:
    web_search_calls: float
    input: ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput
    output: ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsCache:
    hit: bool
    source_log_id: str
    age_ms: float
    saved_usd: float
    served_usage: ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches:
    check: str
    type: str
    direction: str
    action: str
    count: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrails:
    blocked: bool
    matches: List[ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches]
    truncated: bool
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsTiming:
    received_at: datetime
    completed_at: datetime
    total_ms: float
    upstream_started_at: Optional[datetime] = None
    first_token_at: Optional[datetime] = None
    upstream_ms: Optional[float] = None
    time_to_first_token_ms: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsRequest:
    message_count: Optional[float] = None
    tool_count: Optional[float] = None
    max_output_tokens: Optional[float] = None
    user_agent: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItemsContent:
    request: Dict[str, Any]
    response: Optional[Dict[str, Any]] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputItems:
    object: str
    id: str
    token_id: str
    source: str
    dialect: str
    operation: str
    requested_model: str
    metadata: Dict[str, str]
    attempts: List[ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttempts]
    status: str
    cost: ManagementInstanceAiGatewayInferenceLogsListOutputItemsCost
    rulesets: List[ManagementInstanceAiGatewayInferenceLogsListOutputItemsRulesets]
    timing: ManagementInstanceAiGatewayInferenceLogsListOutputItemsTiming
    request: ManagementInstanceAiGatewayInferenceLogsListOutputItemsRequest
    has_content: bool
    expires_at: datetime
    created_at: datetime
    token: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsToken] = None
    consumer: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsConsumer] = None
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
    model: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsModel] = None
    virtual_model: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel] = None
    route: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsRoute] = None
    finish_reason: Optional[str] = None
    error: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsError] = None
    tool_calls: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsToolCalls] = None
    client_tool_results: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults] = None
    safeguard_review: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview] = None
    safeguard_parent_id: Optional[str] = None
    usage: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsage] = None
    token_charge_status: Optional[str] = None
    billed_cost: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCost] = None
    cache: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsCache] = None
    guardrails: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrails] = None
    content: Optional[ManagementInstanceAiGatewayInferenceLogsListOutputItemsContent] = None
    replay_body: Optional[Dict[str, Any]] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsListOutput:
    object: str
    items: List[ManagementInstanceAiGatewayInferenceLogsListOutputItems]
    pagination: ManagementInstanceAiGatewayInferenceLogsListOutputPagination


class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsToken:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsToken(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        prefix=data.get('prefix')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsConsumer:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsModel:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsModel(
        id=data.get('id'),
        slug=data.get('slug'),
        lab_slug=data.get('lab_slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace(
        rule_id=data.get('rule_id'),
        outcome=data.get('outcome'),
        error=data.get('error')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets(
        model=data.get('model'),
        reason=data.get('reason')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection(
        id=data.get('id'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError(
        code=data.get('code'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision(
        model=data.get('model'),
        source=data.get('source'),
        connection=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        cached=data.get('cached'),
        forced=data.get('forced', []),
        latency_ms=data.get('latency_ms'),
        input_tokens=data.get('input_tokens'),
        cost_usd=data.get('cost_usd'),
        signals=data.get('signals'),
        error=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecisionError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel(
        id=data.get('id'),
        slug=data.get('slug'),
        version_id=data.get('version_id'),
        version_number=data.get('version_number'),
        rule_id=data.get('rule_id'),
        reason=data.get('reason'),
        trace=[mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelTrace.from_dict(item) for item in data.get('trace', []) if item],
        targets=data.get('targets', []),
        skipped_targets=[mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelSkippedTargets.from_dict(item) for item in data.get('skipped_targets', []) if item],
        decision=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModelDecision.from_dict(data.get('decision')) if data.get('decision') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsRoute:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsRoute:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsRoute(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsRoute, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsAttempts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttempts:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttempts(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id'),
        started_at=datetime.fromisoformat(data.get('started_at').replace('Z', '+00:00')) if data.get('started_at') else None,
        duration_ms=data.get('duration_ms'),
        outcome=data.get('outcome'),
        error=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsAttemptsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsAttempts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsError:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsToolCalls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsToolCalls:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsToolCalls(
        received=data.get('received'),
        delivered=data.get('delivered'),
        rejected=data.get('rejected'),
        rejection_reasons=data.get('rejection_reasons', []),
        patch_outcomes=data.get('patch_outcomes', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsToolCalls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults(
        reported=data.get('reported'),
        errors=data.get('errors')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts(
        tool_use_id=data.get('tool_use_id'),
        outcome=data.get('outcome')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview(
        model=data.get('model'),
        request_id=data.get('request_id'),
        duration_ms=data.get('duration_ms'),
        cost_usd=data.get('cost_usd'),
        verdicts=[mapManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReviewVerdicts.from_dict(item) for item in data.get('verdicts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInput:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsage:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsCost:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsCost(
        total_usd=data.get('total_usd'),
        customer_usd=data.get('customer_usd'),
        metorial_usd=data.get('metorial_usd'),
        decision_usd=data.get('decision_usd')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents(
        input=data.get('input'),
        cache_read=data.get('cache_read'),
        cache_write=data.get('cache_write'),
        output=data.get('output'),
        reasoning=data.get('reasoning'),
        web_search=data.get('web_search')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCost:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCost(
        currency=data.get('currency'),
        priced=data.get('priced'),
        unpriced_components=data.get('unpriced_components', []),
        total_usd=data.get('total_usd'),
        components=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCostComponents.from_dict(data.get('components')) if data.get('components') else None,
        pricing_source=data.get('pricing_source')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsCache:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsCache(
        hit=data.get('hit'),
        source_log_id=data.get('source_log_id'),
        age_ms=data.get('age_ms'),
        saved_usd=data.get('saved_usd'),
        served_usage=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCacheServedUsage.from_dict(data.get('served_usage')) if data.get('served_usage') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches(
        check=data.get('check'),
        type=data.get('type'),
        direction=data.get('direction'),
        action=data.get('action'),
        count=data.get('count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrails:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrails(
        blocked=data.get('blocked'),
        matches=[mapManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrailsMatches.from_dict(item) for item in data.get('matches', []) if item],
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsRulesets:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsTiming:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsTiming:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsTiming(
        received_at=datetime.fromisoformat(data.get('received_at').replace('Z', '+00:00')) if data.get('received_at') else None,
        upstream_started_at=datetime.fromisoformat(data.get('upstream_started_at').replace('Z', '+00:00')) if data.get('upstream_started_at') else None,
        first_token_at=datetime.fromisoformat(data.get('first_token_at').replace('Z', '+00:00')) if data.get('first_token_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        total_ms=data.get('total_ms'),
        upstream_ms=data.get('upstream_ms'),
        time_to_first_token_ms=data.get('time_to_first_token_ms')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsTiming, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsRequest:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsRequest(
        message_count=data.get('message_count'),
        tool_count=data.get('tool_count'),
        max_output_tokens=data.get('max_output_tokens'),
        user_agent=data.get('user_agent')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItemsContent:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItemsContent:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItemsContent(
        request=data.get('request'),
        response=data.get('response')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItemsContent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputItems:
        return ManagementInstanceAiGatewayInferenceLogsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        token_id=data.get('token_id'),
        token=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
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
        model=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsModel.from_dict(data.get('model')) if data.get('model') else None,
        virtual_model=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsVirtualModel.from_dict(data.get('virtual_model')) if data.get('virtual_model') else None,
        metadata=data.get('metadata'),
        route=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsRoute.from_dict(data.get('route')) if data.get('route') else None,
        attempts=[mapManagementInstanceAiGatewayInferenceLogsListOutputItemsAttempts.from_dict(item) for item in data.get('attempts', []) if item],
        status=data.get('status'),
        finish_reason=data.get('finish_reason'),
        error=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsError.from_dict(data.get('error')) if data.get('error') else None,
        tool_calls=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsToolCalls.from_dict(data.get('tool_calls')) if data.get('tool_calls') else None,
        client_tool_results=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsClientToolResults.from_dict(data.get('client_tool_results')) if data.get('client_tool_results') else None,
        safeguard_review=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsSafeguardReview.from_dict(data.get('safeguard_review')) if data.get('safeguard_review') else None,
        safeguard_parent_id=data.get('safeguard_parent_id'),
        usage=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsUsage.from_dict(data.get('usage')) if data.get('usage') else None,
        token_charge_status=data.get('token_charge_status'),
        cost=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCost.from_dict(data.get('cost')) if data.get('cost') else None,
        billed_cost=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsBilledCost.from_dict(data.get('billed_cost')) if data.get('billed_cost') else None,
        cache=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsCache.from_dict(data.get('cache')) if data.get('cache') else None,
        guardrails=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        rulesets=[mapManagementInstanceAiGatewayInferenceLogsListOutputItemsRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        timing=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsTiming.from_dict(data.get('timing')) if data.get('timing') else None,
        request=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsRequest.from_dict(data.get('request')) if data.get('request') else None,
        has_content=data.get('has_content'),
        content=mapManagementInstanceAiGatewayInferenceLogsListOutputItemsContent.from_dict(data.get('content')) if data.get('content') else None,
        replay_body=data.get('replay_body'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutputPagination:
        return ManagementInstanceAiGatewayInferenceLogsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListOutput:
        return ManagementInstanceAiGatewayInferenceLogsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayInferenceLogsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayInferenceLogsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayInferenceLogsListQuery:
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


class mapManagementInstanceAiGatewayInferenceLogsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsListQuery:
        return ManagementInstanceAiGatewayInferenceLogsListQuery(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

