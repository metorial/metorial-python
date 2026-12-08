from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayPlaygroundSessionsCreateOutputDialects:
    dialect: str
    path: str
@dataclass
class AiGatewayPlaygroundSessionsCreateOutput:
    object: str
    token: str
    expires_at: datetime
    inference_url: str
    dialects: List[AiGatewayPlaygroundSessionsCreateOutputDialects]
    created_at: datetime


class mapAiGatewayPlaygroundSessionsCreateOutputDialects:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateOutputDialects:
        return AiGatewayPlaygroundSessionsCreateOutputDialects(
        dialect=data.get('dialect'),
        path=data.get('path')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateOutputDialects, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateOutput:
        return AiGatewayPlaygroundSessionsCreateOutput(
        object=data.get('object'),
        token=data.get('token'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        inference_url=data.get('inference_url'),
        dialects=[mapAiGatewayPlaygroundSessionsCreateOutputDialects.from_dict(item) for item in data.get('dialects', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext:
    prior_turns: Optional[float] = None
    max_chars: Optional[float] = None
    include_system: Optional[bool] = None
    include_tool_names: Optional[bool] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision:
    model: str
    connection_id: Optional[str] = None
    timeout_ms: Optional[float] = None
    on_error: Optional[str] = None
    context: Optional[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels:
    model: str
    weight: Optional[float] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides:
    reasoning_effort: Optional[str] = None
    max_output_tokens: Optional[float] = None
    temperature: Optional[float] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules:
    id: str
    when: str
    models: List[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels]
    description: Optional[str] = None
    overrides: Optional[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels:
    model: str
    weight: Optional[float] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides:
    reasoning_effort: Optional[str] = None
    max_output_tokens: Optional[float] = None
    temperature: Optional[float] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault:
    models: List[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels]
    overrides: Optional[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness:
    metadata_key: str
    ttl_seconds: Optional[float] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBodyDraftDefinition:
    rules: List[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules]
    default: AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault
    decision: Optional[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision] = None
    signals: Optional[Dict[str, Dict[str, Any]]] = None
    stickiness: Optional[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness] = None
@dataclass
class AiGatewayPlaygroundSessionsCreateBody:
    virtual_model_id: Optional[str] = None
    version_id: Optional[str] = None
    draft_definition: Optional[AiGatewayPlaygroundSessionsCreateBodyDraftDefinition] = None
    forced_signals: Optional[Dict[str, Dict[str, Any]]] = None
    metadata: Optional[Dict[str, str]] = None


class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext(
        prior_turns=data.get('prior_turns'),
        max_chars=data.get('max_chars'),
        include_system=data.get('include_system'),
        include_tool_names=data.get('include_tool_names')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision(
        model=data.get('model'),
        connection_id=data.get('connection_id'),
        timeout_ms=data.get('timeout_ms'),
        on_error=data.get('on_error'),
        context=mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext.from_dict(data.get('context')) if data.get('context') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels(
        model=data.get('model'),
        weight=data.get('weight')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides(
        reasoning_effort=data.get('reasoning_effort'),
        max_output_tokens=data.get('max_output_tokens'),
        temperature=data.get('temperature')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules(
        id=data.get('id'),
        description=data.get('description'),
        when=data.get('when'),
        models=[mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels.from_dict(item) for item in data.get('models', []) if item],
        overrides=mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides.from_dict(data.get('overrides')) if data.get('overrides') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels(
        model=data.get('model'),
        weight=data.get('weight')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides(
        reasoning_effort=data.get('reasoning_effort'),
        max_output_tokens=data.get('max_output_tokens'),
        temperature=data.get('temperature')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault(
        models=[mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels.from_dict(item) for item in data.get('models', []) if item],
        overrides=mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides.from_dict(data.get('overrides')) if data.get('overrides') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness(
        metadata_key=data.get('metadata_key'),
        ttl_seconds=data.get('ttl_seconds')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinition:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBodyDraftDefinition:
        return AiGatewayPlaygroundSessionsCreateBodyDraftDefinition(
        decision=mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision.from_dict(data.get('decision')) if data.get('decision') else None,
        signals=data.get('signals'),
        rules=[mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules.from_dict(item) for item in data.get('rules', []) if item],
        default=mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault.from_dict(data.get('default')) if data.get('default') else None,
        stickiness=mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness.from_dict(data.get('stickiness')) if data.get('stickiness') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBodyDraftDefinition, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayPlaygroundSessionsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayPlaygroundSessionsCreateBody:
        return AiGatewayPlaygroundSessionsCreateBody(
        virtual_model_id=data.get('virtual_model_id'),
        version_id=data.get('version_id'),
        draft_definition=mapAiGatewayPlaygroundSessionsCreateBodyDraftDefinition.from_dict(data.get('draft_definition')) if data.get('draft_definition') else None,
        forced_signals=data.get('forced_signals'),
        metadata=data.get('metadata')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayPlaygroundSessionsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

