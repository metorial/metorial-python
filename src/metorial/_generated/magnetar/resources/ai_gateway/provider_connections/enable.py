from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayProviderConnectionsEnableOutputProvider:
    id: str
    slug: str
    name: str
@dataclass
class AiGatewayProviderConnectionsEnableOutputCustomProvider:
    id: str
    slug: str
    dialect: str
@dataclass
class AiGatewayProviderConnectionsEnableOutputFeatures:
    zdr: bool
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingText:
    cache_write: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImage:
    cache_write: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudio:
    cache_write: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideo:
    cache_write: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRates:
    cache_write: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditions:
    label: str
    description: str
    modality: str
    rates: AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRates
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricing:
    currency: str
    context_tiers: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiers]
    units: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingUnits]
    conditions: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditions]
    text: Optional[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingText] = None
    image: Optional[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImage] = None
    audio: Optional[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudio] = None
    video: Optional[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverrideModels:
    model: str
    pricing: AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricing
@dataclass
class AiGatewayProviderConnectionsEnableOutputPricingOverride:
    models: List[AiGatewayProviderConnectionsEnableOutputPricingOverrideModels]
    multiplier: Optional[float] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutputLastCheck:
    status: str
    checked_at: datetime
    message: Optional[str] = None
@dataclass
class AiGatewayProviderConnectionsEnableOutput:
    object: str
    id: str
    name: str
    priority: float
    provider: AiGatewayProviderConnectionsEnableOutputProvider
    config: Dict[str, Union[str, float, bool]]
    features: AiGatewayProviderConnectionsEnableOutputFeatures
    model_count: float
    is_decision_default: bool
    status: str
    consecutive_failures: float
    created_at: datetime
    updated_at: datetime
    description: Optional[str] = None
    custom_provider: Optional[AiGatewayProviderConnectionsEnableOutputCustomProvider] = None
    pricing_override: Optional[AiGatewayProviderConnectionsEnableOutputPricingOverride] = None
    credential_hint: Optional[str] = None
    credential_mode: Optional[str] = None
    last_check: Optional[AiGatewayProviderConnectionsEnableOutputLastCheck] = None
    last_valid_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class mapAiGatewayProviderConnectionsEnableOutputProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputProvider:
        return AiGatewayProviderConnectionsEnableOutputProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputCustomProvider:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputCustomProvider:
        return AiGatewayProviderConnectionsEnableOutputCustomProvider(
        id=data.get('id'),
        slug=data.get('slug'),
        dialect=data.get('dialect')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputCustomProvider, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputFeatures:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputFeatures:
        return AiGatewayProviderConnectionsEnableOutputFeatures(
        zdr=data.get('zdr')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputFeatures, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingTextCacheWrite:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingText:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImageCacheWrite:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImage:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudioCacheWrite:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudio:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideoCacheWrite:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideo:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiersCacheWrite:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiers:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingUnits:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRatesCacheWrite:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRates:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditions:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricing:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricing(
        currency=data.get('currency'),
        text=mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModels:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverrideModels:
        return AiGatewayProviderConnectionsEnableOutputPricingOverrideModels(
        model=data.get('model'),
        pricing=mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModelsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverrideModels, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputPricingOverride:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputPricingOverride:
        return AiGatewayProviderConnectionsEnableOutputPricingOverride(
        multiplier=data.get('multiplier'),
        models=[mapAiGatewayProviderConnectionsEnableOutputPricingOverrideModels.from_dict(item) for item in data.get('models', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputPricingOverride, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutputLastCheck:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutputLastCheck:
        return AiGatewayProviderConnectionsEnableOutputLastCheck(
        status=data.get('status'),
        message=data.get('message'),
        checked_at=datetime.fromisoformat(data.get('checked_at').replace('Z', '+00:00')) if data.get('checked_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutputLastCheck, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayProviderConnectionsEnableOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayProviderConnectionsEnableOutput:
        return AiGatewayProviderConnectionsEnableOutput(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description'),
        priority=data.get('priority'),
        provider=mapAiGatewayProviderConnectionsEnableOutputProvider.from_dict(data.get('provider')) if data.get('provider') else None,
        custom_provider=mapAiGatewayProviderConnectionsEnableOutputCustomProvider.from_dict(data.get('custom_provider')) if data.get('custom_provider') else None,
        config=data.get('config'),
        features=mapAiGatewayProviderConnectionsEnableOutputFeatures.from_dict(data.get('features')) if data.get('features') else None,
        pricing_override=mapAiGatewayProviderConnectionsEnableOutputPricingOverride.from_dict(data.get('pricing_override')) if data.get('pricing_override') else None,
        credential_hint=data.get('credential_hint'),
        credential_mode=data.get('credential_mode'),
        model_count=data.get('model_count'),
        is_decision_default=data.get('is_decision_default'),
        status=data.get('status'),
        consecutive_failures=data.get('consecutive_failures'),
        last_check=mapAiGatewayProviderConnectionsEnableOutputLastCheck.from_dict(data.get('last_check')) if data.get('last_check') else None,
        last_valid_at=datetime.fromisoformat(data.get('last_valid_at').replace('Z', '+00:00')) if data.get('last_valid_at') else None,
        next_check_at=datetime.fromisoformat(data.get('next_check_at').replace('Z', '+00:00')) if data.get('next_check_at') else None,
        deleted_at=datetime.fromisoformat(data.get('deleted_at').replace('Z', '+00:00')) if data.get('deleted_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayProviderConnectionsEnableOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

