from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowCommitsGetOutputVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsFlowCommitsGetOutputPreviousVersion:
    object: str
    id: str
    index: float
    audience_ids: List[str]
    created_at: datetime
@dataclass
class DashboardInstanceConnectorsFlowCommitsGetOutput:
    object: str
    id: str
    connector_id: str
    type: str
    status: str
    created_at: datetime
    message: Optional[str] = None
    version: Optional[DashboardInstanceConnectorsFlowCommitsGetOutputVersion] = None
    previous_version: Optional[DashboardInstanceConnectorsFlowCommitsGetOutputPreviousVersion] = None
    created_by_actor_id: Optional[str] = None
    completed_at: Optional[datetime] = None


class mapDashboardInstanceConnectorsFlowCommitsGetOutputVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCommitsGetOutputVersion:
        return DashboardInstanceConnectorsFlowCommitsGetOutputVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCommitsGetOutputVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowCommitsGetOutputPreviousVersion:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCommitsGetOutputPreviousVersion:
        return DashboardInstanceConnectorsFlowCommitsGetOutputPreviousVersion(
        object=data.get('object'),
        id=data.get('id'),
        index=data.get('index'),
        audience_ids=data.get('audience_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCommitsGetOutputPreviousVersion, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowCommitsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCommitsGetOutput:
        return DashboardInstanceConnectorsFlowCommitsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        connector_id=data.get('connector_id'),
        type=data.get('type'),
        status=data.get('status'),
        message=data.get('message'),
        version=mapDashboardInstanceConnectorsFlowCommitsGetOutputVersion.from_dict(data.get('version')) if data.get('version') else None,
        previous_version=mapDashboardInstanceConnectorsFlowCommitsGetOutputPreviousVersion.from_dict(data.get('previous_version')) if data.get('previous_version') else None,
        created_by_actor_id=data.get('created_by_actor_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        completed_at=datetime.fromisoformat(data.get('completed_at').replace('Z', '+00:00')) if data.get('completed_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCommitsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

