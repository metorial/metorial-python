from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayRulesetsListOutputItemsOwnerToken:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsListOutputItemsOwnerConsumer:
    id: str
    name: str
@dataclass
class AiGatewayRulesetsListOutputItemsOwner:
    scope: str
    token: Optional[AiGatewayRulesetsListOutputItemsOwnerToken] = None
    consumer: Optional[AiGatewayRulesetsListOutputItemsOwnerConsumer] = None
@dataclass
class AiGatewayRulesetsListOutputItemsConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class AiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class AiGatewayRulesetsListOutputItemsConfigGuardrails:
    pii: Optional[AiGatewayRulesetsListOutputItemsConfigGuardrailsPii] = None
    secrets: Optional[AiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayRulesetsListOutputItemsConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class AiGatewayRulesetsListOutputItemsConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class AiGatewayRulesetsListOutputItemsConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsListOutputItemsConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class AiGatewayRulesetsListOutputItemsConfigData:
    zdr: Optional[AiGatewayRulesetsListOutputItemsConfigDataZdr] = None
    content_logging: Optional[AiGatewayRulesetsListOutputItemsConfigDataContentLogging] = None
@dataclass
class AiGatewayRulesetsListOutputItemsConfig:
    guardrails: Optional[AiGatewayRulesetsListOutputItemsConfigGuardrails] = None
    response_cache: Optional[AiGatewayRulesetsListOutputItemsConfigResponseCache] = None
    prompt_caching: Optional[AiGatewayRulesetsListOutputItemsConfigPromptCaching] = None
    data: Optional[AiGatewayRulesetsListOutputItemsConfigData] = None
@dataclass
class AiGatewayRulesetsListOutputItemsModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class AiGatewayRulesetsListOutputItems:
    object: str
    id: str
    kind: str
    priority: float
    owner: AiGatewayRulesetsListOutputItemsOwner
    config: AiGatewayRulesetsListOutputItemsConfig
    model_access: AiGatewayRulesetsListOutputItemsModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class AiGatewayRulesetsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class AiGatewayRulesetsListOutput:
    object: str
    items: List[AiGatewayRulesetsListOutputItems]
    pagination: AiGatewayRulesetsListOutputPagination


class mapAiGatewayRulesetsListOutputItemsOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsOwnerToken:
        return AiGatewayRulesetsListOutputItemsOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsOwnerConsumer:
        return AiGatewayRulesetsListOutputItemsOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsOwner:
        return AiGatewayRulesetsListOutputItemsOwner(
        scope=data.get('scope'),
        token=mapAiGatewayRulesetsListOutputItemsOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapAiGatewayRulesetsListOutputItemsOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfigGuardrailsPii:
        return AiGatewayRulesetsListOutputItemsConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets:
        return AiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms:
        return AiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfigGuardrails:
        return AiGatewayRulesetsListOutputItemsConfigGuardrails(
        pii=mapAiGatewayRulesetsListOutputItemsConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfigResponseCache:
        return AiGatewayRulesetsListOutputItemsConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfigPromptCaching:
        return AiGatewayRulesetsListOutputItemsConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfigDataZdr:
        return AiGatewayRulesetsListOutputItemsConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfigDataContentLogging:
        return AiGatewayRulesetsListOutputItemsConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfigData:
        return AiGatewayRulesetsListOutputItemsConfigData(
        zdr=mapAiGatewayRulesetsListOutputItemsConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapAiGatewayRulesetsListOutputItemsConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsConfig:
        return AiGatewayRulesetsListOutputItemsConfig(
        guardrails=mapAiGatewayRulesetsListOutputItemsConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayRulesetsListOutputItemsConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayRulesetsListOutputItemsConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayRulesetsListOutputItemsConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItemsModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItemsModelAccess:
        return AiGatewayRulesetsListOutputItemsModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItemsModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputItems:
        return AiGatewayRulesetsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapAiGatewayRulesetsListOutputItemsOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapAiGatewayRulesetsListOutputItemsConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapAiGatewayRulesetsListOutputItemsModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutputPagination:
        return AiGatewayRulesetsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayRulesetsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListOutput:
        return AiGatewayRulesetsListOutput(
        object=data.get('object'),
        items=[mapAiGatewayRulesetsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapAiGatewayRulesetsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayRulesetsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    id: Optional[Union[str, List[str]]] = None
    search: Optional[str] = None


class mapAiGatewayRulesetsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayRulesetsListQuery:
        return AiGatewayRulesetsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        id=data.get('id'),
        search=data.get('search')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayRulesetsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

