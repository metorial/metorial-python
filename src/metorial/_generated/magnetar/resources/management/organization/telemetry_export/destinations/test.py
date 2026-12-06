from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementOrganizationTelemetryExportDestinationsTestOutputError:
    code: str
    message: str
    http_status_code: Optional[float] = None
@dataclass
class ManagementOrganizationTelemetryExportDestinationsTestOutput:
    object: str
    destination_id: str
    success: bool
    error: Optional[ManagementOrganizationTelemetryExportDestinationsTestOutputError] = None


class mapManagementOrganizationTelemetryExportDestinationsTestOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsTestOutputError:
        return ManagementOrganizationTelemetryExportDestinationsTestOutputError(
        code=data.get('code'),
        message=data.get('message'),
        http_status_code=data.get('http_status_code')
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsTestOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementOrganizationTelemetryExportDestinationsTestOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementOrganizationTelemetryExportDestinationsTestOutput:
        return ManagementOrganizationTelemetryExportDestinationsTestOutput(
        object=data.get('object'),
        destination_id=data.get('destination_id'),
        success=data.get('success'),
        error=mapManagementOrganizationTelemetryExportDestinationsTestOutputError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementOrganizationTelemetryExportDestinationsTestOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

