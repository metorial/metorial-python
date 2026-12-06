from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayEffectiveRulesGetOutputRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class AiGatewayEffectiveRulesGetOutputGuardrailsPii:
    input: str
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class AiGatewayEffectiveRulesGetOutputGuardrailsSecrets:
    input: str
    output: Optional[str] = None
@dataclass
class AiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms:
    input: str
    terms: List[str]
    output: Optional[str] = None
@dataclass
class AiGatewayEffectiveRulesGetOutputGuardrails:
    pii: Optional[AiGatewayEffectiveRulesGetOutputGuardrailsPii] = None
    secrets: Optional[AiGatewayEffectiveRulesGetOutputGuardrailsSecrets] = None
    blocked_terms: Optional[AiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms] = None
@dataclass
class AiGatewayEffectiveRulesGetOutputResponseCache:
    enabled: bool
    ttl_seconds: float
    scope: str
@dataclass
class AiGatewayEffectiveRulesGetOutputPromptCaching:
    mode: str
    affinity: str
@dataclass
class AiGatewayEffectiveRulesGetOutputData:
    zdr_required: bool
    content_logging: bool
@dataclass
class AiGatewayEffectiveRulesGetOutputLimits:
    id: str
    ruleset_id: str
    scope: str
    metric: str
    amount: float
    interval: str
    mode: str
@dataclass
class AiGatewayEffectiveRulesGetOutputSourcesRulesets:
    id: str
    enforced: bool
@dataclass
class AiGatewayEffectiveRulesGetOutputSources:
    rule: str
    rulesets: List[AiGatewayEffectiveRulesGetOutputSourcesRulesets]
@dataclass
class AiGatewayEffectiveRulesGetOutput:
    object: str
    rulesets: List[AiGatewayEffectiveRulesGetOutputRulesets]
    response_cache: AiGatewayEffectiveRulesGetOutputResponseCache
    prompt_caching: AiGatewayEffectiveRulesGetOutputPromptCaching
    data: AiGatewayEffectiveRulesGetOutputData
    limits: List[AiGatewayEffectiveRulesGetOutputLimits]
    sources: List[AiGatewayEffectiveRulesGetOutputSources]
    guardrails: Optional[AiGatewayEffectiveRulesGetOutputGuardrails] = None


class mapAiGatewayEffectiveRulesGetOutputRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputRulesets:
        return AiGatewayEffectiveRulesGetOutputRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputGuardrailsPii:
        return AiGatewayEffectiveRulesGetOutputGuardrailsPii(
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputGuardrailsSecrets:
        return AiGatewayEffectiveRulesGetOutputGuardrailsSecrets(
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms:
        return AiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms(
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputGuardrails:
        return AiGatewayEffectiveRulesGetOutputGuardrails(
        pii=mapAiGatewayEffectiveRulesGetOutputGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayEffectiveRulesGetOutputGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputResponseCache:
        return AiGatewayEffectiveRulesGetOutputResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputPromptCaching:
        return AiGatewayEffectiveRulesGetOutputPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputData:
        return AiGatewayEffectiveRulesGetOutputData(
        zdr_required=data.get('zdr_required'),
        content_logging=data.get('content_logging')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputLimits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputLimits:
        return AiGatewayEffectiveRulesGetOutputLimits(
        id=data.get('id'),
        ruleset_id=data.get('ruleset_id'),
        scope=data.get('scope'),
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval=data.get('interval'),
        mode=data.get('mode')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputLimits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputSourcesRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputSourcesRulesets:
        return AiGatewayEffectiveRulesGetOutputSourcesRulesets(
        id=data.get('id'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputSourcesRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutputSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutputSources:
        return AiGatewayEffectiveRulesGetOutputSources(
        rule=data.get('rule'),
        rulesets=[mapAiGatewayEffectiveRulesGetOutputSourcesRulesets.from_dict(item) for item in data.get('rulesets', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutputSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayEffectiveRulesGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetOutput:
        return AiGatewayEffectiveRulesGetOutput(
        object=data.get('object'),
        rulesets=[mapAiGatewayEffectiveRulesGetOutputRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        guardrails=mapAiGatewayEffectiveRulesGetOutputGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapAiGatewayEffectiveRulesGetOutputResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapAiGatewayEffectiveRulesGetOutputPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapAiGatewayEffectiveRulesGetOutputData.from_dict(data.get('data')) if data.get('data') else None,
        limits=[mapAiGatewayEffectiveRulesGetOutputLimits.from_dict(item) for item in data.get('limits', []) if item],
        sources=[mapAiGatewayEffectiveRulesGetOutputSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayEffectiveRulesGetQuery:
    subject_kind: str
    subject_id: Optional[str] = None


class mapAiGatewayEffectiveRulesGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayEffectiveRulesGetQuery:
        return AiGatewayEffectiveRulesGetQuery(
        subject_kind=data.get('subject_kind'),
        subject_id=data.get('subject_id')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayEffectiveRulesGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

