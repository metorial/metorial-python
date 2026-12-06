from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCustomRulesUpdateOutputOwnerToken:
    id: str
    name: str
@dataclass
class AiGatewayCustomRulesUpdateOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class AiGatewayCustomRulesUpdateOutputOwner:
    scope: str
    token: Optional[AiGatewayCustomRulesUpdateOutputOwnerToken] = None
    consumer: Optional[AiGatewayCustomRulesUpdateOutputOwnerConsumer] = None
@dataclass
class AiGatewayCustomRulesUpdateOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class AiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayCustomRulesUpdateOutputConfigGuardrails:
    pii: Optional[AiGatewayCustomRulesUpdateOutputConfigGuardrailsPii] = None
    secrets: Optional[AiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayCustomRulesUpdateOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class AiGatewayCustomRulesUpdateOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class AiGatewayCustomRulesUpdateOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class AiGatewayCustomRulesUpdateOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class AiGatewayCustomRulesUpdateOutputConfigData:
    zdr: Optional[AiGatewayCustomRulesUpdateOutputConfigDataZdr] = None
    content_logging: Optional[AiGatewayCustomRulesUpdateOutputConfigDataContentLogging] = None
@dataclass
class AiGatewayCustomRulesUpdateOutputConfig:
    guardrails: Optional[AiGatewayCustomRulesUpdateOutputConfigGuardrails] = None
    response_cache: Optional[AiGatewayCustomRulesUpdateOutputConfigResponseCache] = None
    prompt_caching: Optional[AiGatewayCustomRulesUpdateOutputConfigPromptCaching] = None
    data: Optional[AiGatewayCustomRulesUpdateOutputConfigData] = None
@dataclass
class AiGatewayCustomRulesUpdateOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class AiGatewayCustomRulesUpdateOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: AiGatewayCustomRulesUpdateOutputOwner
    config: AiGatewayCustomRulesUpdateOutputConfig
    model_access: AiGatewayCustomRulesUpdateOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapAiGatewayCustomRulesUpdateOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputOwnerToken:
        return AiGatewayCustomRulesUpdateOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputOwnerConsumer:
        return AiGatewayCustomRulesUpdateOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputOwner:
        return AiGatewayCustomRulesUpdateOutputOwner(
        scope=data.get('scope'),
        token=mapAiGatewayCustomRulesUpdateOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayCustomRulesUpdateOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfigGuardrailsPii:
        return AiGatewayCustomRulesUpdateOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets:
        return AiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms:
        return AiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfigGuardrails:
        return AiGatewayCustomRulesUpdateOutputConfigGuardrails(
        pii=mapAiGatewayCustomRulesUpdateOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfigResponseCache:
        return AiGatewayCustomRulesUpdateOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfigPromptCaching:
        return AiGatewayCustomRulesUpdateOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfigDataZdr:
        return AiGatewayCustomRulesUpdateOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfigDataContentLogging:
        return AiGatewayCustomRulesUpdateOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfigData:
        return AiGatewayCustomRulesUpdateOutputConfigData(
        zdr=mapAiGatewayCustomRulesUpdateOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapAiGatewayCustomRulesUpdateOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputConfig:
        return AiGatewayCustomRulesUpdateOutputConfig(
        guardrails=mapAiGatewayCustomRulesUpdateOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayCustomRulesUpdateOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayCustomRulesUpdateOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayCustomRulesUpdateOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutputModelAccess:
        return AiGatewayCustomRulesUpdateOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateOutput:
        return AiGatewayCustomRulesUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapAiGatewayCustomRulesUpdateOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapAiGatewayCustomRulesUpdateOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapAiGatewayCustomRulesUpdateOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayCustomRulesUpdateBodyConfigGuardrailsPii:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    terms: Optional[List[str]] = None
    include_inherited: Optional[bool] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayCustomRulesUpdateBodyConfigGuardrails:
    pii: Optional[AiGatewayCustomRulesUpdateBodyConfigGuardrailsPii] = None
    secrets: Optional[AiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayCustomRulesUpdateBodyConfigResponseCache:
    enabled: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayCustomRulesUpdateBodyConfigPromptCaching:
    mode: str
    affinity: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class AiGatewayCustomRulesUpdateBodyConfigDataZdr:
    required: bool
    enforced: Optional[bool] = None
@dataclass
class AiGatewayCustomRulesUpdateBodyConfigDataContentLogging:
    enabled: bool
    enforced: Optional[bool] = None
@dataclass
class AiGatewayCustomRulesUpdateBodyConfigData:
    zdr: Optional[AiGatewayCustomRulesUpdateBodyConfigDataZdr] = None
    content_logging: Optional[AiGatewayCustomRulesUpdateBodyConfigDataContentLogging] = None
@dataclass
class AiGatewayCustomRulesUpdateBodyConfig:
    guardrails: Optional[AiGatewayCustomRulesUpdateBodyConfigGuardrails] = None
    response_cache: Optional[AiGatewayCustomRulesUpdateBodyConfigResponseCache] = None
    prompt_caching: Optional[AiGatewayCustomRulesUpdateBodyConfigPromptCaching] = None
    data: Optional[AiGatewayCustomRulesUpdateBodyConfigData] = None
@dataclass
class AiGatewayCustomRulesUpdateBody:
    scope: str
    config: AiGatewayCustomRulesUpdateBodyConfig
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None


class mapAiGatewayCustomRulesUpdateBodyConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfigGuardrailsPii:
        return AiGatewayCustomRulesUpdateBodyConfigGuardrailsPii(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', []),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets:
        return AiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms:
        return AiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBodyConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfigGuardrails:
        return AiGatewayCustomRulesUpdateBodyConfigGuardrails(
        pii=mapAiGatewayCustomRulesUpdateBodyConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBodyConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfigResponseCache:
        return AiGatewayCustomRulesUpdateBodyConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBodyConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfigPromptCaching:
        return AiGatewayCustomRulesUpdateBodyConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBodyConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfigDataZdr:
        return AiGatewayCustomRulesUpdateBodyConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBodyConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfigDataContentLogging:
        return AiGatewayCustomRulesUpdateBodyConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBodyConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfigData:
        return AiGatewayCustomRulesUpdateBodyConfigData(
        zdr=mapAiGatewayCustomRulesUpdateBodyConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapAiGatewayCustomRulesUpdateBodyConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBodyConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBodyConfig:
        return AiGatewayCustomRulesUpdateBodyConfig(
        guardrails=mapAiGatewayCustomRulesUpdateBodyConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayCustomRulesUpdateBodyConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayCustomRulesUpdateBodyConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayCustomRulesUpdateBodyConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBodyConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesUpdateBody:
        return AiGatewayCustomRulesUpdateBody(
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        config=mapAiGatewayCustomRulesUpdateBodyConfig.from_dict(data.get('config')) if data.get('config') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

