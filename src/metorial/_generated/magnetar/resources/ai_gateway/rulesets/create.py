from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayRulesetsCreateOutputOwnerToken:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsCreateOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsCreateOutputOwner:
    scope: str
    token: Optional[AiGatewayRulesetsCreateOutputOwnerToken] = None
    consumer: Optional[AiGatewayRulesetsCreateOutputOwnerConsumer] = None
@dataclass
class AiGatewayRulesetsCreateOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class AiGatewayRulesetsCreateOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsCreateOutputConfigGuardrails:
    pii: Optional[AiGatewayRulesetsCreateOutputConfigGuardrailsPii] = None
    secrets: Optional[AiGatewayRulesetsCreateOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayRulesetsCreateOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class AiGatewayRulesetsCreateOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class AiGatewayRulesetsCreateOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsCreateOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsCreateOutputConfigData:
    zdr: Optional[AiGatewayRulesetsCreateOutputConfigDataZdr] = None
    content_logging: Optional[AiGatewayRulesetsCreateOutputConfigDataContentLogging] = None
@dataclass
class AiGatewayRulesetsCreateOutputConfig:
    guardrails: Optional[AiGatewayRulesetsCreateOutputConfigGuardrails] = None
    response_cache: Optional[AiGatewayRulesetsCreateOutputConfigResponseCache] = None
    prompt_caching: Optional[AiGatewayRulesetsCreateOutputConfigPromptCaching] = None
    data: Optional[AiGatewayRulesetsCreateOutputConfigData] = None
@dataclass
class AiGatewayRulesetsCreateOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class AiGatewayRulesetsCreateOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: AiGatewayRulesetsCreateOutputOwner
    config: AiGatewayRulesetsCreateOutputConfig
    model_access: AiGatewayRulesetsCreateOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapAiGatewayRulesetsCreateOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputOwnerToken:
        return AiGatewayRulesetsCreateOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputOwnerConsumer:
        return AiGatewayRulesetsCreateOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputOwner:
        return AiGatewayRulesetsCreateOutputOwner(
        scope=data.get('scope'),
        token=mapAiGatewayRulesetsCreateOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayRulesetsCreateOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfigGuardrailsPii:
        return AiGatewayRulesetsCreateOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfigGuardrailsSecrets:
        return AiGatewayRulesetsCreateOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms:
        return AiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfigGuardrails:
        return AiGatewayRulesetsCreateOutputConfigGuardrails(
        pii=mapAiGatewayRulesetsCreateOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfigResponseCache:
        return AiGatewayRulesetsCreateOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfigPromptCaching:
        return AiGatewayRulesetsCreateOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfigDataZdr:
        return AiGatewayRulesetsCreateOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfigDataContentLogging:
        return AiGatewayRulesetsCreateOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfigData:
        return AiGatewayRulesetsCreateOutputConfigData(
        zdr=mapAiGatewayRulesetsCreateOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapAiGatewayRulesetsCreateOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputConfig:
        return AiGatewayRulesetsCreateOutputConfig(
        guardrails=mapAiGatewayRulesetsCreateOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayRulesetsCreateOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayRulesetsCreateOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayRulesetsCreateOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutputModelAccess:
        return AiGatewayRulesetsCreateOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateOutput:
        return AiGatewayRulesetsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapAiGatewayRulesetsCreateOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapAiGatewayRulesetsCreateOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapAiGatewayRulesetsCreateOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayRulesetsCreateBodyConfigGuardrailsPii:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayRulesetsCreateBodyConfigGuardrailsSecrets:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    terms: Optional[List[str]] = None
    include_inherited: Optional[bool] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayRulesetsCreateBodyConfigGuardrails:
    pii: Optional[AiGatewayRulesetsCreateBodyConfigGuardrailsPii] = None
    secrets: Optional[AiGatewayRulesetsCreateBodyConfigGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayRulesetsCreateBodyConfigResponseCache:
    enabled: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayRulesetsCreateBodyConfigPromptCaching:
    mode: str
    affinity: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayRulesetsCreateBodyConfigDataZdr:
    required: bool
    enforced: Optional[bool] = None
@dataclass
class AiGatewayRulesetsCreateBodyConfigDataContentLogging:
    enabled: bool
    enforced: Optional[bool] = None
@dataclass
class AiGatewayRulesetsCreateBodyConfigData:
    zdr: Optional[AiGatewayRulesetsCreateBodyConfigDataZdr] = None
    content_logging: Optional[AiGatewayRulesetsCreateBodyConfigDataContentLogging] = None
@dataclass
class AiGatewayRulesetsCreateBodyConfig:
    guardrails: Optional[AiGatewayRulesetsCreateBodyConfigGuardrails] = None
    response_cache: Optional[AiGatewayRulesetsCreateBodyConfigResponseCache] = None
    prompt_caching: Optional[AiGatewayRulesetsCreateBodyConfigPromptCaching] = None
    data: Optional[AiGatewayRulesetsCreateBodyConfigData] = None
@dataclass
class AiGatewayRulesetsCreateBody:
    name: str
    description: Optional[str] = None
    config: Optional[AiGatewayRulesetsCreateBodyConfig] = None


class mapAiGatewayRulesetsCreateBodyConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfigGuardrailsPii:
        return AiGatewayRulesetsCreateBodyConfigGuardrailsPii(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', []),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfigGuardrailsSecrets:
        return AiGatewayRulesetsCreateBodyConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms:
        return AiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBodyConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfigGuardrails:
        return AiGatewayRulesetsCreateBodyConfigGuardrails(
        pii=mapAiGatewayRulesetsCreateBodyConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBodyConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfigResponseCache:
        return AiGatewayRulesetsCreateBodyConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBodyConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfigPromptCaching:
        return AiGatewayRulesetsCreateBodyConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBodyConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfigDataZdr:
        return AiGatewayRulesetsCreateBodyConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBodyConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfigDataContentLogging:
        return AiGatewayRulesetsCreateBodyConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBodyConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfigData:
        return AiGatewayRulesetsCreateBodyConfigData(
        zdr=mapAiGatewayRulesetsCreateBodyConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapAiGatewayRulesetsCreateBodyConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBodyConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBodyConfig:
        return AiGatewayRulesetsCreateBodyConfig(
        guardrails=mapAiGatewayRulesetsCreateBodyConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayRulesetsCreateBodyConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayRulesetsCreateBodyConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayRulesetsCreateBodyConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBodyConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsCreateBody:
        return AiGatewayRulesetsCreateBody(
        name=data.get('name'),
        description=data.get('description'),
        config=mapAiGatewayRulesetsCreateBodyConfig.from_dict(data.get('config')) if data.get('config') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

