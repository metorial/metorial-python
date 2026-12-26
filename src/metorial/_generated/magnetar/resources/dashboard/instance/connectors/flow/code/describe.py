from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceConnectorsFlowCodeDescribeOutputError:
    code: str
    message: str
    line: Optional[float] = None
    column: Optional[float] = None
@dataclass
class DashboardInstanceConnectorsFlowCodeDescribeOutput:
    object: str
    connector_id: str
    status: str
    manifest: Optional[Dict[str, Any]] = None
    error: Optional[DashboardInstanceConnectorsFlowCodeDescribeOutputError] = None


class mapDashboardInstanceConnectorsFlowCodeDescribeOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCodeDescribeOutputError:
        return DashboardInstanceConnectorsFlowCodeDescribeOutputError(
        code=data.get('code'),
        message=data.get('message'),
        line=data.get('line'),
        column=data.get('column')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCodeDescribeOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceConnectorsFlowCodeDescribeOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCodeDescribeOutput:
        return DashboardInstanceConnectorsFlowCodeDescribeOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        status=data.get('status'),
        manifest=data.get('manifest'),
        error=mapDashboardInstanceConnectorsFlowCodeDescribeOutputError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCodeDescribeOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceConnectorsFlowCodeDescribeBody:
    source: str


class mapDashboardInstanceConnectorsFlowCodeDescribeBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceConnectorsFlowCodeDescribeBody:
        return DashboardInstanceConnectorsFlowCodeDescribeBody(
        source=data.get('source')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceConnectorsFlowCodeDescribeBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

