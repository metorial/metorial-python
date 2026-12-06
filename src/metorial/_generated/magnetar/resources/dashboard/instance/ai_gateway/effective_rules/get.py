from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputRulesets:
    id: str
    kind: str
    tier: str
    name: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii:
    input: str
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets:
    input: str
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms:
    input: str
    terms: List[str]
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrails:
    pii: Optional[DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii] = None
    secrets: Optional[DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets] = None
    blocked_terms: Optional[DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms] = None
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputResponseCache:
    enabled: bool
    ttl_seconds: float
    scope: str
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputPromptCaching:
    mode: str
    affinity: str
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputData:
    zdr_required: bool
    content_logging: bool
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputLimits:
    id: str
    ruleset_id: str
    scope: str
    metric: str
    amount: float
    interval: str
    mode: str
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets:
    id: str
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutputSources:
    rule: str
    rulesets: List[DashboardInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets]
@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetOutput:
    object: str
    rulesets: List[DashboardInstanceAiGatewayEffectiveRulesGetOutputRulesets]
    response_cache: DashboardInstanceAiGatewayEffectiveRulesGetOutputResponseCache
    prompt_caching: DashboardInstanceAiGatewayEffectiveRulesGetOutputPromptCaching
    data: DashboardInstanceAiGatewayEffectiveRulesGetOutputData
    limits: List[DashboardInstanceAiGatewayEffectiveRulesGetOutputLimits]
    sources: List[DashboardInstanceAiGatewayEffectiveRulesGetOutputSources]
    guardrails: Optional[DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrails] = None


class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputRulesets:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputRulesets(
        id=data.get('id'),
        kind=data.get('kind'),
        name=data.get('name'),
        tier=data.get('tier')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii(
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets(
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms(
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrails:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrails:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrails(
        pii=mapDashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapDashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsSecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapDashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrailsBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrails, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputResponseCache:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputResponseCache:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputResponseCache(
        enabled=data.get('enabled'),
        ttl_seconds=data.get('ttl_seconds'),
        scope=data.get('scope')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputResponseCache, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputPromptCaching:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputPromptCaching:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputPromptCaching(
        mode=data.get('mode'),
        affinity=data.get('affinity')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputPromptCaching, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputData:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputData:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputData(
        zdr_required=data.get('zdr_required'),
        content_logging=data.get('content_logging')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputData, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputLimits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputLimits:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputLimits(
        id=data.get('id'),
        ruleset_id=data.get('ruleset_id'),
        scope=data.get('scope'),
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval=data.get('interval'),
        mode=data.get('mode')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputLimits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets(
        id=data.get('id'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutputSources:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutputSources:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutputSources(
        rule=data.get('rule'),
        rulesets=[mapDashboardInstanceAiGatewayEffectiveRulesGetOutputSourcesRulesets.from_dict(item) for item in data.get('rulesets', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutputSources, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayEffectiveRulesGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetOutput:
        return DashboardInstanceAiGatewayEffectiveRulesGetOutput(
        object=data.get('object'),
        rulesets=[mapDashboardInstanceAiGatewayEffectiveRulesGetOutputRulesets.from_dict(item) for item in data.get('rulesets', []) if item],
        guardrails=mapDashboardInstanceAiGatewayEffectiveRulesGetOutputGuardrails.from_dict(data.get('guardrails')) if data.get('guardrails') else None,
        response_cache=mapDashboardInstanceAiGatewayEffectiveRulesGetOutputResponseCache.from_dict(data.get('response_cache')) if data.get('response_cache') else None,
        prompt_caching=mapDashboardInstanceAiGatewayEffectiveRulesGetOutputPromptCaching.from_dict(data.get('prompt_caching')) if data.get('prompt_caching') else None,
        data=mapDashboardInstanceAiGatewayEffectiveRulesGetOutputData.from_dict(data.get('data')) if data.get('data') else None,
        limits=[mapDashboardInstanceAiGatewayEffectiveRulesGetOutputLimits.from_dict(item) for item in data.get('limits', []) if item],
        sources=[mapDashboardInstanceAiGatewayEffectiveRulesGetOutputSources.from_dict(item) for item in data.get('sources', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayEffectiveRulesGetQuery:
    subject_kind: str
    subject_id: Optional[str] = None


class mapDashboardInstanceAiGatewayEffectiveRulesGetQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayEffectiveRulesGetQuery:
        return DashboardInstanceAiGatewayEffectiveRulesGetQuery(
        subject_kind=data.get('subject_kind'),
        subject_id=data.get('subject_id')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayEffectiveRulesGetQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

