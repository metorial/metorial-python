from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardOrganizationsTelemetryExportDestinationsTestOutputError:
    code: str
    message: str
    http_status_code: Optional[float] = None
@dataclass
class DashboardOrganizationsTelemetryExportDestinationsTestOutput:
    object: str
    destination_id: str
    success: bool
    error: Optional[DashboardOrganizationsTelemetryExportDestinationsTestOutputError] = None


class mapDashboardOrganizationsTelemetryExportDestinationsTestOutputError:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsTestOutputError:
        return DashboardOrganizationsTelemetryExportDestinationsTestOutputError(
        code=data.get('code'),
        message=data.get('message'),
        http_status_code=data.get('http_status_code')
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsTestOutputError, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardOrganizationsTelemetryExportDestinationsTestOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardOrganizationsTelemetryExportDestinationsTestOutput:
        return DashboardOrganizationsTelemetryExportDestinationsTestOutput(
        object=data.get('object'),
        destination_id=data.get('destination_id'),
        success=data.get('success'),
        error=mapDashboardOrganizationsTelemetryExportDestinationsTestOutputError.from_dict(data.get('error')) if data.get('error') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardOrganizationsTelemetryExportDestinationsTestOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

