from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayModelAccessEvaluateOutputModelLab:
    slug: str
    name: str
@dataclass
class AiGatewayModelAccessEvaluateOutputModel:
    slug: str
    name: str
    lab: AiGatewayModelAccessEvaluateOutputModelLab
    family_slug: Optional[str] = None
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecisionStepsRule:
    id: str
    target: AiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget
    effect: str
    enforced: bool
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecisionSteps:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[AiGatewayModelAccessEvaluateOutputModelDecisionStepsRule] = None
    default: Optional[str] = None
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule:
    id: str
    target: AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule] = None
    default: Optional[str] = None
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule:
    id: str
    target: AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule] = None
    default: Optional[str] = None
@dataclass
class AiGatewayModelAccessEvaluateOutputModelDecision:
    allowed: bool
    enforced: bool
    steps: List[AiGatewayModelAccessEvaluateOutputModelDecisionSteps]
    decided_by: Optional[AiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy] = None
    blocked_by: Optional[AiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy] = None
@dataclass
class AiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessEvaluateOutputProvidersStepsRule:
    id: str
    target: AiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget
    effect: str
    enforced: bool
@dataclass
class AiGatewayModelAccessEvaluateOutputProvidersSteps:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[AiGatewayModelAccessEvaluateOutputProvidersStepsRule] = None
    default: Optional[str] = None
@dataclass
class AiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessEvaluateOutputProvidersDecidedByRule:
    id: str
    target: AiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class AiGatewayModelAccessEvaluateOutputProvidersDecidedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[AiGatewayModelAccessEvaluateOutputProvidersDecidedByRule] = None
    default: Optional[str] = None
@dataclass
class AiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget:
    kind: str
    slug: str
@dataclass
class AiGatewayModelAccessEvaluateOutputProvidersBlockedByRule:
    id: str
    target: AiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class AiGatewayModelAccessEvaluateOutputProvidersBlockedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[AiGatewayModelAccessEvaluateOutputProvidersBlockedByRule] = None
    default: Optional[str] = None
@dataclass
class AiGatewayModelAccessEvaluateOutputProviders:
    slug: str
    name: str
    allowed: bool
    enforced: bool
    steps: List[AiGatewayModelAccessEvaluateOutputProvidersSteps]
    decided_by: Optional[AiGatewayModelAccessEvaluateOutputProvidersDecidedBy] = None
    blocked_by: Optional[AiGatewayModelAccessEvaluateOutputProvidersBlockedBy] = None
@dataclass
class AiGatewayModelAccessEvaluateOutput:
    object: str
    model: AiGatewayModelAccessEvaluateOutputModel
    allowed: bool
    model_decision: AiGatewayModelAccessEvaluateOutputModelDecision
    providers: List[AiGatewayModelAccessEvaluateOutputProviders]


class mapAiGatewayModelAccessEvaluateOutputModelLab:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelLab:
        return AiGatewayModelAccessEvaluateOutputModelLab(
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelLab, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModel:
        return AiGatewayModelAccessEvaluateOutputModel(
        slug=data.get('slug'),
        name=data.get('name'),
        family_slug=data.get('family_slug'),
        lab=mapAiGatewayModelAccessEvaluateOutputModelLab.from_dict(data.get('lab')) if data.get('lab') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget:
        return AiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecisionStepsRule:
        return AiGatewayModelAccessEvaluateOutputModelDecisionStepsRule(
        id=data.get('id'),
        target=mapAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecisionStepsRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecisionSteps:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecisionSteps:
        return AiGatewayModelAccessEvaluateOutputModelDecisionSteps(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecisionSteps, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget:
        return AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule:
        return AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule(
        id=data.get('id'),
        target=mapAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy:
        return AiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget:
        return AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule:
        return AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule(
        id=data.get('id'),
        target=mapAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy:
        return AiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputModelDecision:
        return AiGatewayModelAccessEvaluateOutputModelDecision(
        allowed=data.get('allowed'),
        enforced=data.get('enforced'),
        steps=[mapAiGatewayModelAccessEvaluateOutputModelDecisionSteps.from_dict(item) for item in data.get('steps', []) if item],
        decided_by=mapAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy.from_dict(data.get('decided_by')) if data.get('decided_by') else None,
        blocked_by=mapAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy.from_dict(data.get('blocked_by')) if data.get('blocked_by') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget:
        return AiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProvidersStepsRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProvidersStepsRule:
        return AiGatewayModelAccessEvaluateOutputProvidersStepsRule(
        id=data.get('id'),
        target=mapAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProvidersStepsRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProvidersSteps:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProvidersSteps:
        return AiGatewayModelAccessEvaluateOutputProvidersSteps(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapAiGatewayModelAccessEvaluateOutputProvidersStepsRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProvidersSteps, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget:
        return AiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProvidersDecidedByRule:
        return AiGatewayModelAccessEvaluateOutputProvidersDecidedByRule(
        id=data.get('id'),
        target=mapAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProvidersDecidedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProvidersDecidedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProvidersDecidedBy:
        return AiGatewayModelAccessEvaluateOutputProvidersDecidedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProvidersDecidedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget:
        return AiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProvidersBlockedByRule:
        return AiGatewayModelAccessEvaluateOutputProvidersBlockedByRule(
        id=data.get('id'),
        target=mapAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProvidersBlockedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProvidersBlockedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProvidersBlockedBy:
        return AiGatewayModelAccessEvaluateOutputProvidersBlockedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProvidersBlockedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutputProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutputProviders:
        return AiGatewayModelAccessEvaluateOutputProviders(
        slug=data.get('slug'),
        name=data.get('name'),
        allowed=data.get('allowed'),
        enforced=data.get('enforced'),
        steps=[mapAiGatewayModelAccessEvaluateOutputProvidersSteps.from_dict(item) for item in data.get('steps', []) if item],
        decided_by=mapAiGatewayModelAccessEvaluateOutputProvidersDecidedBy.from_dict(data.get('decided_by')) if data.get('decided_by') else None,
        blocked_by=mapAiGatewayModelAccessEvaluateOutputProvidersBlockedBy.from_dict(data.get('blocked_by')) if data.get('blocked_by') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutputProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayModelAccessEvaluateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateOutput:
        return AiGatewayModelAccessEvaluateOutput(
        object=data.get('object'),
        model=mapAiGatewayModelAccessEvaluateOutputModel.from_dict(data.get('model')) if data.get('model') else None,
        allowed=data.get('allowed'),
        model_decision=mapAiGatewayModelAccessEvaluateOutputModelDecision.from_dict(data.get('model_decision')) if data.get('model_decision') else None,
        providers=[mapAiGatewayModelAccessEvaluateOutputProviders.from_dict(item) for item in data.get('providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayModelAccessEvaluateQuery:
    token_id: str
    model: str


class mapAiGatewayModelAccessEvaluateQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayModelAccessEvaluateQuery:
        return AiGatewayModelAccessEvaluateQuery(
        token_id=data.get('token_id'),
        model=data.get('model')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayModelAccessEvaluateQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

