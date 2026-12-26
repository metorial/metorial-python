from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayConfigUpdateOutputSettingsContentLogging:
    retention_days: float
@dataclass
class AiGatewayConfigUpdateOutputSettingsMetorialModels:
    enabled: bool
@dataclass
class AiGatewayConfigUpdateOutputSettingsFallbacks:
    enabled: bool
@dataclass
class AiGatewayConfigUpdateOutputSettingsClaude:
    background_model: Optional[str] = None
    safeguards_reviewer_model: Optional[str] = None
@dataclass
class AiGatewayConfigUpdateOutputSettings:
    content_logging: AiGatewayConfigUpdateOutputSettingsContentLogging
    metorial_models: AiGatewayConfigUpdateOutputSettingsMetorialModels
    fallbacks: AiGatewayConfigUpdateOutputSettingsFallbacks
    claude: AiGatewayConfigUpdateOutputSettingsClaude
@dataclass
class AiGatewayConfigUpdateOutputPlanLimits:
    metric: str
    amount: float
    interval_seconds: float
    used: Optional[float] = None
    window_start: Optional[datetime] = None
    resets_at: Optional[datetime] = None
@dataclass
class AiGatewayConfigUpdateOutputDisabled:
    since: datetime
    reason: Optional[str] = None
@dataclass
class AiGatewayConfigUpdateOutputBillingRestriction:
    since: datetime
    reason: Optional[str] = None
@dataclass
class AiGatewayConfigUpdateOutput:
    object: str
    log_retention_days: float
    settings: AiGatewayConfigUpdateOutputSettings
    plan_limits: List[AiGatewayConfigUpdateOutputPlanLimits]
    updated_at: datetime
    disabled: Optional[AiGatewayConfigUpdateOutputDisabled] = None
    billing_restriction: Optional[AiGatewayConfigUpdateOutputBillingRestriction] = None
    inference_url: Optional[str] = None


class mapAiGatewayConfigUpdateOutputSettingsContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateOutputSettingsContentLogging:
        return AiGatewayConfigUpdateOutputSettingsContentLogging(
        retention_days=data.get('retention_days')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateOutputSettingsContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateOutputSettingsMetorialModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateOutputSettingsMetorialModels:
        return AiGatewayConfigUpdateOutputSettingsMetorialModels(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateOutputSettingsMetorialModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateOutputSettingsFallbacks:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateOutputSettingsFallbacks:
        return AiGatewayConfigUpdateOutputSettingsFallbacks(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateOutputSettingsFallbacks, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateOutputSettingsClaude:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateOutputSettingsClaude:
        return AiGatewayConfigUpdateOutputSettingsClaude(
        background_model=data.get('background_model'),
        safeguards_reviewer_model=data.get('safeguards_reviewer_model')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateOutputSettingsClaude, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateOutputSettings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateOutputSettings:
        return AiGatewayConfigUpdateOutputSettings(
        content_logging=mapAiGatewayConfigUpdateOutputSettingsContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None,
        metorial_models=mapAiGatewayConfigUpdateOutputSettingsMetorialModels.from_dict(data.get('metorial_models')) if data.get('metorial_models') else None,
        fallbacks=mapAiGatewayConfigUpdateOutputSettingsFallbacks.from_dict(data.get('fallbacks')) if data.get('fallbacks') else None,
        claude=mapAiGatewayConfigUpdateOutputSettingsClaude.from_dict(data.get('claude')) if data.get('claude') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateOutputSettings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateOutputPlanLimits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateOutputPlanLimits:
        return AiGatewayConfigUpdateOutputPlanLimits(
        metric=data.get('metric'),
        amount=data.get('amount'),
        interval_seconds=data.get('interval_seconds'),
        used=data.get('used'),
        window_start=datetime.fromisoformat(data.get('window_start').replace('Z', '+00:00')) if data.get('window_start') else None,
        resets_at=datetime.fromisoformat(data.get('resets_at').replace('Z', '+00:00')) if data.get('resets_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateOutputPlanLimits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateOutputDisabled:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateOutputDisabled:
        return AiGatewayConfigUpdateOutputDisabled(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateOutputDisabled, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateOutputBillingRestriction:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateOutputBillingRestriction:
        return AiGatewayConfigUpdateOutputBillingRestriction(
        reason=data.get('reason'),
        since=datetime.fromisoformat(data.get('since').replace('Z', '+00:00')) if data.get('since') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateOutputBillingRestriction, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateOutput:
        return AiGatewayConfigUpdateOutput(
        object=data.get('object'),
        log_retention_days=data.get('log_retention_days'),
        settings=mapAiGatewayConfigUpdateOutputSettings.from_dict(data.get('settings')) if data.get('settings') else None,
        plan_limits=[mapAiGatewayConfigUpdateOutputPlanLimits.from_dict(item) for item in data.get('plan_limits', []) if item],
        disabled=mapAiGatewayConfigUpdateOutputDisabled.from_dict(data.get('disabled')) if data.get('disabled') else None,
        billing_restriction=mapAiGatewayConfigUpdateOutputBillingRestriction.from_dict(data.get('billing_restriction')) if data.get('billing_restriction') else None,
        inference_url=data.get('inference_url'),
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayConfigUpdateBodySettingsContentLogging:
    retention_days: Optional[float] = None
@dataclass
class AiGatewayConfigUpdateBodySettingsMetorialModels:
    enabled: Optional[bool] = None
@dataclass
class AiGatewayConfigUpdateBodySettingsFallbacks:
    enabled: Optional[bool] = None
@dataclass
class AiGatewayConfigUpdateBodySettingsClaude:
    background_model: Optional[str] = None
    safeguards_reviewer_model: Optional[str] = None
@dataclass
class AiGatewayConfigUpdateBodySettings:
    content_logging: Optional[AiGatewayConfigUpdateBodySettingsContentLogging] = None
    metorial_models: Optional[AiGatewayConfigUpdateBodySettingsMetorialModels] = None
    fallbacks: Optional[AiGatewayConfigUpdateBodySettingsFallbacks] = None
    claude: Optional[AiGatewayConfigUpdateBodySettingsClaude] = None
@dataclass
class AiGatewayConfigUpdateBody:
    log_retention_days: Optional[float] = None
    settings: Optional[AiGatewayConfigUpdateBodySettings] = None


class mapAiGatewayConfigUpdateBodySettingsContentLogging:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateBodySettingsContentLogging:
        return AiGatewayConfigUpdateBodySettingsContentLogging(
        retention_days=data.get('retention_days')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateBodySettingsContentLogging, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateBodySettingsMetorialModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateBodySettingsMetorialModels:
        return AiGatewayConfigUpdateBodySettingsMetorialModels(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateBodySettingsMetorialModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateBodySettingsFallbacks:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateBodySettingsFallbacks:
        return AiGatewayConfigUpdateBodySettingsFallbacks(
        enabled=data.get('enabled')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateBodySettingsFallbacks, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateBodySettingsClaude:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateBodySettingsClaude:
        return AiGatewayConfigUpdateBodySettingsClaude(
        background_model=data.get('background_model'),
        safeguards_reviewer_model=data.get('safeguards_reviewer_model')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateBodySettingsClaude, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateBodySettings:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateBodySettings:
        return AiGatewayConfigUpdateBodySettings(
        content_logging=mapAiGatewayConfigUpdateBodySettingsContentLogging.from_dict(data.get('content_logging')) if data.get('content_logging') else None,
        metorial_models=mapAiGatewayConfigUpdateBodySettingsMetorialModels.from_dict(data.get('metorial_models')) if data.get('metorial_models') else None,
        fallbacks=mapAiGatewayConfigUpdateBodySettingsFallbacks.from_dict(data.get('fallbacks')) if data.get('fallbacks') else None,
        claude=mapAiGatewayConfigUpdateBodySettingsClaude.from_dict(data.get('claude')) if data.get('claude') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateBodySettings, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayConfigUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayConfigUpdateBody:
        return AiGatewayConfigUpdateBody(
        log_retention_days=data.get('log_retention_days'),
        settings=mapAiGatewayConfigUpdateBodySettings.from_dict(data.get('settings')) if data.get('settings') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayConfigUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

