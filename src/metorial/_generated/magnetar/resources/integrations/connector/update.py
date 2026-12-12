from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class IntegrationsConnectorUpdateOutput:
    object: str
    integration_id: str
    status: str
    allow_personal_connections: bool
    created_at: datetime
    updated_at: datetime


class mapIntegrationsConnectorUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorUpdateOutput:
        return IntegrationsConnectorUpdateOutput(
        object=data.get('object'),
        integration_id=data.get('integration_id'),
        status=data.get('status'),
        allow_personal_connections=data.get('allow_personal_connections'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class IntegrationsConnectorUpdateBody:
    allow_personal_connections: Optional[bool] = None


class mapIntegrationsConnectorUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> IntegrationsConnectorUpdateBody:
        return IntegrationsConnectorUpdateBody(
        allow_personal_connections=data.get('allow_personal_connections')
        )

    @staticmethod
    def to_dict(value: Union[IntegrationsConnectorUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

