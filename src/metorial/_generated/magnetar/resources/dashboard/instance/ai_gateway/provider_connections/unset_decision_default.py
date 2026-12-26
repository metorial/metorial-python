from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider:
    id: str
    slug: str
    name: str
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider:
    id: str
    slug: str
    dialect: str
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures:
    zdr: bool
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
    label: str
    description: str
    modality: str
    rates: DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing:
    currency: str
    context_tiers: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers]
    units: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits]
    conditions: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions]
    text: Optional[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText] = None
    image: Optional[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage] = None
    audio: Optional[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio] = None
    video: Optional[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels:
    model: str
    pricing: DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride:
    models: List[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels]
    multiplier: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck:
    status: str
    checked_at: datetime
    message: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput:
    object: str
    id: str
    name: str
    priority: float
    provider: DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider
    config: Dict[str, Union[str, float, bool]]
    features: DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures
    model_count: float
    is_decision_default: bool
    status: str
    consecutive_failures: float
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    custom_provider: Optional[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider] = None
    pricing_override: Optional[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride] = None
    credential_hint: Optional[str] = None
    credential_mode: Optional[str] = None
    last_check: Optional[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck] = None
    last_valid_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        dialect=data.get('dialect')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels(
        model=data.get('model'),
        pricing=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck(
        status=data.get('status'),
        message=data.get('message'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput:
        return DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        provider=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider.from_dict(data.get('provider')) if data.get('provider') else None,
        custom_provider=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider.from_dict(data.get('custom_provider')) if data.get('custom_provider') else None,
        config=data.get('config'),
        features=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None,
        credential_hint=data.get('credential_hint'),
        credential_mode=data.get('credential_mode'),
        model_count=data.get('model_count'),
        is_decision_default=data.get('is_decision_default'),
        status=data.get('status'),
        consecutive_failures=data.get('consecutive_failures'),
        last_check=mapDashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck.from_dict(data.get('last_check')) if data.get('last_check') else None,
        last_valid_at=datetime.fromisoformat(data.get('last_valid_at').replace('Z', '+00:00')) if data.get('last_valid_at') else None,
        next_check_at=datetime.fromisoformat(data.get('next_check_at').replace('Z', '+00:00')) if data.get('next_check_at') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

