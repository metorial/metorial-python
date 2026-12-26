from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputCatalogModel:
    id: str
    slug: str
    name: str
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingText:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImage:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudio:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideo:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiers:
    min_input_tokens: float
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditions:
    label: str
    description: str
    modality: str
    rates: DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricing:
    currency: str
    context_tiers: List[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiers]
    units: List[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingUnits]
    conditions: List[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditions]
    text: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingText] = None
    image: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImage] = None
    audio: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudio] = None
    video: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateOutput:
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
    catalog_model: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputCatalogModel] = None
    pricing: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None
    last_seen_at: Optional[datetime] = None
    missing_since: Optional[datetime] = None


class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputCatalogModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputCatalogModel:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputCatalogModel(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputCatalogModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingText:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImage:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudio:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideo:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiers:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingUnits:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditions:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricing:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricing(
        currency=data.get('currency'),
        text=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateOutput:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateOutput(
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
        catalog_model=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputCatalogModel.from_dict(data.get('catalog_model')) if data.get('catalog_model') else None,
        pricing=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateOutputPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        missing_since=datetime.fromisoformat(data.get('missing_since').replace('Z', '+00:00')) if data.get('missing_since') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingText:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImage:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudio:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideo:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiers:
    min_input_tokens: float
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite]] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricing:
    currency: str
    text: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingText] = None
    image: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImage] = None
    audio: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudio] = None
    video: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideo] = None
    context_tiers: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiers]] = None
    units: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingUnits]] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsCreateBody:
    vendor_model_id: str
    name: Optional[str] = None
    enabled: Optional[bool] = None
    catalog_model: Optional[str] = None
    pricing: Optional[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None


class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingText:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImage:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudio:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideo:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiers:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingUnits:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricing:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricing(
        currency=data.get('currency'),
        text=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsCreateBody:
        return DashboardInstanceAiGatewayCustomProvidersModelsCreateBody(
        vendor_model_id=data.get('vendor_model_id'),
        name=data.get('name'),
        enabled=data.get('enabled'),
        catalog_model=data.get('catalog_model'),
        pricing=mapDashboardInstanceAiGatewayCustomProvidersModelsCreateBodyPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsCreateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

