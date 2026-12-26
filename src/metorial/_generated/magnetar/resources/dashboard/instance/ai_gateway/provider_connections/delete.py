from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputProvider:
    id: str
    slug: str
    name: str
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputCustomProvider:
    id: str
    slug: str
    dialect: str
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputFeatures:
    zdr: bool
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingText:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImage:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudio:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideo:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRates:
    cache_write: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditions:
    label: str
    description: str
    modality: str
    rates: DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRates
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricing:
    currency: str
    context_tiers: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiers]
    units: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingUnits]
    conditions: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditions]
    text: Optional[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingText] = None
    image: Optional[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImage] = None
    audio: Optional[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudio] = None
    video: Optional[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModels:
    model: str
    pricing: DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricing
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverride:
    models: List[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModels]
    multiplier: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutputLastCheck:
    status: str
    checked_at: datetime
    message: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayProviderConnectionsDeleteOutput:
    object: str
    id: str
    name: str
    priority: float
    provider: DashboardInstanceAiGatewayProviderConnectionsDeleteOutputProvider
    config: Dict[str, Union[str, float, bool]]
    features: DashboardInstanceAiGatewayProviderConnectionsDeleteOutputFeatures
    model_count: float
    is_decision_default: bool
    status: str
    consecutive_failures: float
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    custom_provider: Optional[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputCustomProvider] = None
    pricing_override: Optional[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverride] = None
    credential_hint: Optional[str] = None
    credential_mode: Optional[str] = None
    last_check: Optional[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputLastCheck] = None
    last_valid_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputProvider:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputCustomProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputCustomProvider:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputCustomProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        dialect=data.get('dialect')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputCustomProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputFeatures:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingTextCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingText:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImageCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImage:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudioCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudio:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideoCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideo:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiersCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiers:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingUnits:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRates:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditions:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricing:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModels:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModels(
        model=data.get('model'),
        pricing=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverride:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputLastCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutputLastCheck:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutputLastCheck(
        status=data.get('status'),
        message=data.get('message'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutputLastCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayProviderConnectionsDeleteOutput:
        return DashboardInstanceAiGatewayProviderConnectionsDeleteOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        provider=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputProvider.from_dict(data.get('provider')) if data.get('provider') else None,
        custom_provider=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputCustomProvider.from_dict(data.get('custom_provider')) if data.get('custom_provider') else None,
        config=data.get('config'),
        features=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None,
        credential_hint=data.get('credential_hint'),
        credential_mode=data.get('credential_mode'),
        model_count=data.get('model_count'),
        is_decision_default=data.get('is_decision_default'),
        status=data.get('status'),
        consecutive_failures=data.get('consecutive_failures'),
        last_check=mapDashboardInstanceAiGatewayProviderConnectionsDeleteOutputLastCheck.from_dict(data.get('last_check')) if data.get('last_check') else None,
        last_valid_at=datetime.fromisoformat(data.get('last_valid_at').replace('Z', '+00:00')) if data.get('last_valid_at') else None,
        next_check_at=datetime.fromisoformat(data.get('next_check_at').replace('Z', '+00:00')) if data.get('next_check_at') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayProviderConnectionsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

