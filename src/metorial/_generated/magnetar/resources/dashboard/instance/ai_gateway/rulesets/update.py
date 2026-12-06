from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerToken:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputOwner:
    scope: str
    token: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerToken] = None
    consumer: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails:
    pii: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii] = None
    secrets: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfigData:
    zdr: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr] = None
    content_logging: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputConfig:
    guardrails: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails] = None
    response_cache: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache] = None
    prompt_caching: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching] = None
    data: Optional[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigData] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: DashboardInstanceAiGatewayRulesetsUpdateOutputOwner
    config: DashboardInstanceAiGatewayRulesetsUpdateOutputConfig
    model_access: DashboardInstanceAiGatewayRulesetsUpdateOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapDashboardInstanceAiGatewayRulesetsUpdateOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerToken:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputOwner:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputOwner(
        scope=data.get('scope'),
        token=mapDashboardInstanceAiGatewayRulesetsUpdateOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapDashboardInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails(
        pii=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfigData:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfigData(
        zdr=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputConfig:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputConfig(
        guardrails=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutputModelAccess:
        return DashboardInstanceAiGatewayRulesetsUpdateOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateOutput:
        return DashboardInstanceAiGatewayRulesetsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapDashboardInstanceAiGatewayRulesetsUpdateOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapDashboardInstanceAiGatewayRulesetsUpdateOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapDashboardInstanceAiGatewayRulesetsUpdateOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    terms: Optional[List[str]] = None
    include_inherited: Optional[bool] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails:
    pii: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii] = None
    secrets: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets] = None
    blocked_terms: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache:
    enabled: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching:
    mode: str
    affinity: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr:
    required: bool
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging:
    enabled: bool
    enforced: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfigData:
    zdr: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr] = None
    content_logging: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBodyConfig:
    guardrails: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails] = None
    response_cache: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache] = None
    prompt_caching: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching] = None
    data: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigData] = None
@dataclass
class DashboardInstanceAiGatewayRulesetsUpdateBody:
    name: Optional[str] = None
    description: Optional[str] = None
    config: Optional[DashboardInstanceAiGatewayRulesetsUpdateBodyConfig] = None


class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', []),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails(
        pii=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfigData:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfigData(
        zdr=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBodyConfig:
        return DashboardInstanceAiGatewayRulesetsUpdateBodyConfig(
        guardrails=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBodyConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayRulesetsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayRulesetsUpdateBody:
        return DashboardInstanceAiGatewayRulesetsUpdateBody(
        name=data.get('name'),
        description=data.get('description'),
        config=mapDashboardInstanceAiGatewayRulesetsUpdateBodyConfig.from_dict(data.get('config')) if data.get('config') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayRulesetsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

