from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputProvider:
    id: str
    slug: str
    name: str
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputCustomProvider:
    id: str
    slug: str
    dialect: str
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputFeatures:
    zdr: bool
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingText:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImage:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
    label: str
    description: str
    modality: str
    rates: ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricing:
    currency: str
    context_tiers: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers]
    units: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingUnits]
    conditions: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditions]
    text: Optional[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingText] = None
    image: Optional[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImage] = None
    audio: Optional[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudio] = None
    video: Optional[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModels:
    model: str
    pricing: ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricing
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverride:
    models: List[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModels]
    multiplier: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputLastCheck:
    status: str
    checked_at: datetime
    message: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutput:
    object: str
    id: str
    name: str
    priority: float
    provider: ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputProvider
    config: Dict[str, Union[str, float, bool]]
    features: ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputFeatures
    model_count: float
    is_decision_default: bool
    status: str
    consecutive_failures: float
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    custom_provider: Optional[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputCustomProvider] = None
    pricing_override: Optional[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverride] = None
    credential_hint: Optional[str] = None
    credential_mode: Optional[str] = None
    last_check: Optional[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputLastCheck] = None
    last_valid_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputProvider:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputCustomProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputCustomProvider:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputCustomProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        dialect=data.get('dialect')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputCustomProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputFeatures:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingText:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImage:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricing:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModels:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModels(
        model=data.get('model'),
        pricing=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverride:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputLastCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputLastCheck:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputLastCheck(
        status=data.get('status'),
        message=data.get('message'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputLastCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutput:
        return ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        provider=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputProvider.from_dict(data.get('provider')) if data.get('provider') else None,
        custom_provider=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputCustomProvider.from_dict(data.get('custom_provider')) if data.get('custom_provider') else None,
        config=data.get('config'),
        features=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None,
        credential_hint=data.get('credential_hint'),
        credential_mode=data.get('credential_mode'),
        model_count=data.get('model_count'),
        is_decision_default=data.get('is_decision_default'),
        status=data.get('status'),
        consecutive_failures=data.get('consecutive_failures'),
        last_check=mapManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutputLastCheck.from_dict(data.get('last_check')) if data.get('last_check') else None,
        last_valid_at=datetime.fromisoformat(data.get('last_valid_at').replace('Z', '+00:00')) if data.get('last_valid_at') else None,
        next_check_at=datetime.fromisoformat(data.get('next_check_at').replace('Z', '+00:00')) if data.get('next_check_at') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsSetDecisionDefaultOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

