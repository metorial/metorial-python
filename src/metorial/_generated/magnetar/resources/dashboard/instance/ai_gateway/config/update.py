from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayConfigUpdateOutputSettingsContentLogging:
    retention_days: float
@dataclass
class DashboardInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels:
    enabled: bool
@dataclass
class DashboardInstanceAiGatewayConfigUpdateOutputSettingsFallbacks:
    enabled: bool
@dataclass
class DashboardInstanceAiGatewayConfigUpdateOutputSettingsClaude:
    background_model: Optional[str] = None
    safeguards_reviewer_model: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayConfigUpdateOutputSettings:
    content_logging: DashboardInstanceAiGatewayConfigUpdateOutputSettingsContentLogging
    metorial_models: DashboardInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels
    fallbacks: DashboardInstanceAiGatewayConfigUpdateOutputSettingsFallbacks
    claude: DashboardInstanceAiGatewayConfigUpdateOutputSettingsClaude
@dataclass
class DashboardInstanceAiGatewayConfigUpdateOutputPlanLimits:
    metric: str
    amount: float
    interval_seconds: float
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAiGatewayConfigUpdateOutputDisabled:
    since: datetime
    reason: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayConfigUpdateOutputBillingRestriction:
    since: datetime
    reason: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayConfigUpdateOutput:
    object: str
    log_retention_days: float
    settings: DashboardInstanceAiGatewayConfigUpdateOutputSettings
    plan_limits: List[DashboardInstanceAiGatewayConfigUpdateOutputPlanLimits]
    updated_at: datetime
    disabled: Optional[DashboardInstanceAiGatewayConfigUpdateOutputDisabled] = None
    billing_restriction: Optional[DashboardInstanceAiGatewayConfigUpdateOutputBillingRestriction] = None
    inference_url: Optional[str] = None


class mapDashboardInstanceAiGatewayConfigUpdateOutputSettingsContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateOutputSettingsContentLogging:
        return DashboardInstanceAiGatewayConfigUpdateOutputSettingsContentLogging(
        retention_days=data.get('retention_days')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateOutputSettingsContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels:
        return DashboardInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateOutputSettingsFallbacks:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateOutputSettingsFallbacks:
        return DashboardInstanceAiGatewayConfigUpdateOutputSettingsFallbacks(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateOutputSettingsFallbacks, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateOutputSettingsClaude:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateOutputSettingsClaude:
        return DashboardInstanceAiGatewayConfigUpdateOutputSettingsClaude(
        background_model=data.get('background_model'),
        safeguards_reviewer_model=data.get('safeguards_reviewer_model')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateOutputSettingsClaude, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateOutputSettings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateOutputSettings:
        return DashboardInstanceAiGatewayConfigUpdateOutputSettings(
        content_logging=mapDashboardInstanceAiGatewayConfigUpdateOutputSettingsContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None,
        metorial_models=mapDashboardInstanceAiGatewayConfigUpdateOutputSettingsMetorialModels.from_dict(data.get('metorial_models')) if data.get('metorial_models') else None,
        fallbacks=mapDashboardInstanceAiGatewayConfigUpdateOutputSettingsFallbacks.from_dict(data.get('fallbacks')) if data.get('fallbacks') else None,
        claude=mapDashboardInstanceAiGatewayConfigUpdateOutputSettingsClaude.from_dict(data.get('claude')) if data.get('claude') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateOutputSettings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateOutputPlanLimits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateOutputPlanLimits:
        return DashboardInstanceAiGatewayConfigUpdateOutputPlanLimits(
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval_seconds=data.get('interval_seconds'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateOutputPlanLimits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateOutputDisabled:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateOutputDisabled:
        return DashboardInstanceAiGatewayConfigUpdateOutputDisabled(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateOutputDisabled, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateOutputBillingRestriction:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateOutputBillingRestriction:
        return DashboardInstanceAiGatewayConfigUpdateOutputBillingRestriction(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateOutputBillingRestriction, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateOutput:
        return DashboardInstanceAiGatewayConfigUpdateOutput(
        object=data.get('object'),
        log_retention_days=data.get('log_retention_days'),
        settings=mapDashboardInstanceAiGatewayConfigUpdateOutputSettings.from_dict(data.get('settings')) if data.get('settings') else None,
        plan_limits=[mapDashboardInstanceAiGatewayConfigUpdateOutputPlanLimits.from_dict(item) for item in data.get('plan_limits', []) if item],
        disabled=mapDashboardInstanceAiGatewayConfigUpdateOutputDisabled.from_dict(data.get('disabled')) if data.get('disabled') else None,
        billing_restriction=mapDashboardInstanceAiGatewayConfigUpdateOutputBillingRestriction.from_dict(data.get('billing_restriction')) if data.get('billing_restriction') else None,
        inference_url=data.get('inference_url'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayConfigUpdateBodySettingsContentLogging:
    retention_days: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayConfigUpdateBodySettingsMetorialModels:
    enabled: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayConfigUpdateBodySettingsFallbacks:
    enabled: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayConfigUpdateBodySettingsClaude:
    background_model: Optional[str] = None
    safeguards_reviewer_model: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayConfigUpdateBodySettings:
    content_logging: Optional[DashboardInstanceAiGatewayConfigUpdateBodySettingsContentLogging] = None
    metorial_models: Optional[DashboardInstanceAiGatewayConfigUpdateBodySettingsMetorialModels] = None
    fallbacks: Optional[DashboardInstanceAiGatewayConfigUpdateBodySettingsFallbacks] = None
    claude: Optional[DashboardInstanceAiGatewayConfigUpdateBodySettingsClaude] = None
@dataclass
class DashboardInstanceAiGatewayConfigUpdateBody:
    log_retention_days: Optional[float] = None
    settings: Optional[DashboardInstanceAiGatewayConfigUpdateBodySettings] = None


class mapDashboardInstanceAiGatewayConfigUpdateBodySettingsContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateBodySettingsContentLogging:
        return DashboardInstanceAiGatewayConfigUpdateBodySettingsContentLogging(
        retention_days=data.get('retention_days')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateBodySettingsContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateBodySettingsMetorialModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateBodySettingsMetorialModels:
        return DashboardInstanceAiGatewayConfigUpdateBodySettingsMetorialModels(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateBodySettingsMetorialModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateBodySettingsFallbacks:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateBodySettingsFallbacks:
        return DashboardInstanceAiGatewayConfigUpdateBodySettingsFallbacks(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateBodySettingsFallbacks, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateBodySettingsClaude:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateBodySettingsClaude:
        return DashboardInstanceAiGatewayConfigUpdateBodySettingsClaude(
        background_model=data.get('background_model'),
        safeguards_reviewer_model=data.get('safeguards_reviewer_model')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateBodySettingsClaude, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateBodySettings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateBodySettings:
        return DashboardInstanceAiGatewayConfigUpdateBodySettings(
        content_logging=mapDashboardInstanceAiGatewayConfigUpdateBodySettingsContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None,
        metorial_models=mapDashboardInstanceAiGatewayConfigUpdateBodySettingsMetorialModels.from_dict(data.get('metorial_models')) if data.get('metorial_models') else None,
        fallbacks=mapDashboardInstanceAiGatewayConfigUpdateBodySettingsFallbacks.from_dict(data.get('fallbacks')) if data.get('fallbacks') else None,
        claude=mapDashboardInstanceAiGatewayConfigUpdateBodySettingsClaude.from_dict(data.get('claude')) if data.get('claude') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateBodySettings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigUpdateBody:
        return DashboardInstanceAiGatewayConfigUpdateBody(
        log_retention_days=data.get('log_retention_days'),
        settings=mapDashboardInstanceAiGatewayConfigUpdateBodySettings.from_dict(data.get('settings')) if data.get('settings') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

