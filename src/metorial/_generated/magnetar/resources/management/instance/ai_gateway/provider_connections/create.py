from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputProvider:
    id: str
    slug: str
    name: str
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputCustomProvider:
    id: str
    slug: str
    dialect: str
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputFeatures:
    zdr: bool
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingText:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImage:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudio:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideo:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRates:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditions:
    label: str
    description: str
    modality: str
    rates: ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRates
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricing:
    currency: str
    context_tiers: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiers]
    units: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingUnits]
    conditions: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditions]
    text: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingText] = None
    image: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImage] = None
    audio: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudio] = None
    video: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModels:
    model: str
    pricing: ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricing
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverride:
    models: List[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModels]
    multiplier: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutputLastCheck:
    status: str
    checked_at: datetime
    message: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateOutput:
    object: str
    id: str
    name: str
    priority: float
    provider: ManagementInstanceAiGatewayProviderConnectionsCreateOutputProvider
    config: Dict[str, Union[str, float, bool]]
    features: ManagementInstanceAiGatewayProviderConnectionsCreateOutputFeatures
    model_count: float
    is_decision_default: bool
    status: str
    consecutive_failures: float
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    custom_provider: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateOutputCustomProvider] = None
    pricing_override: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverride] = None
    credential_hint: Optional[str] = None
    credential_mode: Optional[str] = None
    last_check: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateOutputLastCheck] = None
    last_valid_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputProvider:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputCustomProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputCustomProvider:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputCustomProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        dialect=data.get('dialect')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputCustomProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputFeatures:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingTextCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingText:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImageCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImage:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudioCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudio:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideoCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideo:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiersCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiers:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingUnits:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRates:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditions:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricing:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModels:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModels(
        model=data.get('model'),
        pricing=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverride:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutputLastCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutputLastCheck:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutputLastCheck(
        status=data.get('status'),
        message=data.get('message'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutputLastCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateOutput:
        return ManagementInstanceAiGatewayProviderConnectionsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        provider=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputProvider.from_dict(data.get('provider')) if data.get('provider') else None,
        custom_provider=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputCustomProvider.from_dict(data.get('custom_provider')) if data.get('custom_provider') else None,
        config=data.get('config'),
        features=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None,
        credential_hint=data.get('credential_hint'),
        credential_mode=data.get('credential_mode'),
        model_count=data.get('model_count'),
        is_decision_default=data.get('is_decision_default'),
        status=data.get('status'),
        consecutive_failures=data.get('consecutive_failures'),
        last_check=mapManagementInstanceAiGatewayProviderConnectionsCreateOutputLastCheck.from_dict(data.get('last_check')) if data.get('last_check') else None,
        last_valid_at=datetime.fromisoformat(data.get('last_valid_at').replace('Z', '+00:00')) if data.get('last_valid_at') else None,
        next_check_at=datetime.fromisoformat(data.get('next_check_at').replace('Z', '+00:00')) if data.get('next_check_at') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyFeatures:
    zdr: Optional[bool] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingText:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingTextCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImage:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImageCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudio:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudioCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideo:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideoCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiersCacheWrite]] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricing:
    currency: str
    text: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingText] = None
    image: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImage] = None
    audio: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudio] = None
    video: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideo] = None
    context_tiers: Optional[List[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiers]] = None
    units: Optional[List[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingUnits]] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModels:
    model: str
    pricing: ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricing
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverride:
    multiplier: Optional[float] = None
    models: Optional[List[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModels]] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsCreateBody:
    provider: str
    credentials: Dict[str, Union[str, Dict[str, str]]]
    connection_id: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[float] = None
    config: Optional[Dict[str, Union[str, float, bool]]] = None
    features: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateBodyFeatures] = None
    pricing_override: Optional[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverride] = None


class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyFeatures:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingTextCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingText:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImageCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImage:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudioCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudio:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideoCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideo:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiersCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiers:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingUnits:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricing:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModels:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModels(
        model=data.get('model'),
        pricing=mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverride:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsCreateBody:
        return ManagementInstanceAiGatewayProviderConnectionsCreateBody(
        provider=data.get('provider'),
        connection_id=data.get('connection_id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        credentials=data.get('credentials'),
        config=data.get('config'),
        features=mapManagementInstanceAiGatewayProviderConnectionsCreateBodyFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapManagementInstanceAiGatewayProviderConnectionsCreateBodyPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

