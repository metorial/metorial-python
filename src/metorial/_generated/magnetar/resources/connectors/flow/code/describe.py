from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConnectorsFlowCodeDescribeOutputError:
    code: str
    message: str
    line: Optional[float] = None
    column: Optional[float] = None
@dataclass
class ConnectorsFlowCodeDescribeOutput:
    object: str
    connector_id: str
    status: str
    manifest: Optional[Dict[str, Any]] = None
    error: Optional[ConnectorsFlowCodeDescribeOutputError] = None


class mapConnectorsFlowCodeDescribeOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowCodeDescribeOutputError:
        return ConnectorsFlowCodeDescribeOutputError(
        code=data.get('code'),
        message=data.get('message'),
        line=data.get('line'),
        column=data.get('column')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowCodeDescribeOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConnectorsFlowCodeDescribeOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowCodeDescribeOutput:
        return ConnectorsFlowCodeDescribeOutput(
        object=data.get('object'),
        connector_id=data.get('connector_id'),
        status=data.get('status'),
        manifest=data.get('manifest'),
        error=mapConnectorsFlowCodeDescribeOutputError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowCodeDescribeOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConnectorsFlowCodeDescribeBody:
    source: str


class mapConnectorsFlowCodeDescribeBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConnectorsFlowCodeDescribeBody:
        return ConnectorsFlowCodeDescribeBody(
        source=data.get('source')
        )

    @staticmethod
    def to_dict(value: Union[ConnectorsFlowCodeDescribeBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

