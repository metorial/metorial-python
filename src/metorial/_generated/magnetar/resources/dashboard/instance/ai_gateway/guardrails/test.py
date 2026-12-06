from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayGuardrailsTestOutputMatches:
    check: str
    type: str
    action: str
    start: float
    end: float
@dataclass
class DashboardInstanceAiGatewayGuardrailsTestOutput:
    object: str
    blocked: bool
    matches: List[DashboardInstanceAiGatewayGuardrailsTestOutputMatches]
    redacted_text: str
    truncated: bool


class mapDashboardInstanceAiGatewayGuardrailsTestOutputMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayGuardrailsTestOutputMatches:
        return DashboardInstanceAiGatewayGuardrailsTestOutputMatches(
        check=data.get('check'),
        type=data.get('type'),
        action=data.get('action'),
        start=data.get('start'),
        end=data.get('end')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayGuardrailsTestOutputMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayGuardrailsTestOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayGuardrailsTestOutput:
        return DashboardInstanceAiGatewayGuardrailsTestOutput(
        object=data.get('object'),
        blocked=data.get('blocked'),
        matches=[mapDashboardInstanceAiGatewayGuardrailsTestOutputMatches.from_dict(item) for item in data.get('matches', []) if item],
        redacted_text=data.get('redacted_text'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayGuardrailsTestOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayGuardrailsTestBodyPolicyPii:
    input: str
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class DashboardInstanceAiGatewayGuardrailsTestBodyPolicySecrets:
    input: str
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms:
    input: str
    terms: List[str]
    output: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayGuardrailsTestBodyPolicy:
    pii: Optional[DashboardInstanceAiGatewayGuardrailsTestBodyPolicyPii] = None
    secrets: Optional[DashboardInstanceAiGatewayGuardrailsTestBodyPolicySecrets] = None
    blocked_terms: Optional[DashboardInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms] = None
@dataclass
class DashboardInstanceAiGatewayGuardrailsTestBody:
    text: str
    policy: Optional[DashboardInstanceAiGatewayGuardrailsTestBodyPolicy] = None


class mapDashboardInstanceAiGatewayGuardrailsTestBodyPolicyPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayGuardrailsTestBodyPolicyPii:
        return DashboardInstanceAiGatewayGuardrailsTestBodyPolicyPii(
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayGuardrailsTestBodyPolicyPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayGuardrailsTestBodyPolicySecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayGuardrailsTestBodyPolicySecrets:
        return DashboardInstanceAiGatewayGuardrailsTestBodyPolicySecrets(
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayGuardrailsTestBodyPolicySecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms:
        return DashboardInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms(
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', [])
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayGuardrailsTestBodyPolicy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayGuardrailsTestBodyPolicy:
        return DashboardInstanceAiGatewayGuardrailsTestBodyPolicy(
        pii=mapDashboardInstanceAiGatewayGuardrailsTestBodyPolicyPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapDashboardInstanceAiGatewayGuardrailsTestBodyPolicySecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapDashboardInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayGuardrailsTestBodyPolicy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayGuardrailsTestBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayGuardrailsTestBody:
        return DashboardInstanceAiGatewayGuardrailsTestBody(
        text=data.get('text'),
        policy=mapDashboardInstanceAiGatewayGuardrailsTestBodyPolicy.from_dict(data.get('policy')) if data.get('policy') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayGuardrailsTestBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

