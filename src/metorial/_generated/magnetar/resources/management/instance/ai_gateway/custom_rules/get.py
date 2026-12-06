from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwner:
    scope: str
    token: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken] = None
    consumer: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails:
    pii: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii] = None
    secrets: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigData:
    zdr: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr] = None
    content_logging: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfig:
    guardrails: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails] = None
    response_cache: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache] = None
    prompt_caching: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching] = None
    data: Optional[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigData] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItemsModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputItems:
    object: str
    id: str
    kind: str
    priority: float
    owner: ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwner
    config: ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfig
    model_access: ManagementInstanceAiGatewayCustomRulesGetOutputItemsModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesGetOutput:
    object: str
    items: List[ManagementInstanceAiGatewayCustomRulesGetOutputItems]
    pagination: ManagementInstanceAiGatewayCustomRulesGetOutputPagination


class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwner:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwner(
        scope=data.get('scope'),
        token=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails(
        pii=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigData:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigData(
        zdr=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfig:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfig(
        guardrails=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItemsModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItemsModelAccess:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItemsModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItemsModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputItems:
        return ManagementInstanceAiGatewayCustomRulesGetOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapManagementInstanceAiGatewayCustomRulesGetOutputItemsModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutputPagination:
        return ManagementInstanceAiGatewayCustomRulesGetOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetOutput:
        return ManagementInstanceAiGatewayCustomRulesGetOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayCustomRulesGetOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayCustomRulesGetOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayCustomRulesGetQuery:
    scope: str
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None


class mapManagementInstanceAiGatewayCustomRulesGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesGetQuery:
        return ManagementInstanceAiGatewayCustomRulesGetQuery(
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
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

