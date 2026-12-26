from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceConnectorsFlowCodeDescribeOutputError:
    code: str
    message: str
    line: Optional[float] = None
    column: Optional[float] = None
@dataclass
class ManagementInstanceConnectorsFlowCodeDescribeOutput:
    object: str
    connector_id: str
    status: str
    manifest: Optional[Dict[str, Any]] = None
    error: Optional[ManagementInstanceConnectorsFlowCodeDescribeOutputError] = None


class mapManagementInstanceConnectorsFlowCodeDescribeOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCodeDescribeOutputError:
        return ManagementInstanceConnectorsFlowCodeDescribeOutputError(
        code=data.get('code'),
        message=data.get('message'),
        line=data.get('line'),
        column=data.get('column')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCodeDescribeOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceConnectorsFlowCodeDescribeOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCodeDescribeOutput:
        return ManagementInstanceConnectorsFlowCodeDescribeOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        status=data.get('status'),
        manifest=data.get('manifest'),
        error=mapManagementInstanceConnectorsFlowCodeDescribeOutputError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCodeDescribeOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceConnectorsFlowCodeDescribeBody:
    source: str


class mapManagementInstanceConnectorsFlowCodeDescribeBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceConnectorsFlowCodeDescribeBody:
        return ManagementInstanceConnectorsFlowCodeDescribeBody(
        source=data.get('source')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceConnectorsFlowCodeDescribeBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

