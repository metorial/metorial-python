from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayRulesetsGetOutputOwnerToken:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsGetOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsGetOutputOwner:
    scope: str
    token: Optional[AiGatewayRulesetsGetOutputOwnerToken] = None
    consumer: Optional[AiGatewayRulesetsGetOutputOwnerConsumer] = None
@dataclass
class AiGatewayRulesetsGetOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class AiGatewayRulesetsGetOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsGetOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsGetOutputConfigGuardrails:
    pii: Optional[AiGatewayRulesetsGetOutputConfigGuardrailsPii] = None
    secrets: Optional[AiGatewayRulesetsGetOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayRulesetsGetOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayRulesetsGetOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class AiGatewayRulesetsGetOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class AiGatewayRulesetsGetOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsGetOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsGetOutputConfigData:
    zdr: Optional[AiGatewayRulesetsGetOutputConfigDataZdr] = None
    content_logging: Optional[AiGatewayRulesetsGetOutputConfigDataContentLogging] = None
@dataclass
class AiGatewayRulesetsGetOutputConfig:
    guardrails: Optional[AiGatewayRulesetsGetOutputConfigGuardrails] = None
    response_cache: Optional[AiGatewayRulesetsGetOutputConfigResponseCache] = None
    prompt_caching: Optional[AiGatewayRulesetsGetOutputConfigPromptCaching] = None
    data: Optional[AiGatewayRulesetsGetOutputConfigData] = None
@dataclass
class AiGatewayRulesetsGetOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class AiGatewayRulesetsGetOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: AiGatewayRulesetsGetOutputOwner
    config: AiGatewayRulesetsGetOutputConfig
    model_access: AiGatewayRulesetsGetOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapAiGatewayRulesetsGetOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputOwnerToken:
        return AiGatewayRulesetsGetOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputOwnerConsumer:
        return AiGatewayRulesetsGetOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputOwner:
        return AiGatewayRulesetsGetOutputOwner(
        scope=data.get('scope'),
        token=mapAiGatewayRulesetsGetOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayRulesetsGetOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfigGuardrailsPii:
        return AiGatewayRulesetsGetOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfigGuardrailsSecrets:
        return AiGatewayRulesetsGetOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfigGuardrailsBlockedTerms:
        return AiGatewayRulesetsGetOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfigGuardrails:
        return AiGatewayRulesetsGetOutputConfigGuardrails(
        pii=mapAiGatewayRulesetsGetOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayRulesetsGetOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayRulesetsGetOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfigResponseCache:
        return AiGatewayRulesetsGetOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfigPromptCaching:
        return AiGatewayRulesetsGetOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfigDataZdr:
        return AiGatewayRulesetsGetOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfigDataContentLogging:
        return AiGatewayRulesetsGetOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfigData:
        return AiGatewayRulesetsGetOutputConfigData(
        zdr=mapAiGatewayRulesetsGetOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapAiGatewayRulesetsGetOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputConfig:
        return AiGatewayRulesetsGetOutputConfig(
        guardrails=mapAiGatewayRulesetsGetOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayRulesetsGetOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayRulesetsGetOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayRulesetsGetOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutputModelAccess:
        return AiGatewayRulesetsGetOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsGetOutput:
        return AiGatewayRulesetsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapAiGatewayRulesetsGetOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapAiGatewayRulesetsGetOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapAiGatewayRulesetsGetOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

