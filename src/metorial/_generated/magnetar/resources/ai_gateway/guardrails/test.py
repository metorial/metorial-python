from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayGuardrailsTestOutputMatches:
    check: str
    type: str
    action: str
    start: float
    end: float
@dataclass
class AiGatewayGuardrailsTestOutput:
    object: str
    blocked: bool
    matches: List[AiGatewayGuardrailsTestOutputMatches]
    redacted_text: str
    truncated: bool


class mapAiGatewayGuardrailsTestOutputMatches:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayGuardrailsTestOutputMatches:
        return AiGatewayGuardrailsTestOutputMatches(
        check=data.get('check'),
        type=data.get('type'),
        action=data.get('action'),
        start=data.get('start'),
        end=data.get('end')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayGuardrailsTestOutputMatches, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayGuardrailsTestOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayGuardrailsTestOutput:
        return AiGatewayGuardrailsTestOutput(
        object=data.get('object'),
        blocked=data.get('blocked'),
        matches=[mapAiGatewayGuardrailsTestOutputMatches.from_dict(item) for item in data.get('matches', []) if item],
        redacted_text=data.get('redacted_text'),
        truncated=data.get('truncated')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayGuardrailsTestOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayGuardrailsTestBodyPolicyPii:
    input: str
    output: Optional[str] = None
    types: Optional[List[str]] = None
@dataclass
class AiGatewayGuardrailsTestBodyPolicySecrets:
    input: str
    output: Optional[str] = None
@dataclass
class AiGatewayGuardrailsTestBodyPolicyBlockedTerms:
    input: str
    terms: List[str]
    output: Optional[str] = None
@dataclass
class AiGatewayGuardrailsTestBodyPolicy:
    pii: Optional[AiGatewayGuardrailsTestBodyPolicyPii] = None
    secrets: Optional[AiGatewayGuardrailsTestBodyPolicySecrets] = None
    blocked_terms: Optional[AiGatewayGuardrailsTestBodyPolicyBlockedTerms] = None
@dataclass
class AiGatewayGuardrailsTestBody:
    text: str
    policy: Optional[AiGatewayGuardrailsTestBodyPolicy] = None


class mapAiGatewayGuardrailsTestBodyPolicyPii:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayGuardrailsTestBodyPolicyPii:
        return AiGatewayGuardrailsTestBodyPolicyPii(
        input=data.get('input'),
        output=data.get('output'),
        types=data.get('types', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayGuardrailsTestBodyPolicyPii, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayGuardrailsTestBodyPolicySecrets:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayGuardrailsTestBodyPolicySecrets:
        return AiGatewayGuardrailsTestBodyPolicySecrets(
        input=data.get('input'),
        output=data.get('output')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayGuardrailsTestBodyPolicySecrets, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayGuardrailsTestBodyPolicyBlockedTerms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayGuardrailsTestBodyPolicyBlockedTerms:
        return AiGatewayGuardrailsTestBodyPolicyBlockedTerms(
        input=data.get('input'),
        output=data.get('output'),
        terms=data.get('terms', [])
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayGuardrailsTestBodyPolicyBlockedTerms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayGuardrailsTestBodyPolicy:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayGuardrailsTestBodyPolicy:
        return AiGatewayGuardrailsTestBodyPolicy(
        pii=mapAiGatewayGuardrailsTestBodyPolicyPii.from_dict(data.get('pii')) if data.get('pii') else None,
        secrets=mapAiGatewayGuardrailsTestBodyPolicySecrets.from_dict(data.get('secrets')) if data.get('secrets') else None,
        blocked_terms=mapAiGatewayGuardrailsTestBodyPolicyBlockedTerms.from_dict(data.get('blocked_terms')) if data.get('blocked_terms') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayGuardrailsTestBodyPolicy, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayGuardrailsTestBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayGuardrailsTestBody:
        return AiGatewayGuardrailsTestBody(
        text=data.get('text'),
        policy=mapAiGatewayGuardrailsTestBodyPolicy.from_dict(data.get('policy')) if data.get('policy') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayGuardrailsTestBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

