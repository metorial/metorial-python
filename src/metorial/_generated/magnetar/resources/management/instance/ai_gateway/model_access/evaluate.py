from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelLab:
    slug: str
    name: str
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModel:
    slug: str
    name: str
    lab: ManagementInstanceAiGatewayModelAccessEvaluateOutputModelLab
    family_slug: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule:
    id: str
    target: ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget
    effect: str
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule] = None
    default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule:
    id: str
    target: ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule] = None
    default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule:
    id: str
    target: ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule] = None
    default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecision:
    allowed: bool
    enforced: bool
    steps: List[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps]
    decided_by: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy] = None
    blocked_by: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule:
    id: str
    target: ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget
    effect: str
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule] = None
    default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule:
    id: str
    target: ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule] = None
    default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget:
    kind: str
    slug: str
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule:
    id: str
    target: ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget
    effect: str
    enforced: bool
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy:
    policy_id: str
    ruleset_id: str
    tier: str
    allowed: Optional[bool] = None
    rule: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule] = None
    default: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutputProviders:
    slug: str
    name: str
    allowed: bool
    enforced: bool
    steps: List[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps]
    decided_by: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy] = None
    blocked_by: Optional[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy] = None
@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateOutput:
    object: str
    model: ManagementInstanceAiGatewayModelAccessEvaluateOutputModel
    allowed: bool
    model_decision: ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecision
    providers: List[ManagementInstanceAiGatewayModelAccessEvaluateOutputProviders]


class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelLab:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelLab:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelLab(
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelLab, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModel:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModel(
        slug=data.get('slug'),
        name=data.get('name'),
        family_slug=data.get('family_slug'),
        lab=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelLab.from_dict(data.get('lab')) if data.get('lab') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule(
        id=data.get('id'),
        target=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionStepsRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule(
        id=data.get('id'),
        target=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule(
        id=data.get('id'),
        target=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecision:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecision:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecision(
        allowed=data.get('allowed'),
        enforced=data.get('enforced'),
        steps=[mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionSteps.from_dict(item) for item in data.get('steps', []) if item],
        decided_by=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionDecidedBy.from_dict(data.get('decided_by')) if data.get('decided_by') else None,
        blocked_by=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecisionBlockedBy.from_dict(data.get('blocked_by')) if data.get('blocked_by') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecision, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule(
        id=data.get('id'),
        target=mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersStepsRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule(
        id=data.get('id'),
        target=mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget(
        kind=data.get('kind'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule(
        id=data.get('id'),
        target=mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRuleTarget.from_dict(data.get('target')) if data.get('target') else None,
        effect=data.get('effect'),
        enforced=data.get('enforced')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy(
        policy_id=data.get('policy_id'),
        ruleset_id=data.get('ruleset_id'),
        tier=data.get('tier'),
        allowed=data.get('allowed'),
        rule=mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedByRule.from_dict(data.get('rule')) if data.get('rule') else None,
        default=data.get('default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutputProviders:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutputProviders:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutputProviders(
        slug=data.get('slug'),
        name=data.get('name'),
        allowed=data.get('allowed'),
        enforced=data.get('enforced'),
        steps=[mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersSteps.from_dict(item) for item in data.get('steps', []) if item],
        decided_by=mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersDecidedBy.from_dict(data.get('decided_by')) if data.get('decided_by') else None,
        blocked_by=mapManagementInstanceAiGatewayModelAccessEvaluateOutputProvidersBlockedBy.from_dict(data.get('blocked_by')) if data.get('blocked_by') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutputProviders, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayModelAccessEvaluateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateOutput:
        return ManagementInstanceAiGatewayModelAccessEvaluateOutput(
        object=data.get('object'),
        model=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModel.from_dict(data.get('model')) if data.get('model') else None,
        allowed=data.get('allowed'),
        model_decision=mapManagementInstanceAiGatewayModelAccessEvaluateOutputModelDecision.from_dict(data.get('model_decision')) if data.get('model_decision') else None,
        providers=[mapManagementInstanceAiGatewayModelAccessEvaluateOutputProviders.from_dict(item) for item in data.get('providers', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayModelAccessEvaluateQuery:
    token_id: str
    model: str


class mapManagementInstanceAiGatewayModelAccessEvaluateQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessEvaluateQuery:
        return ManagementInstanceAiGatewayModelAccessEvaluateQuery(
        token_id=data.get('token_id'),
        model=data.get('model')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessEvaluateQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

