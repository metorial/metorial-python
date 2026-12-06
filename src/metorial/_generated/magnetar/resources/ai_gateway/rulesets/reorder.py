from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayRulesetsReorderOutputOwnerToken:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsReorderOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsReorderOutputOwner:
    scope: str
    token: Optional[AiGatewayRulesetsReorderOutputOwnerToken] = None
    consumer: Optional[AiGatewayRulesetsReorderOutputOwnerConsumer] = None
@dataclass
class AiGatewayRulesetsReorderOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class AiGatewayRulesetsReorderOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsReorderOutputConfigGuardrails:
    pii: Optional[AiGatewayRulesetsReorderOutputConfigGuardrailsPii] = None
    secrets: Optional[AiGatewayRulesetsReorderOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayRulesetsReorderOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class AiGatewayRulesetsReorderOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class AiGatewayRulesetsReorderOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsReorderOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsReorderOutputConfigData:
    zdr: Optional[AiGatewayRulesetsReorderOutputConfigDataZdr] = None
    content_logging: Optional[AiGatewayRulesetsReorderOutputConfigDataContentLogging] = None
@dataclass
class AiGatewayRulesetsReorderOutputConfig:
    guardrails: Optional[AiGatewayRulesetsReorderOutputConfigGuardrails] = None
    response_cache: Optional[AiGatewayRulesetsReorderOutputConfigResponseCache] = None
    prompt_caching: Optional[AiGatewayRulesetsReorderOutputConfigPromptCaching] = None
    data: Optional[AiGatewayRulesetsReorderOutputConfigData] = None
@dataclass
class AiGatewayRulesetsReorderOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class AiGatewayRulesetsReorderOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: AiGatewayRulesetsReorderOutputOwner
    config: AiGatewayRulesetsReorderOutputConfig
    model_access: AiGatewayRulesetsReorderOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapAiGatewayRulesetsReorderOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputOwnerToken:
        return AiGatewayRulesetsReorderOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputOwnerConsumer:
        return AiGatewayRulesetsReorderOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputOwner:
        return AiGatewayRulesetsReorderOutputOwner(
        scope=data.get('scope'),
        token=mapAiGatewayRulesetsReorderOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayRulesetsReorderOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfigGuardrailsPii:
        return AiGatewayRulesetsReorderOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfigGuardrailsSecrets:
        return AiGatewayRulesetsReorderOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms:
        return AiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfigGuardrails:
        return AiGatewayRulesetsReorderOutputConfigGuardrails(
        pii=mapAiGatewayRulesetsReorderOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfigResponseCache:
        return AiGatewayRulesetsReorderOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfigPromptCaching:
        return AiGatewayRulesetsReorderOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfigDataZdr:
        return AiGatewayRulesetsReorderOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfigDataContentLogging:
        return AiGatewayRulesetsReorderOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfigData:
        return AiGatewayRulesetsReorderOutputConfigData(
        zdr=mapAiGatewayRulesetsReorderOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapAiGatewayRulesetsReorderOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputConfig:
        return AiGatewayRulesetsReorderOutputConfig(
        guardrails=mapAiGatewayRulesetsReorderOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayRulesetsReorderOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayRulesetsReorderOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayRulesetsReorderOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutputModelAccess:
        return AiGatewayRulesetsReorderOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsReorderOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderOutput:
        return AiGatewayRulesetsReorderOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapAiGatewayRulesetsReorderOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapAiGatewayRulesetsReorderOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapAiGatewayRulesetsReorderOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayRulesetsReorderBody:
    before_ruleset_id: Optional[str] = None
    after_ruleset_id: Optional[str] = None


class mapAiGatewayRulesetsReorderBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsReorderBody:
        return AiGatewayRulesetsReorderBody(
        before_ruleset_id=data.get('before_ruleset_id'),
        after_ruleset_id=data.get('after_ruleset_id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsReorderBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

