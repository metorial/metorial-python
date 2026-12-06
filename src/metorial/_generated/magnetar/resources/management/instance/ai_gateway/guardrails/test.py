from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayGuardrailsTestOutputMatches:
    check: str
    type: str
    action: str
    start: float
    end: float
@dataclass
class ManagementInstanceAiGatewayGuardrailsTestOutput:
    object: str
    blocked: bool
    matches: List[ManagementInstanceAiGatewayGuardrailsTestOutputMatches]
    redacted_text: str
    truncated: bool


class mapManagementInstanceAiGatewayGuardrailsTestOutputMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayGuardrailsTestOutputMatches:
        return ManagementInstanceAiGatewayGuardrailsTestOutputMatches(
        check=data.get('check'),
        type=data.get('type'),
        action=data.get('action'),
        start=data.get('start'),
        end=data.get('end')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayGuardrailsTestOutputMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayGuardrailsTestOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayGuardrailsTestOutput:
        return ManagementInstanceAiGatewayGuardrailsTestOutput(
        object=data.get('object'),
        blocked=data.get('blocked'),
        matches=[mapManagementInstanceAiGatewayGuardrailsTestOutputMatches.from_dict(item) for item in data.get('matches', []) if item],
        redacted_text=data.get('redacted_text'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayGuardrailsTestOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayGuardrailsTestBodyPolicyPii:
    input: str
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class ManagementInstanceAiGatewayGuardrailsTestBodyPolicySecrets:
    input: str
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms:
    input: str
    terms: List[str]
    output: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayGuardrailsTestBodyPolicy:
    pii: Optional[ManagementInstanceAiGatewayGuardrailsTestBodyPolicyPii] = None
    secrets: Optional[ManagementInstanceAiGatewayGuardrailsTestBodyPolicySecrets] = None
    blocked_terms: Optional[ManagementInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms] = None
@dataclass
class ManagementInstanceAiGatewayGuardrailsTestBody:
    text: str
    policy: Optional[ManagementInstanceAiGatewayGuardrailsTestBodyPolicy] = None


class mapManagementInstanceAiGatewayGuardrailsTestBodyPolicyPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayGuardrailsTestBodyPolicyPii:
        return ManagementInstanceAiGatewayGuardrailsTestBodyPolicyPii(
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayGuardrailsTestBodyPolicyPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayGuardrailsTestBodyPolicySecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayGuardrailsTestBodyPolicySecrets:
        return ManagementInstanceAiGatewayGuardrailsTestBodyPolicySecrets(
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayGuardrailsTestBodyPolicySecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms:
        return ManagementInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms(
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', [])
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayGuardrailsTestBodyPolicy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayGuardrailsTestBodyPolicy:
        return ManagementInstanceAiGatewayGuardrailsTestBodyPolicy(
        pii=mapManagementInstanceAiGatewayGuardrailsTestBodyPolicyPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapManagementInstanceAiGatewayGuardrailsTestBodyPolicySecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapManagementInstanceAiGatewayGuardrailsTestBodyPolicyBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayGuardrailsTestBodyPolicy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayGuardrailsTestBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayGuardrailsTestBody:
        return ManagementInstanceAiGatewayGuardrailsTestBody(
        text=data.get('text'),
        policy=mapManagementInstanceAiGatewayGuardrailsTestBodyPolicy.from_dict(data.get('policy')) if data.get('policy') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayGuardrailsTestBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

