from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerDeviceDetectionCatalogGetOutputToolsMaker:
    id: str
    name: str
@dataclass
class ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsMacos:
    config_dirs: List[str]
    apps: List[str]
    binaries: List[str]
    process_names: List[str]
@dataclass
class ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsWindows:
    config_dirs: List[str]
    apps: List[str]
    binaries: List[str]
    process_names: List[str]
@dataclass
class ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsLinux:
    config_dirs: List[str]
    apps: List[str]
    binaries: List[str]
    process_names: List[str]
@dataclass
class ConsumerDeviceDetectionCatalogGetOutputToolsPlatforms:
    macos: ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsMacos
    windows: ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsWindows
    linux: ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsLinux
@dataclass
class ConsumerDeviceDetectionCatalogGetOutputTools:
    key: str
    name: str
    description: str
    maker: ConsumerDeviceDetectionCatalogGetOutputToolsMaker
    surfaces: List[str]
    ide_extension_ids: List[str]
    platforms: ConsumerDeviceDetectionCatalogGetOutputToolsPlatforms
    website: Optional[str] = None
@dataclass
class ConsumerDeviceDetectionCatalogGetOutput:
    object: str
    schema: float
    version: str
    tools: List[ConsumerDeviceDetectionCatalogGetOutputTools]


class mapConsumerDeviceDetectionCatalogGetOutputToolsMaker:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDeviceDetectionCatalogGetOutputToolsMaker:
        return ConsumerDeviceDetectionCatalogGetOutputToolsMaker(
        id=data.get('id'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDeviceDetectionCatalogGetOutputToolsMaker, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDeviceDetectionCatalogGetOutputToolsPlatformsMacos:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsMacos:
        return ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsMacos(
        config_dirs=data.get('config_dirs', []),
        apps=data.get('apps', []),
        binaries=data.get('binaries', []),
        process_names=data.get('process_names', [])
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsMacos, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDeviceDetectionCatalogGetOutputToolsPlatformsWindows:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsWindows:
        return ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsWindows(
        config_dirs=data.get('config_dirs', []),
        apps=data.get('apps', []),
        binaries=data.get('binaries', []),
        process_names=data.get('process_names', [])
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsWindows, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDeviceDetectionCatalogGetOutputToolsPlatformsLinux:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsLinux:
        return ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsLinux(
        config_dirs=data.get('config_dirs', []),
        apps=data.get('apps', []),
        binaries=data.get('binaries', []),
        process_names=data.get('process_names', [])
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDeviceDetectionCatalogGetOutputToolsPlatformsLinux, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDeviceDetectionCatalogGetOutputToolsPlatforms:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDeviceDetectionCatalogGetOutputToolsPlatforms:
        return ConsumerDeviceDetectionCatalogGetOutputToolsPlatforms(
        macos=mapConsumerDeviceDetectionCatalogGetOutputToolsPlatformsMacos.from_dict(data.get('macos')) if data.get('macos') else None,
        windows=mapConsumerDeviceDetectionCatalogGetOutputToolsPlatformsWindows.from_dict(data.get('windows')) if data.get('windows') else None,
        linux=mapConsumerDeviceDetectionCatalogGetOutputToolsPlatformsLinux.from_dict(data.get('linux')) if data.get('linux') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDeviceDetectionCatalogGetOutputToolsPlatforms, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDeviceDetectionCatalogGetOutputTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDeviceDetectionCatalogGetOutputTools:
        return ConsumerDeviceDetectionCatalogGetOutputTools(
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description'),
        maker=mapConsumerDeviceDetectionCatalogGetOutputToolsMaker.from_dict(data.get('maker')) if data.get('maker') else None,
        website=data.get('website'),
        surfaces=data.get('surfaces', []),
        ide_extension_ids=data.get('ide_extension_ids', []),
        platforms=mapConsumerDeviceDetectionCatalogGetOutputToolsPlatforms.from_dict(data.get('platforms')) if data.get('platforms') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDeviceDetectionCatalogGetOutputTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerDeviceDetectionCatalogGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerDeviceDetectionCatalogGetOutput:
        return ConsumerDeviceDetectionCatalogGetOutput(
        object=data.get('object'),
        schema=data.get('schema'),
        version=data.get('version'),
        tools=[mapConsumerDeviceDetectionCatalogGetOutputTools.from_dict(item) for item in data.get('tools', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerDeviceDetectionCatalogGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

