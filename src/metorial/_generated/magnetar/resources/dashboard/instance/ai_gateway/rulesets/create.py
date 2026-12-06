from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputOwnerToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputOwner:
    scope: str
    token: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputOwnerToken] = None
    consumer: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputOwnerConsumer] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrails:
    pii: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii] = None
    secrets: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfigData:
    zdr: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataZdr] = None
    content_logging: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputConfig:
    guardrails: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrails] = None
    response_cache: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputConfigResponseCache] = None
    prompt_caching: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching] = None
    data: Optional[DashboardInstanceAiGatewayRulesetsCreateOutputConfigData] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: DashboardInstanceAiGatewayRulesetsCreateOutputOwner
    config: DashboardInstanceAiGatewayRulesetsCreateOutputConfig
    model_access: DashboardInstanceAiGatewayRulesetsCreateOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapDashboardInstanceAiGatewayRulesetsCreateOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputOwnerToken:
        return DashboardInstanceAiGatewayRulesetsCreateOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputOwnerConsumer:
        return DashboardInstanceAiGatewayRulesetsCreateOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputOwner:
        return DashboardInstanceAiGatewayRulesetsCreateOutputOwner(
        scope=data.get('scope'),
        token=mapDashboardInstanceAiGatewayRulesetsCreateOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayRulesetsCreateOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrails:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrails(
        pii=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfigResponseCache:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataZdr:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfigData:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfigData(
        zdr=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputConfig:
        return DashboardInstanceAiGatewayRulesetsCreateOutputConfig(
        guardrails=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutputModelAccess:
        return DashboardInstanceAiGatewayRulesetsCreateOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateOutput:
        return DashboardInstanceAiGatewayRulesetsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapDashboardInstanceAiGatewayRulesetsCreateOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapDashboardInstanceAiGatewayRulesetsCreateOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapDashboardInstanceAiGatewayRulesetsCreateOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    terms: Optional[List[str]] = None
    include_inherited: Optional[bool] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrails:
    pii: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii] = None
    secrets: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets] = None
    blocked_terms: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfigResponseCache:
    enabled: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching:
    mode: str
    affinity: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataZdr:
    required: bool
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging:
    enabled: bool
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfigData:
    zdr: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataZdr] = None
    content_logging: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBodyConfig:
    guardrails: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrails] = None
    response_cache: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfigResponseCache] = None
    prompt_caching: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching] = None
    data: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfigData] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsCreateBody:
    name: str
    description: Optional[str] = None
    config: Optional[DashboardInstanceAiGatewayRulesetsCreateBodyConfig] = None


class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', []),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrails:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrails(
        pii=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfigResponseCache:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataZdr:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfigData:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfigData(
        zdr=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBodyConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBodyConfig:
        return DashboardInstanceAiGatewayRulesetsCreateBodyConfig(
        guardrails=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBodyConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsCreateBody:
        return DashboardInstanceAiGatewayRulesetsCreateBody(
        name=data.get('name'),
        description=data.get('description'),
        config=mapDashboardInstanceAiGatewayRulesetsCreateBodyConfig.from_dict(data.get('config')) if data.get('config') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

