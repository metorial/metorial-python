from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputToken:
    object: str
    id: str
    name: str
    prefix: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputConsumer:
    object: str
    id: str
    name: str
    email: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputModel:
    slug: str
    lab_slug: str
    id: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace:
    rule_id: str
    outcome: str
    error: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets:
    model: str
    reason: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection:
    id: str
    scope: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError:
    code: str
    message: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision:
    model: str
    cached: bool
    forced: List[str]
    latency_ms: float
    input_tokens: float
    cost_usd: float
    source: Optional[str] = None
    connection: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection] = None
    signals: Optional[Dict[str, Any]] = None
    error: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel:
    id: str
    slug: str
    version_id: str
    version_number: float
    reason: str
    trace: List[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace]
    targets: List[str]
    skipped_targets: List[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets]
    rule_id: Optional[str] = None
    decision: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputRoute:
    provider: str
    connection_owner: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttempts:
    provider: str
    connection_owner: str
    started_at: datetime
    duration_ms: float
    outcome: str
    connection_id: Optional[str] = None
    vendor_model_id: Optional[str] = None
    error: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputError:
    code: str
    message: str
    stage: Optional[str] = None
    param: Optional[str] = None
    http_status: Optional[float] = None
    provider_code: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputToolCalls:
    received: float
    delivered: float
    rejected: float
    rejection_reasons: List[str]
    patch_outcomes: List[str]
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults:
    reported: float
    errors: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts:
    tool_use_id: str
    outcome: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview:
    model: str
    duration_ms: float
    verdicts: List[ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts]
    request_id: Optional[str] = None
    cost_usd: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite:
    total: float
    by_ttl: List[ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl]
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsage:
    web_search_calls: float
    input: ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInput
    output: ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputCost:
    total_usd: float
    customer_usd: float
    metorial_usd: float
    decision_usd: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents:
    input: float
    cache_read: float
    cache_write: float
    output: float
    reasoning: float
    web_search: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCost:
    currency: str
    priced: bool
    unpriced_components: List[str]
    total_usd: float
    components: ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents
    pricing_source: str
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl:
    tokens: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite:
    total: float
    by_ttl: List[ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl]
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput:
    total: float
    no_cache: float
    cache_read: float
    cache_write: ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput:
    total: float
    text: float
    reasoning: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage:
    web_search_calls: float
    input: ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput
    output: ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputCache:
    hit: bool
    source_log_id: str
    age_ms: float
    saved_usd: float
    served_usage: ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches:
    check: str
    type: str
    direction: str
    action: str
    count: float
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrails:
    blocked: bool
    matches: List[ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches]
    truncated: bool
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputTiming:
    received_at: datetime
    completed_at: datetime
    total_ms: float
    upstream_started_at: Optional[datetime] = None
    first_token_at: Optional[datetime] = None
    upstream_ms: Optional[float] = None
    time_to_first_token_ms: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputRequest:
    message_count: Optional[float] = None
    tool_count: Optional[float] = None
    max_output_tokens: Optional[float] = None
    user_agent: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutputContent:
    request: Dict[str, Any]
    response: Optional[Dict[str, Any]] = None
@dataclass
class ManagementInstanceAiGatewayInferenceLogsDeleteOutput:
    object: str
    id: str
    token_id: str
    source: str
    dialect: str
    operation: str
    requested_model: str
    metadata: Dict[str, str]
    attempts: List[ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttempts]
    status: str
    cost: ManagementInstanceAiGatewayInferenceLogsDeleteOutputCost
    rulesets: List[ManagementInstanceAiGatewayInferenceLogsDeleteOutputRulesets]
    timing: ManagementInstanceAiGatewayInferenceLogsDeleteOutputTiming
    request: ManagementInstanceAiGatewayInferenceLogsDeleteOutputRequest
    has_content: bool
    expires_at: datetime
    created_at: datetime
    token: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputToken] = None
    consumer: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputConsumer] = None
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
    model: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputModel] = None
    virtual_model: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel] = None
    route: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputRoute] = None
    finish_reason: Optional[str] = None
    error: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputError] = None
    tool_calls: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputToolCalls] = None
    client_tool_results: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults] = None
    safeguard_review: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview] = None
    safeguard_parent_id: Optional[str] = None
    usage: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsage] = None
    token_charge_status: Optional[str] = None
    billed_cost: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCost] = None
    cache: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputCache] = None
    guardrails: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrails] = None
    content: Optional[ManagementInstanceAiGatewayInferenceLogsDeleteOutputContent] = None
    replay_body: Optional[Dict[str, Any]] = None


class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputToken:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputToken(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        prefix=data.get('prefix')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputConsumer:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputConsumer(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        email=data.get('email')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputModel:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputModel(
        id=data.get('id'),
        slug=data.get('slug'),
        lab_slug=data.get('lab_slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace(
        rule_id=data.get('rule_id'),
        outcome=data.get('outcome'),
        error=data.get('error')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets(
        model=data.get('model'),
        reason=data.get('reason')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection(
        id=data.get('id'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError(
        code=data.get('code'),
        message=data.get('message')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision(
        model=data.get('model'),
        source=data.get('source'),
        connection=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionConnection.from_dict(data.get('connection')) if data.get('connection') else None,
        cached=data.get('cached'),
        forced=data.get('forced', []),
        latency_ms=data.get('latency_ms'),
        input_tokens=data.get('input_tokens'),
        cost_usd=data.get('cost_usd'),
        signals=data.get('signals'),
        error=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecisionError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel(
        id=data.get('id'),
        slug=data.get('slug'),
        version_id=data.get('version_id'),
        version_number=data.get('version_number'),
        rule_id=data.get('rule_id'),
        reason=data.get('reason'),
        trace=[mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelTrace.from_dict(item) for item in data.get('trace', []) if item],
        targets=data.get('targets', []),
        skipped_targets=[mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelSkippedTargets.from_dict(item) for item in data.get('skipped_targets', []) if item],
        decision=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModelDecision.from_dict(data.get('decision')) if data.get('decision') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputRoute:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputRoute:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputRoute(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputRoute, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputAttempts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttempts:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttempts(
        provider=data.get('provider'),
        connection_owner=data.get('connection_owner'),
        connection_id=data.get('connection_id'),
        vendor_model_id=data.get('vendor_model_id'),
        started_at=datetime.fromisoformat(data.get('started_at').replace('Z', '+00:00')) if data.get('started_at') else None,
        duration_ms=data.get('duration_ms'),
        outcome=data.get('outcome'),
        error=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputAttemptsError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputAttempts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputError:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputError(
        code=data.get('code'),
        message=data.get('message'),
        stage=data.get('stage'),
        param=data.get('param'),
        http_status=data.get('http_status'),
        provider_code=data.get('provider_code')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputToolCalls:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputToolCalls:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputToolCalls(
        received=data.get('received'),
        delivered=data.get('delivered'),
        rejected=data.get('rejected'),
        rejection_reasons=data.get('rejection_reasons', []),
        patch_outcomes=data.get('patch_outcomes', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputToolCalls, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults(
        reported=data.get('reported'),
        errors=data.get('errors')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts(
        tool_use_id=data.get('tool_use_id'),
        outcome=data.get('outcome')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview(
        model=data.get('model'),
        request_id=data.get('request_id'),
        duration_ms=data.get('duration_ms'),
        cost_usd=data.get('cost_usd'),
        verdicts=[mapManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReviewVerdicts.from_dict(item) for item in data.get('verdicts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInput:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsage:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputCost:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputCost(
        total_usd=data.get('total_usd'),
        customer_usd=data.get('customer_usd'),
        metorial_usd=data.get('metorial_usd'),
        decision_usd=data.get('decision_usd')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents(
        input=data.get('input'),
        cache_read=data.get('cache_read'),
        cache_write=data.get('cache_write'),
        output=data.get('output'),
        reasoning=data.get('reasoning'),
        web_search=data.get('web_search')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCost:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCost:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCost(
        currency=data.get('currency'),
        priced=data.get('priced'),
        unpriced_components=data.get('unpriced_components', []),
        total_usd=data.get('total_usd'),
        components=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCostComponents.from_dict(data.get('components')) if data.get('components') else None,
        pricing_source=data.get('pricing_source')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCost, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl(
        ttl=data.get('ttl'),
        tokens=data.get('tokens')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite(
        total=data.get('total'),
        by_ttl=[mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWriteByTtl.from_dict(item) for item in data.get('by_ttl', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput(
        total=data.get('total'),
        no_cache=data.get('no_cache'),
        cache_read=data.get('cache_read'),
        cache_write=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInputCacheWrite.from_dict(data.get('cache_write')) if data.get('cache_write') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput(
        total=data.get('total'),
        text=data.get('text'),
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage(
        web_search_calls=data.get('web_search_calls'),
        input=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageInput.from_dict(data.get('input')) if data.get('input') else None,
        output=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsageOutput.from_dict(data.get('output')) if data.get('output') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputCache:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputCache(
        hit=data.get('hit'),
        source_log_id=data.get('source_log_id'),
        age_ms=data.get('age_ms'),
        saved_usd=data.get('saved_usd'),
        served_usage=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCacheServedUsage.from_dict(data.get('served_usage')) if data.get('served_usage') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches(
        check=data.get('check'),
        type=data.get('type'),
        direction=data.get('direction'),
        action=data.get('action'),
        count=data.get('count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrails:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrails(
        blocked=data.get('blocked'),
        matches=[mapManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrailsMatches.from_dict(item) for item in data.get('matches', []) if item],
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputRulesets:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputTiming:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputTiming:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputTiming(
        received_at=datetime.fromisoformat(data.get('received_at').replace('Z', '+00:00')) if data.get('received_at') else None,
        upstream_started_at=datetime.fromisoformat(data.get('upstream_started_at').replace('Z', '+00:00')) if data.get('upstream_started_at') else None,
        first_token_at=datetime.fromisoformat(data.get('first_token_at').replace('Z', '+00:00')) if data.get('first_token_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None,
        total_ms=data.get('total_ms'),
        upstream_ms=data.get('upstream_ms'),
        time_to_first_token_ms=data.get('time_to_first_token_ms')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputTiming, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputRequest:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputRequest(
        message_count=data.get('message_count'),
        tool_count=data.get('tool_count'),
        max_output_tokens=data.get('max_output_tokens'),
        user_agent=data.get('user_agent')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutputContent:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutputContent:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutputContent(
        request=data.get('request'),
        response=data.get('response')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutputContent, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayInferenceLogsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayInferenceLogsDeleteOutput:
        return ManagementInstanceAiGatewayInferenceLogsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        token_id=data.get('token_id'),
        token=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None,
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
        model=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputModel.from_dict(data.get('model')) if data.get('model') else None,
        virtual_model=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputVirtualModel.from_dict(data.get('virtual_model')) if data.get('virtual_model') else None,
        metadata=data.get('metadata'),
        route=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputRoute.from_dict(data.get('route')) if data.get('route') else None,
        attempts=[mapManagementInstanceAiGatewayInferenceLogsDeleteOutputAttempts.from_dict(item) for item in data.get('attempts', []) if item],
        status=data.get('status'),
        finish_reason=data.get('finish_reason'),
        error=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputError.from_dict(data.get('error')) if data.get('error') else None,
        tool_calls=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputToolCalls.from_dict(data.get('tool_calls')) if data.get('tool_calls') else None,
        client_tool_results=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputClientToolResults.from_dict(data.get('client_tool_results')) if data.get('client_tool_results') else None,
        safeguard_review=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputSafeguardReview.from_dict(data.get('safeguard_review')) if data.get('safeguard_review') else None,
        safeguard_parent_id=data.get('safeguard_parent_id'),
        usage=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputUsage.from_dict(data.get('usage')) if data.get('usage') else None,
        token_charge_status=data.get('token_charge_status'),
        cost=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCost.from_dict(data.get('cost')) if data.get('cost') else None,
        billed_cost=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputBilledCost.from_dict(data.get('billed_cost')) if data.get('billed_cost') else None,
        cache=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputCache.from_dict(data.get('cache')) if data.get('cache') else None,
        guardrails=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        rulesets=[mapManagementInstanceAiGatewayInferenceLogsDeleteOutputRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        timing=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputTiming.from_dict(data.get('timing')) if data.get('timing') else None,
        request=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputRequest.from_dict(data.get('request')) if data.get('request') else None,
        has_content=data.get('has_content'),
        content=mapManagementInstanceAiGatewayInferenceLogsDeleteOutputContent.from_dict(data.get('content')) if data.get('content') else None,
        replay_body=data.get('replay_body'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayInferenceLogsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

