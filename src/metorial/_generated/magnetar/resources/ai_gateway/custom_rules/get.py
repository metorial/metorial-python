from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCustomRulesGetOutputItemsOwnerToken:
    id: str
    name: str
@dataclass
class AiGatewayCustomRulesGetOutputItemsOwnerConsumer:
    id: str
    name: str
@dataclass
class AiGatewayCustomRulesGetOutputItemsOwner:
    scope: str
    token: Optional[AiGatewayCustomRulesGetOutputItemsOwnerToken] = None
    consumer: Optional[AiGatewayCustomRulesGetOutputItemsOwnerConsumer] = None
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfigGuardrails:
    pii: Optional[AiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii] = None
    secrets: Optional[AiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfigData:
    zdr: Optional[AiGatewayCustomRulesGetOutputItemsConfigDataZdr] = None
    content_logging: Optional[AiGatewayCustomRulesGetOutputItemsConfigDataContentLogging] = None
@dataclass
class AiGatewayCustomRulesGetOutputItemsConfig:
    guardrails: Optional[AiGatewayCustomRulesGetOutputItemsConfigGuardrails] = None
    response_cache: Optional[AiGatewayCustomRulesGetOutputItemsConfigResponseCache] = None
    prompt_caching: Optional[AiGatewayCustomRulesGetOutputItemsConfigPromptCaching] = None
    data: Optional[AiGatewayCustomRulesGetOutputItemsConfigData] = None
@dataclass
class AiGatewayCustomRulesGetOutputItemsModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class AiGatewayCustomRulesGetOutputItems:
    object: str
    id: str
    kind: str
    priority: float
    owner: AiGatewayCustomRulesGetOutputItemsOwner
    config: AiGatewayCustomRulesGetOutputItemsConfig
    model_access: AiGatewayCustomRulesGetOutputItemsModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class AiGatewayCustomRulesGetOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayCustomRulesGetOutput:
    object: str
    items: List[AiGatewayCustomRulesGetOutputItems]
    pagination: AiGatewayCustomRulesGetOutputPagination


class mapAiGatewayCustomRulesGetOutputItemsOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsOwnerToken:
        return AiGatewayCustomRulesGetOutputItemsOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsOwnerConsumer:
        return AiGatewayCustomRulesGetOutputItemsOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsOwner:
        return AiGatewayCustomRulesGetOutputItemsOwner(
        scope=data.get('scope'),
        token=mapAiGatewayCustomRulesGetOutputItemsOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayCustomRulesGetOutputItemsOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii:
        return AiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets:
        return AiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms:
        return AiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfigGuardrails:
        return AiGatewayCustomRulesGetOutputItemsConfigGuardrails(
        pii=mapAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfigResponseCache:
        return AiGatewayCustomRulesGetOutputItemsConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfigPromptCaching:
        return AiGatewayCustomRulesGetOutputItemsConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfigDataZdr:
        return AiGatewayCustomRulesGetOutputItemsConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfigDataContentLogging:
        return AiGatewayCustomRulesGetOutputItemsConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfigData:
        return AiGatewayCustomRulesGetOutputItemsConfigData(
        zdr=mapAiGatewayCustomRulesGetOutputItemsConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsConfig:
        return AiGatewayCustomRulesGetOutputItemsConfig(
        guardrails=mapAiGatewayCustomRulesGetOutputItemsConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayCustomRulesGetOutputItemsConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayCustomRulesGetOutputItemsConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayCustomRulesGetOutputItemsConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItemsModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItemsModelAccess:
        return AiGatewayCustomRulesGetOutputItemsModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItemsModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputItems:
        return AiGatewayCustomRulesGetOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapAiGatewayCustomRulesGetOutputItemsOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapAiGatewayCustomRulesGetOutputItemsConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapAiGatewayCustomRulesGetOutputItemsModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutputPagination:
        return AiGatewayCustomRulesGetOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomRulesGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetOutput:
        return AiGatewayCustomRulesGetOutput(
        object=data.get('object'),
        items=[mapAiGatewayCustomRulesGetOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayCustomRulesGetOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayCustomRulesGetQuery:
    scope: str
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None


class mapAiGatewayCustomRulesGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomRulesGetQuery:
        return AiGatewayCustomRulesGetQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomRulesGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

