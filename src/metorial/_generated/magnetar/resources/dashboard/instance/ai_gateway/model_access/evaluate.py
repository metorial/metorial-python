from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelLab:
    slug: str
    name: str
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModel:
    slug: str
    name: str
    lab: DashboardInstanceAiGatewayModelAccessEvaluateOutputModelLab
    family_slug: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule:
    id: str
    target: DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget
    effect: str
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule] = None
    default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule:
    id: str
    target: DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule] = None
    default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule:
    id: str
    target: DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule] = None
    default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecision:
    allowed: bool
    enforced: bool
    steps: List[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps]
    decided_by: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy] = None
    blocked_by: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule:
    id: str
    target: DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget
    effect: str
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule] = None
    default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule:
    id: str
    target: DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule] = None
    default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget:
    kind: str
    slug: str
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule:
    id: str
    target: DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule] = None
    default: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutputProviders:
    slug: str
    name: str
    allowed: bool
    enforced: bool
    steps: List[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps]
    decided_by: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy] = None
    blocked_by: Optional[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy] = None
@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateOutput:
    object: str
    model: DashboardInstanceAiGatewayModelAccessEvaluateOutputModel
    allowed: bool
    model_decision: DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecision
    providers: List[DashboardInstanceAiGatewayModelAccessEvaluateOutputProviders]


class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelLab:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelLab:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelLab(
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelLab, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModel:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModel(
        slug=data.get('slug'),
        name=data.get('name'),
        family_slug=data.get('family_slug'),
        lab=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelLab.from_dict(data.get('lab')) if data.get('lab') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule(
        id=data.get('id'),
        target=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule(
        id=data.get('id'),
        target=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule(
        id=data.get('id'),
        target=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecision:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecision(
        allowed=data.get('allowed'),
        enforced=data.get('enforced'),
        steps=[mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps.from_dict(item) for item in data.get('steps', []) if item],
        decided_by=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy.from_dict(data.get('decided_by')) if data.get('decided_by') else None,
        blocked_by=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy.from_dict(data.get('blocked_by')) if data.get('blocked_by') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule(
        id=data.get('id'),
        target=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule(
        id=data.get('id'),
        target=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule(
        id=data.get('id'),
        target=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutputProviders:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutputProviders(
        slug=data.get('slug'),
        name=data.get('name'),
        allowed=data.get('allowed'),
        enforced=data.get('enforced'),
        steps=[mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps.from_dict(item) for item in data.get('steps', []) if item],
        decided_by=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy.from_dict(data.get('decided_by')) if data.get('decided_by') else None,
        blocked_by=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy.from_dict(data.get('blocked_by')) if data.get('blocked_by') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutputProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayModelAccessEvaluateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateOutput:
        return DashboardInstanceAiGatewayModelAccessEvaluateOutput(
        object=data.get('object'),
        model=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModel.from_dict(data.get('model')) if data.get('model') else None,
        allowed=data.get('allowed'),
        model_decision=mapDashboardInstanceAiGatewayModelAccessEvaluateOutputModelDecision.from_dict(data.get('model_decision')) if data.get('model_decision') else None,
        providers=[mapDashboardInstanceAiGatewayModelAccessEvaluateOutputProviders.from_dict(item) for item in data.get('providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayModelAccessEvaluateQuery:
    token_id: str
    model: str


class mapDashboardInstanceAiGatewayModelAccessEvaluateQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayModelAccessEvaluateQuery:
        return DashboardInstanceAiGatewayModelAccessEvaluateQuery(
        token_id=data.get('token_id'),
        model=data.get('model')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayModelAccessEvaluateQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

