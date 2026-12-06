from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputOwnerToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputOwner:
    scope: str
    token: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputOwnerToken] = None
    consumer: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputOwnerConsumer] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrails:
    pii: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii] = None
    secrets: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfigData:
    zdr: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataZdr] = None
    content_logging: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputConfig:
    guardrails: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrails] = None
    response_cache: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputConfigResponseCache] = None
    prompt_caching: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching] = None
    data: Optional[ManagementInstanceAiGatewayRulesetsCreateOutputConfigData] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: ManagementInstanceAiGatewayRulesetsCreateOutputOwner
    config: ManagementInstanceAiGatewayRulesetsCreateOutputConfig
    model_access: ManagementInstanceAiGatewayRulesetsCreateOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapManagementInstanceAiGatewayRulesetsCreateOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputOwnerToken:
        return ManagementInstanceAiGatewayRulesetsCreateOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputOwnerConsumer:
        return ManagementInstanceAiGatewayRulesetsCreateOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputOwner:
        return ManagementInstanceAiGatewayRulesetsCreateOutputOwner(
        scope=data.get('scope'),
        token=mapManagementInstanceAiGatewayRulesetsCreateOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayRulesetsCreateOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrails:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrails(
        pii=mapManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfigResponseCache:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataZdr:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfigData:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfigData(
        zdr=mapManagementInstanceAiGatewayRulesetsCreateOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapManagementInstanceAiGatewayRulesetsCreateOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputConfig:
        return ManagementInstanceAiGatewayRulesetsCreateOutputConfig(
        guardrails=mapManagementInstanceAiGatewayRulesetsCreateOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapManagementInstanceAiGatewayRulesetsCreateOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapManagementInstanceAiGatewayRulesetsCreateOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapManagementInstanceAiGatewayRulesetsCreateOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutputModelAccess:
        return ManagementInstanceAiGatewayRulesetsCreateOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateOutput:
        return ManagementInstanceAiGatewayRulesetsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapManagementInstanceAiGatewayRulesetsCreateOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapManagementInstanceAiGatewayRulesetsCreateOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapManagementInstanceAiGatewayRulesetsCreateOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    terms: Optional[List[str]] = None
    include_inherited: Optional[bool] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrails:
    pii: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii] = None
    secrets: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfigResponseCache:
    enabled: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching:
    mode: str
    affinity: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataZdr:
    required: bool
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging:
    enabled: bool
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfigData:
    zdr: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataZdr] = None
    content_logging: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBodyConfig:
    guardrails: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrails] = None
    response_cache: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfigResponseCache] = None
    prompt_caching: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching] = None
    data: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfigData] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsCreateBody:
    name: str
    description: Optional[str] = None
    config: Optional[ManagementInstanceAiGatewayRulesetsCreateBodyConfig] = None


class mapManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', []),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrails:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrails(
        pii=mapManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBodyConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfigResponseCache:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBodyConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataZdr:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBodyConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfigData:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfigData(
        zdr=mapManagementInstanceAiGatewayRulesetsCreateBodyConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapManagementInstanceAiGatewayRulesetsCreateBodyConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBodyConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBodyConfig:
        return ManagementInstanceAiGatewayRulesetsCreateBodyConfig(
        guardrails=mapManagementInstanceAiGatewayRulesetsCreateBodyConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapManagementInstanceAiGatewayRulesetsCreateBodyConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapManagementInstanceAiGatewayRulesetsCreateBodyConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapManagementInstanceAiGatewayRulesetsCreateBodyConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBodyConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsCreateBody:
        return ManagementInstanceAiGatewayRulesetsCreateBody(
        name=data.get('name'),
        description=data.get('description'),
        config=mapManagementInstanceAiGatewayRulesetsCreateBodyConfig.from_dict(data.get('config')) if data.get('config') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

