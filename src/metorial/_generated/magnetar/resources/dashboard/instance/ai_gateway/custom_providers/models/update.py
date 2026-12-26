from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel:
    id: str
    slug: str
    name: str
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers:
    min_input_tokens: float
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions:
    label: str
    description: str
    modality: str
    rates: DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing:
    currency: str
    context_tiers: List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers]
    units: List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits]
    conditions: List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions]
    text: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText] = None
    image: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage] = None
    audio: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio] = None
    video: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput:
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
    catalog_model: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel] = None
    pricing: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None
    last_seen_at: Optional[datetime] = None
    missing_since: Optional[datetime] = None


class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing(
        currency=data.get('currency'),
        text=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput(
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
        catalog_model=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputCatalogModel.from_dict(data.get('catalog_model')) if data.get('catalog_model') else None,
        pricing=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateOutputPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        missing_since=datetime.fromisoformat(data.get('missing_since').replace('Z', '+00:00')) if data.get('missing_since') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo:
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite]] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers:
    min_input_tokens: float
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    cache_write: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite]] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing:
    currency: str
    text: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText] = None
    image: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage] = None
    audio: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio] = None
    video: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo] = None
    context_tiers: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers]] = None
    units: Optional[List[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits]] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsUpdateBody:
    name: Optional[str] = None
    enabled: Optional[bool] = None
    catalog_model: Optional[str] = None
    pricing: Optional[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None


class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing(
        currency=data.get('currency'),
        text=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsUpdateBody:
        return DashboardInstanceAiGatewayCustomProvidersModelsUpdateBody(
        name=data.get('name'),
        enabled=data.get('enabled'),
        catalog_model=data.get('catalog_model'),
        pricing=mapDashboardInstanceAiGatewayCustomProvidersModelsUpdateBodyPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsUpdateBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

