from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputCatalogModel:
    id: str
    slug: str
    name: str
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingText:
    cache_write: List[AiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingImage:
    cache_write: List[AiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingAudio:
    cache_write: List[AiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingVideo:
    cache_write: List[AiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers:
    min_input_tokens: float
    cache_write: List[AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates:
    cache_write: List[AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricingConditions:
    label: str
    description: str
    modality: str
    rates: AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutputPricing:
    currency: str
    context_tiers: List[AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers]
    units: List[AiGatewayCustomProvidersModelsDeleteOutputPricingUnits]
    conditions: List[AiGatewayCustomProvidersModelsDeleteOutputPricingConditions]
    text: Optional[AiGatewayCustomProvidersModelsDeleteOutputPricingText] = None
    image: Optional[AiGatewayCustomProvidersModelsDeleteOutputPricingImage] = None
    audio: Optional[AiGatewayCustomProvidersModelsDeleteOutputPricingAudio] = None
    video: Optional[AiGatewayCustomProvidersModelsDeleteOutputPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsDeleteOutput:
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
    catalog_model: Optional[AiGatewayCustomProvidersModelsDeleteOutputCatalogModel] = None
    pricing: Optional[AiGatewayCustomProvidersModelsDeleteOutputPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None
    last_seen_at: Optional[datetime] = None
    missing_since: Optional[datetime] = None


class mapAiGatewayCustomProvidersModelsDeleteOutputCatalogModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputCatalogModel:
        return AiGatewayCustomProvidersModelsDeleteOutputCatalogModel(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputCatalogModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingText:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingImage:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingAudio:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingVideo:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingUnits:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricingConditions:
        return AiGatewayCustomProvidersModelsDeleteOutputPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutputPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutputPricing:
        return AiGatewayCustomProvidersModelsDeleteOutputPricing(
        currency=data.get('currency'),
        text=mapAiGatewayCustomProvidersModelsDeleteOutputPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapAiGatewayCustomProvidersModelsDeleteOutputPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapAiGatewayCustomProvidersModelsDeleteOutputPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapAiGatewayCustomProvidersModelsDeleteOutputPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapAiGatewayCustomProvidersModelsDeleteOutputPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapAiGatewayCustomProvidersModelsDeleteOutputPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutputPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsDeleteOutput:
        return AiGatewayCustomProvidersModelsDeleteOutput(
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
        catalog_model=mapAiGatewayCustomProvidersModelsDeleteOutputCatalogModel.from_dict(data.get('catalog_model')) if data.get('catalog_model') else None,
        pricing=mapAiGatewayCustomProvidersModelsDeleteOutputPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        missing_since=datetime.fromisoformat(data.get('missing_since').replace('Z', '+00:00')) if data.get('missing_since') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

