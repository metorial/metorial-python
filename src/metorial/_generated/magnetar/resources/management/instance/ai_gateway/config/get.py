from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayConfigGetOutputSettingsContentLogging:
    retention_days: float
@dataclass
class ManagementInstanceAiGatewayConfigGetOutputSettingsMetorialModels:
    enabled: bool
@dataclass
class ManagementInstanceAiGatewayConfigGetOutputSettingsFallbacks:
    enabled: bool
@dataclass
class ManagementInstanceAiGatewayConfigGetOutputSettingsClaude:
    background_model: Optional[str] = None
    safeguards_reviewer_model: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayConfigGetOutputSettings:
    content_logging: ManagementInstanceAiGatewayConfigGetOutputSettingsContentLogging
    metorial_models: ManagementInstanceAiGatewayConfigGetOutputSettingsMetorialModels
    fallbacks: ManagementInstanceAiGatewayConfigGetOutputSettingsFallbacks
    claude: ManagementInstanceAiGatewayConfigGetOutputSettingsClaude
@dataclass
class ManagementInstanceAiGatewayConfigGetOutputPlanLimits:
    metric: str
    amount: float
    interval_seconds: float
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class ManagementInstanceAiGatewayConfigGetOutputDisabled:
    since: datetime
    reason: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayConfigGetOutputBillingRestriction:
    since: datetime
    reason: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayConfigGetOutput:
    object: str
    log_retention_days: float
    settings: ManagementInstanceAiGatewayConfigGetOutputSettings
    plan_limits: List[ManagementInstanceAiGatewayConfigGetOutputPlanLimits]
    updated_at: datetime
    disabled: Optional[ManagementInstanceAiGatewayConfigGetOutputDisabled] = None
    billing_restriction: Optional[ManagementInstanceAiGatewayConfigGetOutputBillingRestriction] = None
    inference_url: Optional[str] = None


class mapManagementInstanceAiGatewayConfigGetOutputSettingsContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigGetOutputSettingsContentLogging:
        return ManagementInstanceAiGatewayConfigGetOutputSettingsContentLogging(
        retention_days=data.get('retention_days')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigGetOutputSettingsContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigGetOutputSettingsMetorialModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigGetOutputSettingsMetorialModels:
        return ManagementInstanceAiGatewayConfigGetOutputSettingsMetorialModels(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigGetOutputSettingsMetorialModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigGetOutputSettingsFallbacks:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigGetOutputSettingsFallbacks:
        return ManagementInstanceAiGatewayConfigGetOutputSettingsFallbacks(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigGetOutputSettingsFallbacks, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigGetOutputSettingsClaude:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigGetOutputSettingsClaude:
        return ManagementInstanceAiGatewayConfigGetOutputSettingsClaude(
        background_model=data.get('background_model'),
        safeguards_reviewer_model=data.get('safeguards_reviewer_model')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigGetOutputSettingsClaude, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigGetOutputSettings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigGetOutputSettings:
        return ManagementInstanceAiGatewayConfigGetOutputSettings(
        content_logging=mapManagementInstanceAiGatewayConfigGetOutputSettingsContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None,
        metorial_models=mapManagementInstanceAiGatewayConfigGetOutputSettingsMetorialModels.from_dict(data.get('metorial_models')) if data.get('metorial_models') else None,
        fallbacks=mapManagementInstanceAiGatewayConfigGetOutputSettingsFallbacks.from_dict(data.get('fallbacks')) if data.get('fallbacks') else None,
        claude=mapManagementInstanceAiGatewayConfigGetOutputSettingsClaude.from_dict(data.get('claude')) if data.get('claude') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigGetOutputSettings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigGetOutputPlanLimits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigGetOutputPlanLimits:
        return ManagementInstanceAiGatewayConfigGetOutputPlanLimits(
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval_seconds=data.get('interval_seconds'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigGetOutputPlanLimits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigGetOutputDisabled:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigGetOutputDisabled:
        return ManagementInstanceAiGatewayConfigGetOutputDisabled(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigGetOutputDisabled, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigGetOutputBillingRestriction:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigGetOutputBillingRestriction:
        return ManagementInstanceAiGatewayConfigGetOutputBillingRestriction(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigGetOutputBillingRestriction, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayConfigGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayConfigGetOutput:
        return ManagementInstanceAiGatewayConfigGetOutput(
        object=data.get('object'),
        log_retention_days=data.get('log_retention_days'),
        settings=mapManagementInstanceAiGatewayConfigGetOutputSettings.from_dict(data.get('settings')) if data.get('settings') else None,
        plan_limits=[mapManagementInstanceAiGatewayConfigGetOutputPlanLimits.from_dict(item) for item in data.get('plan_limits', []) if item],
        disabled=mapManagementInstanceAiGatewayConfigGetOutputDisabled.from_dict(data.get('disabled')) if data.get('disabled') else None,
        billing_restriction=mapManagementInstanceAiGatewayConfigGetOutputBillingRestriction.from_dict(data.get('billing_restriction')) if data.get('billing_restriction') else None,
        inference_url=data.get('inference_url'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayConfigGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

