from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerConsumer:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsOwner:
    scope: str
    token: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerToken] = None
    consumer: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerConsumer] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrails:
    pii: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsPii] = None
    secrets: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets] = None
    blocked_terms: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfigData:
    zdr: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataZdr] = None
    content_logging: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataContentLogging] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsConfig:
    guardrails: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrails] = None
    response_cache: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigResponseCache] = None
    prompt_caching: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigPromptCaching] = None
    data: Optional[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigData] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItemsModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputItems:
    object: str
    id: str
    kind: str
    priority: float
    owner: DashboardInstanceAiGatewayRulesetsListOutputItemsOwner
    config: DashboardInstanceAiGatewayRulesetsListOutputItemsConfig
    model_access: DashboardInstanceAiGatewayRulesetsListOutputItemsModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsListOutput:
    object: str
    items: List[DashboardInstanceAiGatewayRulesetsListOutputItems]
    pagination: DashboardInstanceAiGatewayRulesetsListOutputPagination


class mapDashboardInstanceAiGatewayRulesetsListOutputItemsOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerToken:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerConsumer:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsOwner:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsOwner(
        scope=data.get('scope'),
        token=mapDashboardInstanceAiGatewayRulesetsListOutputItemsOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayRulesetsListOutputItemsOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsPii:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrails:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrails(
        pii=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfigResponseCache:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfigPromptCaching:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataZdr:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataContentLogging:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfigData:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfigData(
        zdr=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsConfig:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsConfig(
        guardrails=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItemsModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItemsModelAccess:
        return DashboardInstanceAiGatewayRulesetsListOutputItemsModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItemsModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputItems:
        return DashboardInstanceAiGatewayRulesetsListOutputItems(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapDashboardInstanceAiGatewayRulesetsListOutputItemsOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapDashboardInstanceAiGatewayRulesetsListOutputItemsConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapDashboardInstanceAiGatewayRulesetsListOutputItemsModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutputPagination:
        return DashboardInstanceAiGatewayRulesetsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListOutput:
        return DashboardInstanceAiGatewayRulesetsListOutput(
        object=data.get('object'),
        items=[mapDashboardInstanceAiGatewayRulesetsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapDashboardInstanceAiGatewayRulesetsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayRulesetsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    id: Optional[Union[str, List[str]]] = None
    search: Optional[str] = None


class mapDashboardInstanceAiGatewayRulesetsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsListQuery:
        return DashboardInstanceAiGatewayRulesetsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        id=data.get('id'),
        search=data.get('search')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

