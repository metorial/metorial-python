from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputProvider:
    id: str
    slug: str
    name: str
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputCustomProvider:
    id: str
    slug: str
    dialect: str
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputFeatures:
    zdr: bool
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingText:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImage:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudio:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideo:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRates:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditions:
    label: str
    description: str
    modality: str
    rates: DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRates
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricing:
    currency: str
    context_tiers: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiers]
    units: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingUnits]
    conditions: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditions]
    text: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingText] = None
    image: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImage] = None
    audio: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudio] = None
    video: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModels:
    model: str
    pricing: DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricing
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverride:
    models: List[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModels]
    multiplier: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutputLastCheck:
    status: str
    checked_at: datetime
    message: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateOutput:
    object: str
    id: str
    name: str
    priority: float
    provider: DashboardInstanceAiGatewayProviderConnectionsUpdateOutputProvider
    config: Dict[str, Union[str, float, bool]]
    features: DashboardInstanceAiGatewayProviderConnectionsUpdateOutputFeatures
    model_count: float
    is_decision_default: bool
    status: str
    consecutive_failures: float
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    custom_provider: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputCustomProvider] = None
    pricing_override: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverride] = None
    credential_hint: Optional[str] = None
    credential_mode: Optional[str] = None
    last_check: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputLastCheck] = None
    last_valid_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputProvider:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputCustomProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputCustomProvider:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputCustomProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        dialect=data.get('dialect')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputCustomProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputFeatures:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingTextCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingText:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImageCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImage:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudioCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudio:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideoCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideo:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiersCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiers:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingUnits:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRates:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditions:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricing:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModels:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModels(
        model=data.get('model'),
        pricing=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverride:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputLastCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutputLastCheck:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutputLastCheck(
        status=data.get('status'),
        message=data.get('message'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutputLastCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateOutput:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        provider=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputProvider.from_dict(data.get('provider')) if data.get('provider') else None,
        custom_provider=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputCustomProvider.from_dict(data.get('custom_provider')) if data.get('custom_provider') else None,
        config=data.get('config'),
        features=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None,
        credential_hint=data.get('credential_hint'),
        credential_mode=data.get('credential_mode'),
        model_count=data.get('model_count'),
        is_decision_default=data.get('is_decision_default'),
        status=data.get('status'),
        consecutive_failures=data.get('consecutive_failures'),
        last_check=mapDashboardInstanceAiGatewayProviderConnectionsUpdateOutputLastCheck.from_dict(data.get('last_check')) if data.get('last_check') else None,
        last_valid_at=datetime.fromisoformat(data.get('last_valid_at').replace('Z', '+00:00')) if data.get('last_valid_at') else None,
        next_check_at=datetime.fromisoformat(data.get('next_check_at').replace('Z', '+00:00')) if data.get('next_check_at') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyFeatures:
    zdr: Optional[bool] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingText:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingTextCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImage:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImageCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudio:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudioCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideo:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideoCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiersCacheWrite]] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricing:
    currency: str
    text: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingText] = None
    image: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImage] = None
    audio: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudio] = None
    video: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideo] = None
    context_tiers: Optional[List[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiers]] = None
    units: Optional[List[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingUnits]] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModels:
    model: str
    pricing: DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricing
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverride:
    multiplier: Optional[float] = None
    models: Optional[List[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModels]] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsUpdateBody:
    name: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[float] = None
    credentials: Optional[Dict[str, Union[str, Dict[str, str]]]] = None
    config: Optional[Dict[str, Union[str, float, bool]]] = None
    features: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyFeatures] = None
    pricing_override: Optional[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverride] = None


class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyFeatures:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingTextCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingText:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImageCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImage:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudioCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudio:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideoCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideo:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiersCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiers:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingUnits:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricing:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModels:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModels(
        model=data.get('model'),
        pricing=mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverride:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsUpdateBody:
        return DashboardInstanceAiGatewayProviderConnectionsUpdateBody(
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        credentials=data.get('credentials'),
        config=data.get('config'),
        features=mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapDashboardInstanceAiGatewayProviderConnectionsUpdateBodyPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

