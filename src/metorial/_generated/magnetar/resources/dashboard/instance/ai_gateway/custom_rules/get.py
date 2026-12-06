from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwner:
    scope: str
    token: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken] = None
    consumer: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails:
    pii: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii] = None
    secrets: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets] = None
    blocked_terms: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigData:
    zdr: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr] = None
    content_logging: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfig:
    guardrails: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails] = None
    response_cache: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache] = None
    prompt_caching: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching] = None
    data: Optional[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigData] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItemsModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputItems:
    object: str
    id: str
    kind: str
    priority: float
    owner: DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwner
    config: DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfig
    model_access: DashboardInstanceAiGatewayCustomRulesGetOutputItemsModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomRulesGetOutput:
    object: str
    items: List[DashboardInstanceAiGatewayCustomRulesGetOutputItems]
    pagination: DashboardInstanceAiGatewayCustomRulesGetOutputPagination


class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwner:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwner(
        scope=data.get('scope'),
        token=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails(
        pii=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigData:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigData(
        zdr=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfig:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfig(
        guardrails=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItemsModelAccess:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItemsModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItemsModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputItems:
        return DashboardInstanceAiGatewayCustomRulesGetOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapDashboardInstanceAiGatewayCustomRulesGetOutputItemsModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutputPagination:
        return DashboardInstanceAiGatewayCustomRulesGetOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomRulesGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetOutput:
        return DashboardInstanceAiGatewayCustomRulesGetOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayCustomRulesGetOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayCustomRulesGetOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayCustomRulesGetQuery:
    scope: str
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None


class mapDashboardInstanceAiGatewayCustomRulesGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomRulesGetQuery:
        return DashboardInstanceAiGatewayCustomRulesGetQuery(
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
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomRulesGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

