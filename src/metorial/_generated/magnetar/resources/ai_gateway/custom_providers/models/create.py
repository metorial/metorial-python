from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCustomProvidersModelsCreateOutputCatalogModel:
    id: str
    slug: str
    name: str
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingText:
    cache_write: List[AiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingImage:
    cache_write: List[AiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingAudio:
    cache_write: List[AiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingVideo:
    cache_write: List[AiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingContextTiers:
    min_input_tokens: float
    cache_write: List[AiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates:
    cache_write: List[AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricingConditions:
    label: str
    description: str
    modality: str
    rates: AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates
@dataclass
class AiGatewayCustomProvidersModelsCreateOutputPricing:
    currency: str
    context_tiers: List[AiGatewayCustomProvidersModelsCreateOutputPricingContextTiers]
    units: List[AiGatewayCustomProvidersModelsCreateOutputPricingUnits]
    conditions: List[AiGatewayCustomProvidersModelsCreateOutputPricingConditions]
    text: Optional[AiGatewayCustomProvidersModelsCreateOutputPricingText] = None
    image: Optional[AiGatewayCustomProvidersModelsCreateOutputPricingImage] = None
    audio: Optional[AiGatewayCustomProvidersModelsCreateOutputPricingAudio] = None
    video: Optional[AiGatewayCustomProvidersModelsCreateOutputPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateOutput:
    object: str
    id: str
    custom_provider_id: str
    vendor_model_id: str
    model_name: str
    source: str
    enabled: bool
    availability: str
    mapping: str
    created_at: datetime
    updated_at: datetime
    name: Optional[str] = None
    owned_by: Optional[str] = None
    catalog_model: Optional[AiGatewayCustomProvidersModelsCreateOutputCatalogModel] = None
    pricing: Optional[AiGatewayCustomProvidersModelsCreateOutputPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None
    last_seen_at: Optional[datetime] = None
    missing_since: Optional[datetime] = None


class mapAiGatewayCustomProvidersModelsCreateOutputCatalogModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputCatalogModel:
        return AiGatewayCustomProvidersModelsCreateOutputCatalogModel(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputCatalogModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite:
        return AiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingText:
        return AiGatewayCustomProvidersModelsCreateOutputPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite:
        return AiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingImage:
        return AiGatewayCustomProvidersModelsCreateOutputPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite:
        return AiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingAudio:
        return AiGatewayCustomProvidersModelsCreateOutputPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite:
        return AiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingVideo:
        return AiGatewayCustomProvidersModelsCreateOutputPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite:
        return AiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingContextTiers:
        return AiGatewayCustomProvidersModelsCreateOutputPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingUnits:
        return AiGatewayCustomProvidersModelsCreateOutputPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite:
        return AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates:
        return AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricingConditions:
        return AiGatewayCustomProvidersModelsCreateOutputPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutputPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutputPricing:
        return AiGatewayCustomProvidersModelsCreateOutputPricing(
        currency=data.get('currency'),
        text=mapAiGatewayCustomProvidersModelsCreateOutputPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapAiGatewayCustomProvidersModelsCreateOutputPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapAiGatewayCustomProvidersModelsCreateOutputPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapAiGatewayCustomProvidersModelsCreateOutputPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapAiGatewayCustomProvidersModelsCreateOutputPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapAiGatewayCustomProvidersModelsCreateOutputPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapAiGatewayCustomProvidersModelsCreateOutputPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutputPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateOutput:
        return AiGatewayCustomProvidersModelsCreateOutput(
        object=data.get('object'),
        id=data.get('id'),
        custom_provider_id=data.get('custom_provider_id'),
        vendor_model_id=data.get('vendor_model_id'),
        model_name=data.get('model_name'),
        name=data.get('name'),
        owned_by=data.get('owned_by'),
        source=data.get('source'),
        enabled=data.get('enabled'),
        availability=data.get('availability'),
        mapping=data.get('mapping'),
        catalog_model=mapAiGatewayCustomProvidersModelsCreateOutputCatalogModel.from_dict(data.get('catalog_model')) if data.get('catalog_model') else None,
        pricing=mapAiGatewayCustomProvidersModelsCreateOutputPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        missing_since=datetime.fromisoformat(data.get('missing_since').replace('Z', '+00:00')) if data.get('missing_since') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingText:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingImage:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingAudio:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingVideo:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingContextTiers:
    min_input_tokens: float
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite]] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class AiGatewayCustomProvidersModelsCreateBodyPricing:
    currency: str
    text: Optional[AiGatewayCustomProvidersModelsCreateBodyPricingText] = None
    image: Optional[AiGatewayCustomProvidersModelsCreateBodyPricingImage] = None
    audio: Optional[AiGatewayCustomProvidersModelsCreateBodyPricingAudio] = None
    video: Optional[AiGatewayCustomProvidersModelsCreateBodyPricingVideo] = None
    context_tiers: Optional[List[AiGatewayCustomProvidersModelsCreateBodyPricingContextTiers]] = None
    units: Optional[List[AiGatewayCustomProvidersModelsCreateBodyPricingUnits]] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsCreateBody:
    vendor_model_id: str
    name: Optional[str] = None
    enabled: Optional[bool] = None
    catalog_model: Optional[str] = None
    pricing: Optional[AiGatewayCustomProvidersModelsCreateBodyPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None


class mapAiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite:
        return AiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingText:
        return AiGatewayCustomProvidersModelsCreateBodyPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite:
        return AiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingImage:
        return AiGatewayCustomProvidersModelsCreateBodyPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite:
        return AiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingAudio:
        return AiGatewayCustomProvidersModelsCreateBodyPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite:
        return AiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingVideo:
        return AiGatewayCustomProvidersModelsCreateBodyPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite:
        return AiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingContextTiers:
        return AiGatewayCustomProvidersModelsCreateBodyPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricingUnits:
        return AiGatewayCustomProvidersModelsCreateBodyPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBodyPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBodyPricing:
        return AiGatewayCustomProvidersModelsCreateBodyPricing(
        currency=data.get('currency'),
        text=mapAiGatewayCustomProvidersModelsCreateBodyPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapAiGatewayCustomProvidersModelsCreateBodyPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapAiGatewayCustomProvidersModelsCreateBodyPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapAiGatewayCustomProvidersModelsCreateBodyPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapAiGatewayCustomProvidersModelsCreateBodyPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapAiGatewayCustomProvidersModelsCreateBodyPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBodyPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsCreateBody:
        return AiGatewayCustomProvidersModelsCreateBody(
        vendor_model_id=data.get('vendor_model_id'),
        name=data.get('name'),
        enabled=data.get('enabled'),
        catalog_model=data.get('catalog_model'),
        pricing=mapAiGatewayCustomProvidersModelsCreateBodyPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

