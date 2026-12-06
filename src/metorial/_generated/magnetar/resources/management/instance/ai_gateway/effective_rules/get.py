from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii:
    input: str
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets:
    input: str
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms:
    input: str
    terms: List[str]
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrails:
    pii: Optional[ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii] = None
    secrets: Optional[ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputResponseCache:
    enabled: bool
    ttl_seconds: float
    scope: str
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputPromptCaching:
    mode: str
    affinity: str
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputData:
    zdr_required: bool
    content_logging: bool
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputLimits:
    id: str
    ruleset_id: str
    scope: str
    metric: str
    amount: float
    interval: str
    mode: str
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets:
    id: str
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutputSources:
    rule: str
    rulesets: List[ManagementInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets]
@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetOutput:
    object: str
    rulesets: List[ManagementInstanceAiGatewayEffectiveRulesGetOutputRulesets]
    response_cache: ManagementInstanceAiGatewayEffectiveRulesGetOutputResponseCache
    prompt_caching: ManagementInstanceAiGatewayEffectiveRulesGetOutputPromptCaching
    data: ManagementInstanceAiGatewayEffectiveRulesGetOutputData
    limits: List[ManagementInstanceAiGatewayEffectiveRulesGetOutputLimits]
    sources: List[ManagementInstanceAiGatewayEffectiveRulesGetOutputSources]
    guardrails: Optional[ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrails] = None


class mapManagementInstanceAiGatewayEffectiveRulesGetOutputRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputRulesets:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii(
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets(
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms(
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrails:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrails(
        pii=mapManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputResponseCache:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputPromptCaching:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputData:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputData(
        zdr_required=data.get('zdr_required'),
        content_logging=data.get('content_logging')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputLimits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputLimits:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputLimits(
        id=data.get('id'),
        ruleset_id=data.get('ruleset_id'),
        scope=data.get('scope'),
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval=data.get('interval'),
        mode=data.get('mode')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputLimits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets(
        id=data.get('id'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutputSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutputSources:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutputSources(
        rule=data.get('rule'),
        rulesets=[mapManagementInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets.from_dict(item) for item in data.get('rulesets', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutputSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayEffectiveRulesGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetOutput:
        return ManagementInstanceAiGatewayEffectiveRulesGetOutput(
        object=data.get('object'),
        rulesets=[mapManagementInstanceAiGatewayEffectiveRulesGetOutputRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        guardrails=mapManagementInstanceAiGatewayEffectiveRulesGetOutputGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapManagementInstanceAiGatewayEffectiveRulesGetOutputResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapManagementInstanceAiGatewayEffectiveRulesGetOutputPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapManagementInstanceAiGatewayEffectiveRulesGetOutputData.from_dict(data.get('data')) if data.get('data') else None,
        limits=[mapManagementInstanceAiGatewayEffectiveRulesGetOutputLimits.from_dict(item) for item in data.get('limits', []) if item],
        sources=[mapManagementInstanceAiGatewayEffectiveRulesGetOutputSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayEffectiveRulesGetQuery:
    subject_kind: str
    subject_id: Optional[str] = None


class mapManagementInstanceAiGatewayEffectiveRulesGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayEffectiveRulesGetQuery:
        return ManagementInstanceAiGatewayEffectiveRulesGetQuery(
        subject_kind=data.get('subject_kind'),
        subject_id=data.get('subject_id')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayEffectiveRulesGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

