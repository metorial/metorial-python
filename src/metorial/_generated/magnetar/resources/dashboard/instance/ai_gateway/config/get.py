from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayConfigGetOutputSettingsContentLogging:
    retention_days: float
@dataclass
class DashboardInstanceAiGatewayConfigGetOutputSettingsMetorialModels:
    enabled: bool
@dataclass
class DashboardInstanceAiGatewayConfigGetOutputSettingsFallbacks:
    enabled: bool
@dataclass
class DashboardInstanceAiGatewayConfigGetOutputSettingsClaude:
    background_model: Optional[str] = None
    safeguards_reviewer_model: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayConfigGetOutputSettings:
    content_logging: DashboardInstanceAiGatewayConfigGetOutputSettingsContentLogging
    metorial_models: DashboardInstanceAiGatewayConfigGetOutputSettingsMetorialModels
    fallbacks: DashboardInstanceAiGatewayConfigGetOutputSettingsFallbacks
    claude: DashboardInstanceAiGatewayConfigGetOutputSettingsClaude
@dataclass
class DashboardInstanceAiGatewayConfigGetOutputPlanLimits:
    metric: str
    amount: float
    interval_seconds: float
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class DashboardInstanceAiGatewayConfigGetOutputDisabled:
    since: datetime
    reason: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayConfigGetOutputBillingRestriction:
    since: datetime
    reason: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayConfigGetOutput:
    object: str
    log_retention_days: float
    settings: DashboardInstanceAiGatewayConfigGetOutputSettings
    plan_limits: List[DashboardInstanceAiGatewayConfigGetOutputPlanLimits]
    updated_at: datetime
    disabled: Optional[DashboardInstanceAiGatewayConfigGetOutputDisabled] = None
    billing_restriction: Optional[DashboardInstanceAiGatewayConfigGetOutputBillingRestriction] = None
    inference_url: Optional[str] = None


class mapDashboardInstanceAiGatewayConfigGetOutputSettingsContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigGetOutputSettingsContentLogging:
        return DashboardInstanceAiGatewayConfigGetOutputSettingsContentLogging(
        retention_days=data.get('retention_days')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigGetOutputSettingsContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigGetOutputSettingsMetorialModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigGetOutputSettingsMetorialModels:
        return DashboardInstanceAiGatewayConfigGetOutputSettingsMetorialModels(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigGetOutputSettingsMetorialModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigGetOutputSettingsFallbacks:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigGetOutputSettingsFallbacks:
        return DashboardInstanceAiGatewayConfigGetOutputSettingsFallbacks(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigGetOutputSettingsFallbacks, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigGetOutputSettingsClaude:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigGetOutputSettingsClaude:
        return DashboardInstanceAiGatewayConfigGetOutputSettingsClaude(
        background_model=data.get('background_model'),
        safeguards_reviewer_model=data.get('safeguards_reviewer_model')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigGetOutputSettingsClaude, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigGetOutputSettings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigGetOutputSettings:
        return DashboardInstanceAiGatewayConfigGetOutputSettings(
        content_logging=mapDashboardInstanceAiGatewayConfigGetOutputSettingsContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None,
        metorial_models=mapDashboardInstanceAiGatewayConfigGetOutputSettingsMetorialModels.from_dict(data.get('metorial_models')) if data.get('metorial_models') else None,
        fallbacks=mapDashboardInstanceAiGatewayConfigGetOutputSettingsFallbacks.from_dict(data.get('fallbacks')) if data.get('fallbacks') else None,
        claude=mapDashboardInstanceAiGatewayConfigGetOutputSettingsClaude.from_dict(data.get('claude')) if data.get('claude') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigGetOutputSettings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigGetOutputPlanLimits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigGetOutputPlanLimits:
        return DashboardInstanceAiGatewayConfigGetOutputPlanLimits(
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval_seconds=data.get('interval_seconds'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigGetOutputPlanLimits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigGetOutputDisabled:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigGetOutputDisabled:
        return DashboardInstanceAiGatewayConfigGetOutputDisabled(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigGetOutputDisabled, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigGetOutputBillingRestriction:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigGetOutputBillingRestriction:
        return DashboardInstanceAiGatewayConfigGetOutputBillingRestriction(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigGetOutputBillingRestriction, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayConfigGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayConfigGetOutput:
        return DashboardInstanceAiGatewayConfigGetOutput(
        object=data.get('object'),
        log_retention_days=data.get('log_retention_days'),
        settings=mapDashboardInstanceAiGatewayConfigGetOutputSettings.from_dict(data.get('settings')) if data.get('settings') else None,
        plan_limits=[mapDashboardInstanceAiGatewayConfigGetOutputPlanLimits.from_dict(item) for item in data.get('plan_limits', []) if item],
        disabled=mapDashboardInstanceAiGatewayConfigGetOutputDisabled.from_dict(data.get('disabled')) if data.get('disabled') else None,
        billing_restriction=mapDashboardInstanceAiGatewayConfigGetOutputBillingRestriction.from_dict(data.get('billing_restriction')) if data.get('billing_restriction') else None,
        inference_url=data.get('inference_url'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayConfigGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

