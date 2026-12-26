from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsCatalogModel:
    id: str
    slug: str
    name: str
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingText:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImage:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudio:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideo:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiers:
    min_input_tokens: float
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRates:
    cache_write: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditions:
    label: str
    description: str
    modality: str
    rates: ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRates
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricing:
    currency: str
    context_tiers: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiers]
    units: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingUnits]
    conditions: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditions]
    text: Optional[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingText] = None
    image: Optional[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImage] = None
    audio: Optional[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudio] = None
    video: Optional[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputItems:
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
    catalog_model: Optional[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsCatalogModel] = None
    pricing: Optional[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None
    last_seen_at: Optional[datetime] = None
    missing_since: Optional[datetime] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutputPagination:
    has_more_before: bool
    has_more_after: bool
    before: Optional[str] = None
    after: Optional[str] = None
@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListOutput:
    object: str
    items: List[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItems]
    pagination: ManagementInstanceAiGatewayCustomProvidersModelsListOutputPagination


class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsCatalogModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsCatalogModel:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsCatalogModel(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsCatalogModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingTextCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingText:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImageCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImage:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudioCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudio:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideoCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideo:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiersCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiers:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingUnits:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRatesCacheWrite:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRates:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditions:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricing:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricing(
        currency=data.get('currency'),
        text=mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItems:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputItems:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputItems(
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
        catalog_model=mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsCatalogModel.from_dict(data.get('catalog_model')) if data.get('catalog_model') else None,
        pricing=mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItemsPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        missing_since=datetime.fromisoformat(data.get('missing_since').replace('Z', '+00:00')) if data.get('missing_since') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputItems, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutputPagination:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutputPagination:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutputPagination(
        has_more_before=data.get('has_more_before'),
        has_more_after=data.get('has_more_after'),
        before=data.get('before'),
        after=data.get('after')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutputPagination, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapManagementInstanceAiGatewayCustomProvidersModelsListOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListOutput:
        return ManagementInstanceAiGatewayCustomProvidersModelsListOutput(
        object=data.get('object'),
        items=[mapManagementInstanceAiGatewayCustomProvidersModelsListOutputItems.from_dict(item) for item in data.get('items', []) if item],
        pagination=mapManagementInstanceAiGatewayCustomProvidersModelsListOutputPagination.from_dict(data.get('pagination')) if data.get('pagination') else None
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ManagementInstanceAiGatewayCustomProvidersModelsListQuery:
    limit: Optional[float] = None
    after: Optional[str] = None
    before: Optional[str] = None
    cursor: Optional[str] = None
    order: Optional[str] = None
    availability: Optional[Union[str, List[str]]] = None
    search: Optional[str] = None


class mapManagementInstanceAiGatewayCustomProvidersModelsListQuery:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ManagementInstanceAiGatewayCustomProvidersModelsListQuery:
        return ManagementInstanceAiGatewayCustomProvidersModelsListQuery(
        limit=data.get('limit'),
        after=data.get('after'),
        before=data.get('before'),
        cursor=data.get('cursor'),
        order=data.get('order'),
        availability=data.get('availability'),
        search=data.get('search')
        )

    @staticmethod
    def to_dict(value: Union[ManagementInstanceAiGatewayCustomProvidersModelsListQuery, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

