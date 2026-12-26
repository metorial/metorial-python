from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCustomProvidersModelsGetOutputCatalogModel:
    id: str
    slug: str
    name: str
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingText:
    cache_write: List[AiGatewayCustomProvidersModelsGetOutputPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingImage:
    cache_write: List[AiGatewayCustomProvidersModelsGetOutputPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingAudio:
    cache_write: List[AiGatewayCustomProvidersModelsGetOutputPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingVideo:
    cache_write: List[AiGatewayCustomProvidersModelsGetOutputPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingContextTiers:
    min_input_tokens: float
    cache_write: List[AiGatewayCustomProvidersModelsGetOutputPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingConditionsRates:
    cache_write: List[AiGatewayCustomProvidersModelsGetOutputPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricingConditions:
    label: str
    description: str
    modality: str
    rates: AiGatewayCustomProvidersModelsGetOutputPricingConditionsRates
@dataclass
class AiGatewayCustomProvidersModelsGetOutputPricing:
    currency: str
    context_tiers: List[AiGatewayCustomProvidersModelsGetOutputPricingContextTiers]
    units: List[AiGatewayCustomProvidersModelsGetOutputPricingUnits]
    conditions: List[AiGatewayCustomProvidersModelsGetOutputPricingConditions]
    text: Optional[AiGatewayCustomProvidersModelsGetOutputPricingText] = None
    image: Optional[AiGatewayCustomProvidersModelsGetOutputPricingImage] = None
    audio: Optional[AiGatewayCustomProvidersModelsGetOutputPricingAudio] = None
    video: Optional[AiGatewayCustomProvidersModelsGetOutputPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsGetOutput:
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
    catalog_model: Optional[AiGatewayCustomProvidersModelsGetOutputCatalogModel] = None
    pricing: Optional[AiGatewayCustomProvidersModelsGetOutputPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None
    last_seen_at: Optional[datetime] = None
    missing_since: Optional[datetime] = None


class mapAiGatewayCustomProvidersModelsGetOutputCatalogModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputCatalogModel:
        return AiGatewayCustomProvidersModelsGetOutputCatalogModel(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputCatalogModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingTextCacheWrite:
        return AiGatewayCustomProvidersModelsGetOutputPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingText:
        return AiGatewayCustomProvidersModelsGetOutputPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsGetOutputPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingImageCacheWrite:
        return AiGatewayCustomProvidersModelsGetOutputPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingImage:
        return AiGatewayCustomProvidersModelsGetOutputPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsGetOutputPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingAudioCacheWrite:
        return AiGatewayCustomProvidersModelsGetOutputPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingAudio:
        return AiGatewayCustomProvidersModelsGetOutputPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsGetOutputPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingVideoCacheWrite:
        return AiGatewayCustomProvidersModelsGetOutputPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingVideo:
        return AiGatewayCustomProvidersModelsGetOutputPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsGetOutputPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingContextTiersCacheWrite:
        return AiGatewayCustomProvidersModelsGetOutputPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingContextTiers:
        return AiGatewayCustomProvidersModelsGetOutputPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsGetOutputPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingUnits:
        return AiGatewayCustomProvidersModelsGetOutputPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingConditionsRatesCacheWrite:
        return AiGatewayCustomProvidersModelsGetOutputPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingConditionsRates:
        return AiGatewayCustomProvidersModelsGetOutputPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsGetOutputPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricingConditions:
        return AiGatewayCustomProvidersModelsGetOutputPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapAiGatewayCustomProvidersModelsGetOutputPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutputPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutputPricing:
        return AiGatewayCustomProvidersModelsGetOutputPricing(
        currency=data.get('currency'),
        text=mapAiGatewayCustomProvidersModelsGetOutputPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapAiGatewayCustomProvidersModelsGetOutputPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapAiGatewayCustomProvidersModelsGetOutputPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapAiGatewayCustomProvidersModelsGetOutputPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapAiGatewayCustomProvidersModelsGetOutputPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapAiGatewayCustomProvidersModelsGetOutputPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapAiGatewayCustomProvidersModelsGetOutputPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutputPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsGetOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsGetOutput:
        return AiGatewayCustomProvidersModelsGetOutput(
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
        catalog_model=mapAiGatewayCustomProvidersModelsGetOutputCatalogModel.from_dict(data.get('catalog_model')) if data.get('catalog_model') else None,
        pricing=mapAiGatewayCustomProvidersModelsGetOutputPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        missing_since=datetime.fromisoformat(data.get('missing_since').replace('Z', '+00:00')) if data.get('missing_since') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsGetOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

