from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputOwnerToken:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputOwnerConsumer:
    id: str
    name: str
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputOwner:
    scope: str
    token: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputOwnerToken] = None
    consumer: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputOwnerConsumer] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets:
    enabled: bool
    enforced: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms:
    enabled: bool
    enforced: bool
    terms: List[str]
    include_inherited: bool
    input: Optional[str] = None
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrails:
    pii: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii] = None
    secrets: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfigResponseCache:
    enabled: bool
    enforced: bool
    ttl_seconds: Optional[float] = None
    scope: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching:
    mode: str
    enforced: bool
    affinity: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataZdr:
    required: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging:
    enabled: bool
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfigData:
    zdr: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataZdr] = None
    content_logging: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputConfig:
    guardrails: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrails] = None
    response_cache: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputConfigResponseCache] = None
    prompt_caching: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching] = None
    data: Optional[ManagementInstanceAiGatewayRulesetsReorderOutputConfigData] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutputModelAccess:
    rule_count: float
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayRulesetsReorderOutput:
    object: str
    id: str
    kind: str
    priority: float
    owner: ManagementInstanceAiGatewayRulesetsReorderOutputOwner
    config: ManagementInstanceAiGatewayRulesetsReorderOutputConfig
    model_access: ManagementInstanceAiGatewayRulesetsReorderOutputModelAccess
    limit_count: float
    assignment_count: float
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    description: Optional[str] = None


class mapManagementInstanceAiGatewayRulesetsReorderOutputOwnerToken:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputOwnerToken:
        return ManagementInstanceAiGatewayRulesetsReorderOutputOwnerToken(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputOwnerToken, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputOwnerConsumer:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputOwnerConsumer:
        return ManagementInstanceAiGatewayRulesetsReorderOutputOwnerConsumer(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputOwnerConsumer, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputOwner:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputOwner:
        return ManagementInstanceAiGatewayRulesetsReorderOutputOwner(
        scope=data.get('scope'),
        token=mapManagementInstanceAiGatewayRulesetsReorderOutputOwnerToken.from_dict(data.get('token')) if data.get('token') else None,
        consumer=mapManagementInstanceAiGatewayRulesetsReorderOutputOwnerConsumer.from_dict(data.get('consumer')) if data.get('consumer') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputOwner, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms(
        enabled=data.get('enabled'),
        enforced=data.get('enforced'),
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', []),
        include_inherited=data.get('include_inherited')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrails:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrails(
        pii=mapManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfigResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfigResponseCache:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfigResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfigResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfigDataZdr:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataZdr:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataZdr(
        required=data.get('required'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataZdr, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging(
        enabled=data.get('enabled'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfigData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfigData:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfigData(
        zdr=mapManagementInstanceAiGatewayRulesetsReorderOutputConfigDataZdr.from_dict(data.get('zdr')) if data.get('zdr') else None,
        content_logging=mapManagementInstanceAiGatewayRulesetsReorderOutputConfigDataContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfigData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputConfig:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputConfig:
        return ManagementInstanceAiGatewayRulesetsReorderOutputConfig(
        guardrails=mapManagementInstanceAiGatewayRulesetsReorderOutputConfigGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapManagementInstanceAiGatewayRulesetsReorderOutputConfigResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapManagementInstanceAiGatewayRulesetsReorderOutputConfigPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapManagementInstanceAiGatewayRulesetsReorderOutputConfigData.from_dict(data.get('data')) if data.get('data') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputConfig, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutputModelAccess:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutputModelAccess:
        return ManagementInstanceAiGatewayRulesetsReorderOutputModelAccess(
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutputModelAccess, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayRulesetsReorderOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderOutput:
        return ManagementInstanceAiGatewayRulesetsReorderOutput(
        object=data.get('object'),
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        owner=mapManagementInstanceAiGatewayRulesetsReorderOutputOwner.from_dict(data.get('owner')) if data.get('owner') else None,
        config=mapManagementInstanceAiGatewayRulesetsReorderOutputConfig.from_dict(data.get('config')) if data.get('config') else None,
        model_access=mapManagementInstanceAiGatewayRulesetsReorderOutputModelAccess.from_dict(data.get('model_access')) if data.get('model_access') else None,
        limit_count=data.get('limit_count'),
        assignment_count=data.get('assignment_count'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayRulesetsReorderBody:
    before_ruleset_id: Optional[str] = None
    after_ruleset_id: Optional[str] = None


class mapManagementInstanceAiGatewayRulesetsReorderBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayRulesetsReorderBody:
        return ManagementInstanceAiGatewayRulesetsReorderBody(
        before_ruleset_id=data.get('before_ruleset_id'),
        after_ruleset_id=data.get('after_ruleset_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayRulesetsReorderBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

