from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputCatalogModel:
    id: str
    slug: str
    name: str
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingText:
    cache_write: List[AiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingImage:
    cache_write: List[AiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingAudio:
    cache_write: List[AiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingVideo:
    cache_write: List[AiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers:
    min_input_tokens: float
    cache_write: List[AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates:
    cache_write: List[AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricingConditions:
    label: str
    description: str
    modality: str
    rates: AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutputPricing:
    currency: str
    context_tiers: List[AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers]
    units: List[AiGatewayCustomProvidersModelsUpdateOutputPricingUnits]
    conditions: List[AiGatewayCustomProvidersModelsUpdateOutputPricingConditions]
    text: Optional[AiGatewayCustomProvidersModelsUpdateOutputPricingText] = None
    image: Optional[AiGatewayCustomProvidersModelsUpdateOutputPricingImage] = None
    audio: Optional[AiGatewayCustomProvidersModelsUpdateOutputPricingAudio] = None
    video: Optional[AiGatewayCustomProvidersModelsUpdateOutputPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateOutput:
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
    catalog_model: Optional[AiGatewayCustomProvidersModelsUpdateOutputCatalogModel] = None
    pricing: Optional[AiGatewayCustomProvidersModelsUpdateOutputPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None
    last_seen_at: Optional[datetime] = None
    missing_since: Optional[datetime] = None


class mapAiGatewayCustomProvidersModelsUpdateOutputCatalogModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputCatalogModel:
        return AiGatewayCustomProvidersModelsUpdateOutputCatalogModel(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputCatalogModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingText:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingImage:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingAudio:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingVideo:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingUnits:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricingConditions:
        return AiGatewayCustomProvidersModelsUpdateOutputPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutputPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutputPricing:
        return AiGatewayCustomProvidersModelsUpdateOutputPricing(
        currency=data.get('currency'),
        text=mapAiGatewayCustomProvidersModelsUpdateOutputPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapAiGatewayCustomProvidersModelsUpdateOutputPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapAiGatewayCustomProvidersModelsUpdateOutputPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapAiGatewayCustomProvidersModelsUpdateOutputPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapAiGatewayCustomProvidersModelsUpdateOutputPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapAiGatewayCustomProvidersModelsUpdateOutputPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutputPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateOutput:
        return AiGatewayCustomProvidersModelsUpdateOutput(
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
        catalog_model=mapAiGatewayCustomProvidersModelsUpdateOutputCatalogModel.from_dict(data.get('catalog_model')) if data.get('catalog_model') else None,
        pricing=mapAiGatewayCustomProvidersModelsUpdateOutputPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        missing_since=datetime.fromisoformat(data.get('missing_since').replace('Z', '+00:00')) if data.get('missing_since') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingText:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingImage:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingAudio:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingVideo:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers:
    min_input_tokens: float
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite]] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class AiGatewayCustomProvidersModelsUpdateBodyPricing:
    currency: str
    text: Optional[AiGatewayCustomProvidersModelsUpdateBodyPricingText] = None
    image: Optional[AiGatewayCustomProvidersModelsUpdateBodyPricingImage] = None
    audio: Optional[AiGatewayCustomProvidersModelsUpdateBodyPricingAudio] = None
    video: Optional[AiGatewayCustomProvidersModelsUpdateBodyPricingVideo] = None
    context_tiers: Optional[List[AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers]] = None
    units: Optional[List[AiGatewayCustomProvidersModelsUpdateBodyPricingUnits]] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class AiGatewayCustomProvidersModelsUpdateBody:
    name: Optional[str] = None
    enabled: Optional[bool] = None
    catalog_model: Optional[str] = None
    pricing: Optional[AiGatewayCustomProvidersModelsUpdateBodyPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None


class mapAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingText:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingImage:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingAudio:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingVideo:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricingUnits:
        return AiGatewayCustomProvidersModelsUpdateBodyPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBodyPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBodyPricing:
        return AiGatewayCustomProvidersModelsUpdateBodyPricing(
        currency=data.get('currency'),
        text=mapAiGatewayCustomProvidersModelsUpdateBodyPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapAiGatewayCustomProvidersModelsUpdateBodyPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapAiGatewayCustomProvidersModelsUpdateBodyPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapAiGatewayCustomProvidersModelsUpdateBodyPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapAiGatewayCustomProvidersModelsUpdateBodyPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBodyPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapAiGatewayCustomProvidersModelsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> AiGatewayCustomProvidersModelsUpdateBody:
        return AiGatewayCustomProvidersModelsUpdateBody(
        name=data.get('name'),
        enabled=data.get('enabled'),
        catalog_model=data.get('catalog_model'),
        pricing=mapAiGatewayCustomProvidersModelsUpdateBodyPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens')
        )

    @staticmethod
    def to_dict(value: Union[AiGatewayCustomProvidersModelsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

