from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsFlowCommitsGetOutputVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ManagementInstanceConnectorsFlowCommitsGetOutputPreviousVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class ManagementInstanceConnectorsFlowCommitsGetOutput:
    object: str
    id: str
    connector_id: str
    type: str
    status: str
    created_at: datetime
    message: Optional[str] = None
    version: Optional[ManagementInstanceConnectorsFlowCommitsGetOutputVersion] = None
    previous_version: Optional[ManagementInstanceConnectorsFlowCommitsGetOutputPreviousVersion] = None
    created_by_actor_id: Optional[str] = None
    completed_at: Optional[datetime] = None


class mapManagementInstanceConnectorsFlowCommitsGetOutputVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCommitsGetOutputVersion:
        return ManagementInstanceConnectorsFlowCommitsGetOutputVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCommitsGetOutputVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowCommitsGetOutputPreviousVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCommitsGetOutputPreviousVersion:
        return ManagementInstanceConnectorsFlowCommitsGetOutputPreviousVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCommitsGetOutputPreviousVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowCommitsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCommitsGetOutput:
        return ManagementInstanceConnectorsFlowCommitsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        type=data.get('type'),
        status=data.get('status'),
        message=data.get('message'),
        version=mapManagementInstanceConnectorsFlowCommitsGetOutputVersion.from_dict(data.get('version')) if data.get('version') else None,
        previous_version=mapManagementInstanceConnectorsFlowCommitsGetOutputPreviousVersion.from_dict(data.get('previous_version')) if data.get('previous_version') else None,
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCommitsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

