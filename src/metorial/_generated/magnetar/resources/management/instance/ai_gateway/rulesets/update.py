from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputOwner:
    scope: str
    token: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerToken] = None
    consumer: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails:
    pii: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii] = None
    secrets: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfigData:
    zdr: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr] = None
    content_logging: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputConfig:
    guardrails: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails] = None
    response_cache: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache] = None
    prompt_caching: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching] = None
    data: Optional[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigData] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: ManagementInstanceAiGatewayRulesetsUpdateOutputOwner
    config: ManagementInstanceAiGatewayRulesetsUpdateOutputConfig
    model_access: ManagementInstanceAiGatewayRulesetsUpdateOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapManagementInstanceAiGatewayRulesetsUpdateOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerToken:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputOwner:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputOwner(
        scope=data.get('scope'),
        token=mapManagementInstanceAiGatewayRulesetsUpdateOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayRulesetsUpdateOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails(
        pii=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfigData:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfigData(
        zdr=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputConfig:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputConfig(
        guardrails=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutputModelAccess:
        return ManagementInstanceAiGatewayRulesetsUpdateOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateOutput:
        return ManagementInstanceAiGatewayRulesetsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapManagementInstanceAiGatewayRulesetsUpdateOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapManagementInstanceAiGatewayRulesetsUpdateOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapManagementInstanceAiGatewayRulesetsUpdateOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    terms: Optional[List[str]] = None
    include_inherited: Optional[bool] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails:
    pii: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii] = None
    secrets: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache:
    enabled: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching:
    mode: str
    affinity: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr:
    required: bool
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging:
    enabled: bool
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfigData:
    zdr: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr] = None
    content_logging: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBodyConfig:
    guardrails: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails] = None
    response_cache: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache] = None
    prompt_caching: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching] = None
    data: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigData] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsUpdateBody:
    name: Optional[str] = None
    description: Optional[str] = None
    config: Optional[ManagementInstanceAiGatewayRulesetsUpdateBodyConfig] = None


class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', []),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails(
        pii=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfigData:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfigData(
        zdr=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBodyConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBodyConfig:
        return ManagementInstanceAiGatewayRulesetsUpdateBodyConfig(
        guardrails=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBodyConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsUpdateBody:
        return ManagementInstanceAiGatewayRulesetsUpdateBody(
        name=data.get('name'),
        description=data.get('description'),
        config=mapManagementInstanceAiGatewayRulesetsUpdateBodyConfig.from_dict(data.get('config')) if data.get('config') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

