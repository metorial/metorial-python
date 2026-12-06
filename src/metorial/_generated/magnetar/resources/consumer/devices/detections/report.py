from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerDevicesDetectionsReportOutputDetections:
    object: str
    id: str
    tool_key: str
    tool_name: str
    state: str
    confidence: str
    signal_kinds: List[str]
    stale: bool
    first_seen_at: datetime
    last_seen_at: datetime
    version: Optional[str] = None
@dataclass
class ConsumerDevicesDetectionsReportOutput:
    object: str
    consumer_device_id: str
    applied: bool
    catalog_version: str
    detections: List[ConsumerDevicesDetectionsReportOutputDetections]
    seq: Optional[float] = None


class mapConsumerDevicesDetectionsReportOutputDetections:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesDetectionsReportOutputDetections:
        return ConsumerDevicesDetectionsReportOutputDetections(
        object=data.get('object'),
        id=data.get('id'),
        tool_key=data.get('tool_key'),
        tool_name=data.get('tool_name'),
        state=data.get('state'),
        confidence=data.get('confidence'),
        signal_kinds=data.get('signal_kinds', []),
        version=data.get('version'),
        stale=data.get('stale'),
        first_seen_at=datetime.fromisoformat(data.get('first_seen_at').replace('Z', '+00:00')) if data.get('first_seen_at') else None,
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesDetectionsReportOutputDetections, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesDetectionsReportOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesDetectionsReportOutput:
        return ConsumerDevicesDetectionsReportOutput(
        object=data.get('object'),
        consumer_device_id=data.get('consumer_device_id'),
        applied=data.get('applied'),
        seq=data.get('seq'),
        catalog_version=data.get('catalog_version'),
        detections=[mapConsumerDevicesDetectionsReportOutputDetections.from_dict(item) for item in data.get('detections', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesDetectionsReportOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerDevicesDetectionsReportBodyFindings:
    tool_key: str
    state: str
    confidence: str
    signal_kinds: List[str]
    version: Optional[str] = None
@dataclass
class ConsumerDevicesDetectionsReportBody:
    seq: float
    generated_at: datetime
    findings: List[ConsumerDevicesDetectionsReportBodyFindings]
    catalog_version: Optional[str] = None


class mapConsumerDevicesDetectionsReportBodyFindings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesDetectionsReportBodyFindings:
        return ConsumerDevicesDetectionsReportBodyFindings(
        tool_key=data.get('tool_key'),
        state=data.get('state'),
        confidence=data.get('confidence'),
        signal_kinds=data.get('signal_kinds', []),
        version=data.get('version')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesDetectionsReportBodyFindings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDevicesDetectionsReportBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDevicesDetectionsReportBody:
        return ConsumerDevicesDetectionsReportBody(
        seq=data.get('seq'),
        generated_at=datetime.fromisoformat(data.get('generated_at').replace('Z', '+00:00')) if data.get('generated_at') else None,
        catalog_version=data.get('catalog_version'),
        findings=[mapConsumerDevicesDetectionsReportBodyFindings.from_dict(item) for item in data.get('findings', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDevicesDetectionsReportBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

