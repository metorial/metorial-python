from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateOutputDialects:
    dialect: str
    path: str
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateOutput:
    object: str
    token: str
    expires_at: datetime
    inference_url: str
    dialects: List[DashboardInstanceAiGatewayPlaygroundSessionsCreateOutputDialects]
    created_at: datetime


class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateOutputDialects:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateOutputDialects:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateOutputDialects(
        dialect=data.get('dialect'),
        path=data.get('path')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateOutputDialects, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateOutput:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateOutput(
        object=data.get('object'),
        token=data.get('token'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        inference_url=data.get('inference_url'),
        dialects=[mapDashboardInstanceAiGatewayPlaygroundSessionsCreateOutputDialects.from_dict(item) for item in data.get('dialects', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext:
    prior_turns: Optional[float] = None
    max_chars: Optional[float] = None
    include_system: Optional[bool] = None
    include_tool_names: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision:
    model: str
    connection_id: Optional[str] = None
    timeout_ms: Optional[float] = None
    on_error: Optional[str] = None
    context: Optional[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels:
    model: str
    weight: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides:
    reasoning_effort: Optional[str] = None
    max_output_tokens: Optional[float] = None
    temperature: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules:
    id: str
    when: str
    models: List[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels]
    description: Optional[str] = None
    overrides: Optional[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels:
    model: str
    weight: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides:
    reasoning_effort: Optional[str] = None
    max_output_tokens: Optional[float] = None
    temperature: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault:
    models: List[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels]
    overrides: Optional[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness:
    metadata_key: str
    ttl_seconds: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition:
    rules: List[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules]
    default: DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault
    decision: Optional[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision] = None
    signals: Optional[Dict[str, Dict[str, Any]]] = None
    stickiness: Optional[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness] = None
@dataclass
class DashboardInstanceAiGatewayPlaygroundSessionsCreateBody:
    virtual_model_id: Optional[str] = None
    version_id: Optional[str] = None
    draft_definition: Optional[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition] = None
    forced_signals: Optional[Dict[str, Dict[str, Any]]] = None
    metadata: Optional[Dict[str, str]] = None


class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext(
        prior_turns=data.get('prior_turns'),
        max_chars=data.get('max_chars'),
        include_system=data.get('include_system'),
        include_tool_names=data.get('include_tool_names')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision(
        model=data.get('model'),
        connection_id=data.get('connection_id'),
        timeout_ms=data.get('timeout_ms'),
        on_error=data.get('on_error'),
        context=mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext.from_dict(data.get('context')) if data.get('context') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels(
        model=data.get('model'),
        weight=data.get('weight')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides(
        reasoning_effort=data.get('reasoning_effort'),
        max_output_tokens=data.get('max_output_tokens'),
        temperature=data.get('temperature')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules(
        id=data.get('id'),
        description=data.get('description'),
        when=data.get('when'),
        models=[mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels.from_dict(item) for item in data.get('models', []) if item],
        overrides=mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides.from_dict(data.get('overrides')) if data.get('overrides') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels(
        model=data.get('model'),
        weight=data.get('weight')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides(
        reasoning_effort=data.get('reasoning_effort'),
        max_output_tokens=data.get('max_output_tokens'),
        temperature=data.get('temperature')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault(
        models=[mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels.from_dict(item) for item in data.get('models', []) if item],
        overrides=mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides.from_dict(data.get('overrides')) if data.get('overrides') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness(
        metadata_key=data.get('metadata_key'),
        ttl_seconds=data.get('ttl_seconds')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition(
        decision=mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision.from_dict(data.get('decision')) if data.get('decision') else None,
        signals=data.get('signals'),
        rules=[mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules.from_dict(item) for item in data.get('rules', []) if item],
        default=mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault.from_dict(data.get('default')) if data.get('default') else None,
        stickiness=mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness.from_dict(data.get('stickiness')) if data.get('stickiness') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayPlaygroundSessionsCreateBody:
        return DashboardInstanceAiGatewayPlaygroundSessionsCreateBody(
        virtual_model_id=data.get('virtual_model_id'),
        version_id=data.get('version_id'),
        draft_definition=mapDashboardInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition.from_dict(data.get('draft_definition')) if data.get('draft_definition') else None,
        forced_signals=data.get('forced_signals'),
        metadata=data.get('metadata')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayPlaygroundSessionsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

