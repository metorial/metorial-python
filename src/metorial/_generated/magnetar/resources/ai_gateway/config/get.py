from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayConfigGetOutputSettingsContentLogging:
    retention_days: float
@dataclass
class AiGatewayConfigGetOutputSettingsMetorialModels:
    enabled: bool
@dataclass
class AiGatewayConfigGetOutputSettingsFallbacks:
    enabled: bool
@dataclass
class AiGatewayConfigGetOutputSettingsClaude:
    background_model: Optional[str] = None
    safeguards_reviewer_model: Optional[str] = None
@dataclass
class AiGatewayConfigGetOutputSettings:
    content_logging: AiGatewayConfigGetOutputSettingsContentLogging
    metorial_models: AiGatewayConfigGetOutputSettingsMetorialModels
    fallbacks: AiGatewayConfigGetOutputSettingsFallbacks
    claude: AiGatewayConfigGetOutputSettingsClaude
@dataclass
class AiGatewayConfigGetOutputPlanLimits:
    metric: str
    amount: float
    interval_seconds: float
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class AiGatewayConfigGetOutputDisabled:
    since: datetime
    reason: Optional[str] = None
@dataclass
class AiGatewayConfigGetOutputBillingRestriction:
    since: datetime
    reason: Optional[str] = None
@dataclass
class AiGatewayConfigGetOutput:
    object: str
    log_retention_days: float
    settings: AiGatewayConfigGetOutputSettings
    plan_limits: List[AiGatewayConfigGetOutputPlanLimits]
    updated_at: datetime
    disabled: Optional[AiGatewayConfigGetOutputDisabled] = None
    billing_restriction: Optional[AiGatewayConfigGetOutputBillingRestriction] = None
    inference_url: Optional[str] = None


class mapAiGatewayConfigGetOutputSettingsContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigGetOutputSettingsContentLogging:
        return AiGatewayConfigGetOutputSettingsContentLogging(
        retention_days=data.get('retention_days')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigGetOutputSettingsContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigGetOutputSettingsMetorialModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigGetOutputSettingsMetorialModels:
        return AiGatewayConfigGetOutputSettingsMetorialModels(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigGetOutputSettingsMetorialModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigGetOutputSettingsFallbacks:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigGetOutputSettingsFallbacks:
        return AiGatewayConfigGetOutputSettingsFallbacks(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigGetOutputSettingsFallbacks, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigGetOutputSettingsClaude:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigGetOutputSettingsClaude:
        return AiGatewayConfigGetOutputSettingsClaude(
        background_model=data.get('background_model'),
        safeguards_reviewer_model=data.get('safeguards_reviewer_model')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigGetOutputSettingsClaude, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigGetOutputSettings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigGetOutputSettings:
        return AiGatewayConfigGetOutputSettings(
        content_logging=mapAiGatewayConfigGetOutputSettingsContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None,
        metorial_models=mapAiGatewayConfigGetOutputSettingsMetorialModels.from_dict(data.get('metorial_models')) if data.get('metorial_models') else None,
        fallbacks=mapAiGatewayConfigGetOutputSettingsFallbacks.from_dict(data.get('fallbacks')) if data.get('fallbacks') else None,
        claude=mapAiGatewayConfigGetOutputSettingsClaude.from_dict(data.get('claude')) if data.get('claude') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigGetOutputSettings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigGetOutputPlanLimits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigGetOutputPlanLimits:
        return AiGatewayConfigGetOutputPlanLimits(
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval_seconds=data.get('interval_seconds'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigGetOutputPlanLimits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigGetOutputDisabled:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigGetOutputDisabled:
        return AiGatewayConfigGetOutputDisabled(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigGetOutputDisabled, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigGetOutputBillingRestriction:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigGetOutputBillingRestriction:
        return AiGatewayConfigGetOutputBillingRestriction(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigGetOutputBillingRestriction, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigGetOutput:
        return AiGatewayConfigGetOutput(
        object=data.get('object'),
        log_retention_days=data.get('log_retention_days'),
        settings=mapAiGatewayConfigGetOutputSettings.from_dict(data.get('settings')) if data.get('settings') else None,
        plan_limits=[mapAiGatewayConfigGetOutputPlanLimits.from_dict(item) for item in data.get('plan_limits', []) if item],
        disabled=mapAiGatewayConfigGetOutputDisabled.from_dict(data.get('disabled')) if data.get('disabled') else None,
        billing_restriction=mapAiGatewayConfigGetOutputBillingRestriction.from_dict(data.get('billing_restriction')) if data.get('billing_restriction') else None,
        inference_url=data.get('inference_url'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

