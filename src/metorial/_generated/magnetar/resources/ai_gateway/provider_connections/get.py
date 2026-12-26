from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayProviderConnectionsGetOutputProvider:
    id: str
    slug: str
    name: str
@dataclass
class AiGatewayProviderConnectionsGetOutputCustomProvider:
    id: str
    slug: str
    dialect: str
@dataclass
class AiGatewayProviderConnectionsGetOutputFeatures:
    zdr: bool
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingText:
    cache_write: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImage:
    cache_write: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudio:
    cache_write: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideo:
    cache_write: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRates:
    cache_write: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditions:
    label: str
    description: str
    modality: str
    rates: AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRates
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricing:
    currency: str
    context_tiers: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiers]
    units: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingUnits]
    conditions: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditions]
    text: Optional[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingText] = None
    image: Optional[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImage] = None
    audio: Optional[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudio] = None
    video: Optional[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverrideModels:
    model: str
    pricing: AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricing
@dataclass
class AiGatewayProviderConnectionsGetOutputPricingOverride:
    models: List[AiGatewayProviderConnectionsGetOutputPricingOverrideModels]
    multiplier: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsGetOutputLastCheck:
    status: str
    checked_at: datetime
    message: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsGetOutput:
    object: str
    id: str
    name: str
    priority: float
    provider: AiGatewayProviderConnectionsGetOutputProvider
    config: Dict[str, Union[str, float, bool]]
    features: AiGatewayProviderConnectionsGetOutputFeatures
    model_count: float
    is_decision_default: bool
    status: str
    consecutive_failures: float
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    custom_provider: Optional[AiGatewayProviderConnectionsGetOutputCustomProvider] = None
    pricing_override: Optional[AiGatewayProviderConnectionsGetOutputPricingOverride] = None
    credential_hint: Optional[str] = None
    credential_mode: Optional[str] = None
    last_check: Optional[AiGatewayProviderConnectionsGetOutputLastCheck] = None
    last_valid_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class mapAiGatewayProviderConnectionsGetOutputProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputProvider:
        return AiGatewayProviderConnectionsGetOutputProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputCustomProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputCustomProvider:
        return AiGatewayProviderConnectionsGetOutputCustomProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        dialect=data.get('dialect')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputCustomProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputFeatures:
        return AiGatewayProviderConnectionsGetOutputFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingTextCacheWrite:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingText:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImageCacheWrite:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImage:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudioCacheWrite:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudio:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideoCacheWrite:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideo:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiersCacheWrite:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiers:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingUnits:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRates:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditions:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricing:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverrideModels:
        return AiGatewayProviderConnectionsGetOutputPricingOverrideModels(
        model=data.get('model'),
        pricing=mapAiGatewayProviderConnectionsGetOutputPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputPricingOverride:
        return AiGatewayProviderConnectionsGetOutputPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapAiGatewayProviderConnectionsGetOutputPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutputLastCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutputLastCheck:
        return AiGatewayProviderConnectionsGetOutputLastCheck(
        status=data.get('status'),
        message=data.get('message'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutputLastCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsGetOutput:
        return AiGatewayProviderConnectionsGetOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        provider=mapAiGatewayProviderConnectionsGetOutputProvider.from_dict(data.get('provider')) if data.get('provider') else None,
        custom_provider=mapAiGatewayProviderConnectionsGetOutputCustomProvider.from_dict(data.get('custom_provider')) if data.get('custom_provider') else None,
        config=data.get('config'),
        features=mapAiGatewayProviderConnectionsGetOutputFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapAiGatewayProviderConnectionsGetOutputPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None,
        credential_hint=data.get('credential_hint'),
        credential_mode=data.get('credential_mode'),
        model_count=data.get('model_count'),
        is_decision_default=data.get('is_decision_default'),
        status=data.get('status'),
        consecutive_failures=data.get('consecutive_failures'),
        last_check=mapAiGatewayProviderConnectionsGetOutputLastCheck.from_dict(data.get('last_check')) if data.get('last_check') else None,
        last_valid_at=datetime.fromisoformat(data.get('last_valid_at').replace('Z', '+00:00')) if data.get('last_valid_at') else None,
        next_check_at=datetime.fromisoformat(data.get('next_check_at').replace('Z', '+00:00')) if data.get('next_check_at') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

