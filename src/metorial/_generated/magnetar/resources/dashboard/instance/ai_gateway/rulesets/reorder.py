from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputOwnerToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputOwner:
    scope: str
    token: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputOwnerToken] = None
    consumer: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputOwnerConsumer] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrails:
    pii: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii] = None
    secrets: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfigData:
    zdr: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataZdr] = None
    content_logging: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputConfig:
    guardrails: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrails] = None
    response_cache: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputConfigResponseCache] = None
    prompt_caching: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching] = None
    data: Optional[DashboardInstanceAiGatewayRulesetsReorderOutputConfigData] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsReorderOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: DashboardInstanceAiGatewayRulesetsReorderOutputOwner
    config: DashboardInstanceAiGatewayRulesetsReorderOutputConfig
    model_access: DashboardInstanceAiGatewayRulesetsReorderOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapDashboardInstanceAiGatewayRulesetsReorderOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputOwnerToken:
        return DashboardInstanceAiGatewayRulesetsReorderOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputOwnerConsumer:
        return DashboardInstanceAiGatewayRulesetsReorderOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputOwner:
        return DashboardInstanceAiGatewayRulesetsReorderOutputOwner(
        scope=data.get('scope'),
        token=mapDashboardInstanceAiGatewayRulesetsReorderOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayRulesetsReorderOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrails:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrails(
        pii=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfigResponseCache:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataZdr:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfigData:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfigData(
        zdr=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputConfig:
        return DashboardInstanceAiGatewayRulesetsReorderOutputConfig(
        guardrails=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutputModelAccess:
        return DashboardInstanceAiGatewayRulesetsReorderOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsReorderOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderOutput:
        return DashboardInstanceAiGatewayRulesetsReorderOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapDashboardInstanceAiGatewayRulesetsReorderOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapDashboardInstanceAiGatewayRulesetsReorderOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapDashboardInstanceAiGatewayRulesetsReorderOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayRulesetsReorderBody:
    before_ruleset_id: Optional[str] = None
    after_ruleset_id: Optional[str] = None


class mapDashboardInstanceAiGatewayRulesetsReorderBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsReorderBody:
        return DashboardInstanceAiGatewayRulesetsReorderBody(
        before_ruleset_id=data.get('before_ruleset_id'),
        after_ruleset_id=data.get('after_ruleset_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsReorderBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

