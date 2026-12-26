from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel:
    id: str
    slug: str
    name: str
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers:
    min_input_tokens: float
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions:
    label: str
    description: str
    modality: str
    rates: ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing:
    currency: str
    context_tiers: List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers]
    units: List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits]
    conditions: List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions]
    text: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText] = None
    image: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage] = None
    audio: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio] = None
    video: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutput:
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
    catalog_model: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel] = None
    pricing: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None
    last_seen_at: Optional[datetime] = None
    missing_since: Optional[datetime] = None


class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing(
        currency=data.get('currency'),
        text=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutput:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutput(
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
        catalog_model=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel.from_dict(data.get('catalog_model')) if data.get('catalog_model') else None,
        pricing=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        missing_since=datetime.fromisoformat(data.get('missing_since').replace('Z', '+00:00')) if data.get('missing_since') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers:
    min_input_tokens: float
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite]] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing:
    currency: str
    text: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText] = None
    image: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage] = None
    audio: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio] = None
    video: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo] = None
    context_tiers: Optional[List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers]] = None
    units: Optional[List[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits]] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsUpdateBody:
    name: Optional[str] = None
    enabled: Optional[bool] = None
    catalog_model: Optional[str] = None
    pricing: Optional[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None


class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing(
        currency=data.get('currency'),
        text=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsUpdateBody:
        return ManagementInstanceAiGatewayCustomProvidersModelsUpdateBody(
        name=data.get('name'),
        enabled=data.get('enabled'),
        catalog_model=data.get('catalog_model'),
        pricing=mapManagementInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

