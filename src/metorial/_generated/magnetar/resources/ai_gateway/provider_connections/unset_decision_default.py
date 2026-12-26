from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider:
    id: str
    slug: str
    name: str
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider:
    id: str
    slug: str
    dialect: str
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures:
    zdr: bool
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText:
    cache_write: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage:
    cache_write: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
    cache_write: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
    cache_write: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
    cache_write: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
    label: str
    description: str
    modality: str
    rates: AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing:
    currency: str
    context_tiers: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers]
    units: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits]
    conditions: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions]
    text: Optional[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText] = None
    image: Optional[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage] = None
    audio: Optional[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio] = None
    video: Optional[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels:
    model: str
    pricing: AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride:
    models: List[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels]
    multiplier: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck:
    status: str
    checked_at: datetime
    message: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsUnsetDecisionDefaultOutput:
    object: str
    id: str
    name: str
    priority: float
    provider: AiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider
    config: Dict[str, Union[str, float, bool]]
    features: AiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures
    model_count: float
    is_decision_default: bool
    status: str
    consecutive_failures: float
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    custom_provider: Optional[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider] = None
    pricing_override: Optional[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride] = None
    credential_hint: Optional[str] = None
    credential_mode: Optional[str] = None
    last_check: Optional[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck] = None
    last_valid_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        dialect=data.get('dialect')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels(
        model=data.get('model'),
        pricing=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck(
        status=data.get('status'),
        message=data.get('message'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsUnsetDecisionDefaultOutput:
        return AiGatewayProviderConnectionsUnsetDecisionDefaultOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        provider=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputProvider.from_dict(data.get('provider')) if data.get('provider') else None,
        custom_provider=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputCustomProvider.from_dict(data.get('custom_provider')) if data.get('custom_provider') else None,
        config=data.get('config'),
        features=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None,
        credential_hint=data.get('credential_hint'),
        credential_mode=data.get('credential_mode'),
        model_count=data.get('model_count'),
        is_decision_default=data.get('is_decision_default'),
        status=data.get('status'),
        consecutive_failures=data.get('consecutive_failures'),
        last_check=mapAiGatewayProviderConnectionsUnsetDecisionDefaultOutputLastCheck.from_dict(data.get('last_check')) if data.get('last_check') else None,
        last_valid_at=datetime.fromisoformat(data.get('last_valid_at').replace('Z', '+00:00')) if data.get('last_valid_at') else None,
        next_check_at=datetime.fromisoformat(data.get('next_check_at').replace('Z', '+00:00')) if data.get('next_check_at') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsUnsetDecisionDefaultOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

