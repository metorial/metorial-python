from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider:
    id: str
    slug: str
    name: str
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider:
    id: str
    slug: str
    dialect: str
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures:
    zdr: bool
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
    cache_write: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
    label: str
    description: str
    modality: str
    rates: ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing:
    currency: str
    context_tiers: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers]
    units: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits]
    conditions: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions]
    text: Optional[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText] = None
    image: Optional[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage] = None
    audio: Optional[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio] = None
    video: Optional[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels:
    model: str
    pricing: ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride:
    models: List[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels]
    multiplier: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck:
    status: str
    checked_at: datetime
    message: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput:
    object: str
    id: str
    name: str
    priority: float
    provider: ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider
    config: Dict[str, Union[str, float, bool]]
    features: ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures
    model_count: float
    is_decision_default: bool
    status: str
    consecutive_failures: float
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    custom_provider: Optional[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider] = None
    pricing_override: Optional[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride] = None
    credential_hint: Optional[str] = None
    credential_mode: Optional[str] = None
    last_check: Optional[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck] = None
    last_valid_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        dialect=data.get('dialect')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels(
        model=data.get('model'),
        pricing=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck(
        status=data.get('status'),
        message=data.get('message'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput:
        return ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        provider=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider.from_dict(data.get('provider')) if data.get('provider') else None,
        custom_provider=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider.from_dict(data.get('custom_provider')) if data.get('custom_provider') else None,
        config=data.get('config'),
        features=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None,
        credential_hint=data.get('credential_hint'),
        credential_mode=data.get('credential_mode'),
        model_count=data.get('model_count'),
        is_decision_default=data.get('is_decision_default'),
        status=data.get('status'),
        consecutive_failures=data.get('consecutive_failures'),
        last_check=mapManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck.from_dict(data.get('last_check')) if data.get('last_check') else None,
        last_valid_at=datetime.fromisoformat(data.get('last_valid_at').replace('Z', '+00:00')) if data.get('last_valid_at') else None,
        next_check_at=datetime.fromisoformat(data.get('next_check_at').replace('Z', '+00:00')) if data.get('next_check_at') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayProviderConnectionsUnsetDecisionDefaultOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

