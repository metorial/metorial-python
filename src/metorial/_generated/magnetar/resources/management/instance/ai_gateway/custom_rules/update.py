from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputOwner:
    scope: str
    token: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerToken] = None
    consumer: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerConsumer] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrails:
    pii: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsPii] = None
    secrets: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigData:
    zdr: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataZdr] = None
    content_logging: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataContentLogging] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputConfig:
    guardrails: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrails] = None
    response_cache: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigResponseCache] = None
    prompt_caching: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigPromptCaching] = None
    data: Optional[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigData] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: ManagementInstanceAiGatewayCustomRulesUpdateOutputOwner
    config: ManagementInstanceAiGatewayCustomRulesUpdateOutputConfig
    model_access: ManagementInstanceAiGatewayCustomRulesUpdateOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerToken:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerConsumer:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputOwner:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputOwner(
        scope=data.get('scope'),
        token=mapManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayCustomRulesUpdateOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsPii:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrails:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrails(
        pii=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigResponseCache:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigPromptCaching:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataZdr:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataContentLogging:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigData:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigData(
        zdr=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputConfig:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputConfig(
        guardrails=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutputModelAccess:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateOutput:
        return ManagementInstanceAiGatewayCustomRulesUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapManagementInstanceAiGatewayCustomRulesUpdateOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapManagementInstanceAiGatewayCustomRulesUpdateOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapManagementInstanceAiGatewayCustomRulesUpdateOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsPii:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms:
    enabled: bool
    input: Optional[str] = None
    output: Optional[str] = None
    terms: Optional[List[str]] = None
    include_inherited: Optional[bool] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrails:
    pii: Optional[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsPii] = None
    secrets: Optional[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigResponseCache:
    enabled: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigPromptCaching:
    mode: str
    affinity: Optional[str] = None
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataZdr:
    required: bool
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataContentLogging:
    enabled: bool
    enforced: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigData:
    zdr: Optional[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataZdr] = None
    content_logging: Optional[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataContentLogging] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBodyConfig:
    guardrails: Optional[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrails] = None
    response_cache: Optional[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigResponseCache] = None
    prompt_caching: Optional[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigPromptCaching] = None
    data: Optional[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigData] = None
@dataclass
class ManagementInstanceAiGatewayCustomRulesUpdateBody:
    scope: str
    config: ManagementInstanceAiGatewayCustomRulesUpdateBodyConfig
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None


class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsPii:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsPii(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', []),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrails:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrails(
        pii=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigResponseCache:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigPromptCaching:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataZdr:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataContentLogging:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigData:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigData(
        zdr=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBodyConfig:
        return ManagementInstanceAiGatewayCustomRulesUpdateBodyConfig(
        guardrails=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBodyConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomRulesUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomRulesUpdateBody:
        return ManagementInstanceAiGatewayCustomRulesUpdateBody(
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        config=mapManagementInstanceAiGatewayCustomRulesUpdateBodyConfig.from_dict(data.get('config')) if data.get('config') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomRulesUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

