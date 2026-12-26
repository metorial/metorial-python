from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayConfigUpdateOutputSettingsContentLogging:
    retention_days: float
@dataclass
class ManagementInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels:
    enabled: bool
@dataclass
class ManagementInstanceAiGatewayConfigUpdateOutputSettingsFallbacks:
    enabled: bool
@dataclass
class ManagementInstanceAiGatewayConfigUpdateOutputSettingsClaude:
    background_model: Optional[str] = None
    safeguards_reviewer_model: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayConfigUpdateOutputSettings:
    content_logging: ManagementInstanceAiGatewayConfigUpdateOutputSettingsContentLogging
    metorial_models: ManagementInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels
    fallbacks: ManagementInstanceAiGatewayConfigUpdateOutputSettingsFallbacks
    claude: ManagementInstanceAiGatewayConfigUpdateOutputSettingsClaude
@dataclass
class ManagementInstanceAiGatewayConfigUpdateOutputPlanLimits:
    metric: str
    amount: float
    interval_seconds: float
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAiGatewayConfigUpdateOutputDisabled:
    since: datetime
    reason: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayConfigUpdateOutputBillingRestriction:
    since: datetime
    reason: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayConfigUpdateOutput:
    object: str
    log_retention_days: float
    settings: ManagementInstanceAiGatewayConfigUpdateOutputSettings
    plan_limits: List[ManagementInstanceAiGatewayConfigUpdateOutputPlanLimits]
    updated_at: datetime
    disabled: Optional[ManagementInstanceAiGatewayConfigUpdateOutputDisabled] = None
    billing_restriction: Optional[ManagementInstanceAiGatewayConfigUpdateOutputBillingRestriction] = None
    inference_url: Optional[str] = None


class mapManagementInstanceAiGatewayConfigUpdateOutputSettingsContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateOutputSettingsContentLogging:
        return ManagementInstanceAiGatewayConfigUpdateOutputSettingsContentLogging(
        retention_days=data.get('retention_days')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateOutputSettingsContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels:
        return ManagementInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateOutputSettingsFallbacks:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateOutputSettingsFallbacks:
        return ManagementInstanceAiGatewayConfigUpdateOutputSettingsFallbacks(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateOutputSettingsFallbacks, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateOutputSettingsClaude:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateOutputSettingsClaude:
        return ManagementInstanceAiGatewayConfigUpdateOutputSettingsClaude(
        background_model=data.get('background_model'),
        safeguards_reviewer_model=data.get('safeguards_reviewer_model')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateOutputSettingsClaude, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateOutputSettings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateOutputSettings:
        return ManagementInstanceAiGatewayConfigUpdateOutputSettings(
        content_logging=mapManagementInstanceAiGatewayConfigUpdateOutputSettingsContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None,
        metorial_models=mapManagementInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels.from_dict(data.get('metorial_models')) if data.get('metorial_models') else None,
        fallbacks=mapManagementInstanceAiGatewayConfigUpdateOutputSettingsFallbacks.from_dict(data.get('fallbacks')) if data.get('fallbacks') else None,
        claude=mapManagementInstanceAiGatewayConfigUpdateOutputSettingsClaude.from_dict(data.get('claude')) if data.get('claude') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateOutputSettings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateOutputPlanLimits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateOutputPlanLimits:
        return ManagementInstanceAiGatewayConfigUpdateOutputPlanLimits(
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval_seconds=data.get('interval_seconds'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateOutputPlanLimits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateOutputDisabled:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateOutputDisabled:
        return ManagementInstanceAiGatewayConfigUpdateOutputDisabled(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateOutputDisabled, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateOutputBillingRestriction:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateOutputBillingRestriction:
        return ManagementInstanceAiGatewayConfigUpdateOutputBillingRestriction(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateOutputBillingRestriction, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateOutput:
        return ManagementInstanceAiGatewayConfigUpdateOutput(
        object=data.get('object'),
        log_retention_days=data.get('log_retention_days'),
        settings=mapManagementInstanceAiGatewayConfigUpdateOutputSettings.from_dict(data.get('settings')) if data.get('settings') else None,
        plan_limits=[mapManagementInstanceAiGatewayConfigUpdateOutputPlanLimits.from_dict(item) for item in data.get('plan_limits', []) if item],
        disabled=mapManagementInstanceAiGatewayConfigUpdateOutputDisabled.from_dict(data.get('disabled')) if data.get('disabled') else None,
        billing_restriction=mapManagementInstanceAiGatewayConfigUpdateOutputBillingRestriction.from_dict(data.get('billing_restriction')) if data.get('billing_restriction') else None,
        inference_url=data.get('inference_url'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayConfigUpdateBodySettingsContentLogging:
    retention_days: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayConfigUpdateBodySettingsMetorialModels:
    enabled: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayConfigUpdateBodySettingsFallbacks:
    enabled: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayConfigUpdateBodySettingsClaude:
    background_model: Optional[str] = None
    safeguards_reviewer_model: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayConfigUpdateBodySettings:
    content_logging: Optional[ManagementInstanceAiGatewayConfigUpdateBodySettingsContentLogging] = None
    metorial_models: Optional[ManagementInstanceAiGatewayConfigUpdateBodySettingsMetorialModels] = None
    fallbacks: Optional[ManagementInstanceAiGatewayConfigUpdateBodySettingsFallbacks] = None
    claude: Optional[ManagementInstanceAiGatewayConfigUpdateBodySettingsClaude] = None
@dataclass
class ManagementInstanceAiGatewayConfigUpdateBody:
    log_retention_days: Optional[float] = None
    settings: Optional[ManagementInstanceAiGatewayConfigUpdateBodySettings] = None


class mapManagementInstanceAiGatewayConfigUpdateBodySettingsContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateBodySettingsContentLogging:
        return ManagementInstanceAiGatewayConfigUpdateBodySettingsContentLogging(
        retention_days=data.get('retention_days')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateBodySettingsContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateBodySettingsMetorialModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateBodySettingsMetorialModels:
        return ManagementInstanceAiGatewayConfigUpdateBodySettingsMetorialModels(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateBodySettingsMetorialModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateBodySettingsFallbacks:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateBodySettingsFallbacks:
        return ManagementInstanceAiGatewayConfigUpdateBodySettingsFallbacks(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateBodySettingsFallbacks, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateBodySettingsClaude:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateBodySettingsClaude:
        return ManagementInstanceAiGatewayConfigUpdateBodySettingsClaude(
        background_model=data.get('background_model'),
        safeguards_reviewer_model=data.get('safeguards_reviewer_model')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateBodySettingsClaude, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateBodySettings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateBodySettings:
        return ManagementInstanceAiGatewayConfigUpdateBodySettings(
        content_logging=mapManagementInstanceAiGatewayConfigUpdateBodySettingsContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None,
        metorial_models=mapManagementInstanceAiGatewayConfigUpdateBodySettingsMetorialModels.from_dict(data.get('metorial_models')) if data.get('metorial_models') else None,
        fallbacks=mapManagementInstanceAiGatewayConfigUpdateBodySettingsFallbacks.from_dict(data.get('fallbacks')) if data.get('fallbacks') else None,
        claude=mapManagementInstanceAiGatewayConfigUpdateBodySettingsClaude.from_dict(data.get('claude')) if data.get('claude') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateBodySettings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigUpdateBody:
        return ManagementInstanceAiGatewayConfigUpdateBody(
        log_retention_days=data.get('log_retention_days'),
        settings=mapManagementInstanceAiGatewayConfigUpdateBodySettings.from_dict(data.get('settings')) if data.get('settings') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

