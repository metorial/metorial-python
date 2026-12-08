from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateOutputDialects:
    dialect: str
    path: str
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateOutput:
    object: str
    token: str
    expires_at: datetime
    inference_url: str
    dialects: List[ManagementInstanceAiGatewayPlaygroundSessionsCreateOutputDialects]
    created_at: datetime


class mapManagementInstanceAiGatewayPlaygroundSessionsCreateOutputDialects:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateOutputDialects:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateOutputDialects(
        dialect=data.get('dialect'),
        path=data.get('path')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateOutputDialects, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateOutput:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateOutput(
        object=data.get('object'),
        token=data.get('token'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        inference_url=data.get('inference_url'),
        dialects=[mapManagementInstanceAiGatewayPlaygroundSessionsCreateOutputDialects.from_dict(item) for item in data.get('dialects', []) if item],
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext:
    prior_turns: Optional[float] = None
    max_chars: Optional[float] = None
    include_system: Optional[bool] = None
    include_tool_names: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision:
    model: str
    connection_id: Optional[str] = None
    timeout_ms: Optional[float] = None
    on_error: Optional[str] = None
    context: Optional[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels:
    model: str
    weight: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides:
    reasoning_effort: Optional[str] = None
    max_output_tokens: Optional[float] = None
    temperature: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules:
    id: str
    when: str
    models: List[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels]
    description: Optional[str] = None
    overrides: Optional[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels:
    model: str
    weight: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides:
    reasoning_effort: Optional[str] = None
    max_output_tokens: Optional[float] = None
    temperature: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault:
    models: List[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels]
    overrides: Optional[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness:
    metadata_key: str
    ttl_seconds: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition:
    rules: List[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules]
    default: ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault
    decision: Optional[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision] = None
    signals: Optional[Dict[str, Dict[str, Any]]] = None
    stickiness: Optional[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness] = None
@dataclass
class ManagementInstanceAiGatewayPlaygroundSessionsCreateBody:
    virtual_model_id: Optional[str] = None
    version_id: Optional[str] = None
    draft_definition: Optional[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition] = None
    forced_signals: Optional[Dict[str, Dict[str, Any]]] = None
    metadata: Optional[Dict[str, str]] = None


class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext(
        prior_turns=data.get('prior_turns'),
        max_chars=data.get('max_chars'),
        include_system=data.get('include_system'),
        include_tool_names=data.get('include_tool_names')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision(
        model=data.get('model'),
        connection_id=data.get('connection_id'),
        timeout_ms=data.get('timeout_ms'),
        on_error=data.get('on_error'),
        context=mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecisionContext.from_dict(data.get('context')) if data.get('context') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels(
        model=data.get('model'),
        weight=data.get('weight')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides(
        reasoning_effort=data.get('reasoning_effort'),
        max_output_tokens=data.get('max_output_tokens'),
        temperature=data.get('temperature')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules(
        id=data.get('id'),
        description=data.get('description'),
        when=data.get('when'),
        models=[mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesModels.from_dict(item) for item in data.get('models', []) if item],
        overrides=mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRulesOverrides.from_dict(data.get('overrides')) if data.get('overrides') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels(
        model=data.get('model'),
        weight=data.get('weight')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides(
        reasoning_effort=data.get('reasoning_effort'),
        max_output_tokens=data.get('max_output_tokens'),
        temperature=data.get('temperature')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault(
        models=[mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultModels.from_dict(item) for item in data.get('models', []) if item],
        overrides=mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefaultOverrides.from_dict(data.get('overrides')) if data.get('overrides') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness(
        metadata_key=data.get('metadata_key'),
        ttl_seconds=data.get('ttl_seconds')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition(
        decision=mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDecision.from_dict(data.get('decision')) if data.get('decision') else None,
        signals=data.get('signals'),
        rules=[mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionRules.from_dict(item) for item in data.get('rules', []) if item],
        default=mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionDefault.from_dict(data.get('default')) if data.get('default') else None,
        stickiness=mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinitionStickiness.from_dict(data.get('stickiness')) if data.get('stickiness') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayPlaygroundSessionsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayPlaygroundSessionsCreateBody:
        return ManagementInstanceAiGatewayPlaygroundSessionsCreateBody(
        virtual_model_id=data.get('virtual_model_id'),
        version_id=data.get('version_id'),
        draft_definition=mapManagementInstanceAiGatewayPlaygroundSessionsCreateBodyDraftDefinition.from_dict(data.get('draft_definition')) if data.get('draft_definition') else None,
        forced_signals=data.get('forced_signals'),
        metadata=data.get('metadata')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayPlaygroundSessionsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

