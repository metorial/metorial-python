from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayRulesetsDeleteOutputOwnerToken:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsDeleteOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsDeleteOutputOwner:
    scope: str
    token: Optional[AiGatewayRulesetsDeleteOutputOwnerToken] = None
    consumer: Optional[AiGatewayRulesetsDeleteOutputOwnerConsumer] = None
@dataclass
class AiGatewayRulesetsDeleteOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class AiGatewayRulesetsDeleteOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsDeleteOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsDeleteOutputConfigGuardrails:
    pii: Optional[AiGatewayRulesetsDeleteOutputConfigGuardrailsPii] = None
    secrets: Optional[AiGatewayRulesetsDeleteOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayRulesetsDeleteOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayRulesetsDeleteOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class AiGatewayRulesetsDeleteOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class AiGatewayRulesetsDeleteOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsDeleteOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsDeleteOutputConfigData:
    zdr: Optional[AiGatewayRulesetsDeleteOutputConfigDataZdr] = None
    content_logging: Optional[AiGatewayRulesetsDeleteOutputConfigDataContentLogging] = None
@dataclass
class AiGatewayRulesetsDeleteOutputConfig:
    guardrails: Optional[AiGatewayRulesetsDeleteOutputConfigGuardrails] = None
    response_cache: Optional[AiGatewayRulesetsDeleteOutputConfigResponseCache] = None
    prompt_caching: Optional[AiGatewayRulesetsDeleteOutputConfigPromptCaching] = None
    data: Optional[AiGatewayRulesetsDeleteOutputConfigData] = None
@dataclass
class AiGatewayRulesetsDeleteOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class AiGatewayRulesetsDeleteOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: AiGatewayRulesetsDeleteOutputOwner
    config: AiGatewayRulesetsDeleteOutputConfig
    model_access: AiGatewayRulesetsDeleteOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapAiGatewayRulesetsDeleteOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputOwnerToken:
        return AiGatewayRulesetsDeleteOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputOwnerConsumer:
        return AiGatewayRulesetsDeleteOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputOwner:
        return AiGatewayRulesetsDeleteOutputOwner(
        scope=data.get('scope'),
        token=mapAiGatewayRulesetsDeleteOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayRulesetsDeleteOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfigGuardrailsPii:
        return AiGatewayRulesetsDeleteOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfigGuardrailsSecrets:
        return AiGatewayRulesetsDeleteOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfigGuardrailsBlockedTerms:
        return AiGatewayRulesetsDeleteOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfigGuardrails:
        return AiGatewayRulesetsDeleteOutputConfigGuardrails(
        pii=mapAiGatewayRulesetsDeleteOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayRulesetsDeleteOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayRulesetsDeleteOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfigResponseCache:
        return AiGatewayRulesetsDeleteOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfigPromptCaching:
        return AiGatewayRulesetsDeleteOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfigDataZdr:
        return AiGatewayRulesetsDeleteOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfigDataContentLogging:
        return AiGatewayRulesetsDeleteOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfigData:
        return AiGatewayRulesetsDeleteOutputConfigData(
        zdr=mapAiGatewayRulesetsDeleteOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapAiGatewayRulesetsDeleteOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputConfig:
        return AiGatewayRulesetsDeleteOutputConfig(
        guardrails=mapAiGatewayRulesetsDeleteOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayRulesetsDeleteOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayRulesetsDeleteOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayRulesetsDeleteOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutputModelAccess:
        return AiGatewayRulesetsDeleteOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsDeleteOutput:
        return AiGatewayRulesetsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapAiGatewayRulesetsDeleteOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapAiGatewayRulesetsDeleteOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapAiGatewayRulesetsDeleteOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

