from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayModelAccessUpdatePolicyOutput:
    object: str
    scope: str
    rule_count: float
    id: Optional[str] = None
    ruleset_id: Optional[str] = None
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None
    model_default: Optional[str] = None
    provider_default: Optional[str] = None
    updated_at: Optional[datetime] = None


class mapManagementInstanceAiGatewayModelAccessUpdatePolicyOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessUpdatePolicyOutput:
        return ManagementInstanceAiGatewayModelAccessUpdatePolicyOutput(
        object=data.get('object'),
        id=data.get('id'),
        scope=data.get('scope'),
        ruleset_id=data.get('ruleset_id'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default'),
        rule_count=data.get('rule_count'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessUpdatePolicyOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayModelAccessUpdatePolicyBody:
    scope: str
    token_id: Optional[str] = None
    consumer_id: Optional[str] = None
    ruleset_id: Optional[str] = None
    model_default: Optional[str] = None
    provider_default: Optional[str] = None


class mapManagementInstanceAiGatewayModelAccessUpdatePolicyBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayModelAccessUpdatePolicyBody:
        return ManagementInstanceAiGatewayModelAccessUpdatePolicyBody(
        scope=data.get('scope'),
        token_id=data.get('token_id'),
        consumer_id=data.get('consumer_id'),
        ruleset_id=data.get('ruleset_id'),
        model_default=data.get('model_default'),
        provider_default=data.get('provider_default')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayModelAccessUpdatePolicyBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

