from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputCatalogModel:
    id: str
    slug: str
    name: str
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingText:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImage:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudio:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideo:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers:
    min_input_tokens: float
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingUnits:
    modality: str
    direction: str
    unit: str
    price: float
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite:
    price: float
    ttl: Optional[str] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates:
    cache_write: List[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite]
    input: Optional[float] = None
    output: Optional[float] = None
    cache_read: Optional[float] = None
    reasoning: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditions:
    label: str
    description: str
    modality: str
    rates: DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricing:
    currency: str
    context_tiers: List[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers]
    units: List[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingUnits]
    conditions: List[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditions]
    text: Optional[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingText] = None
    image: Optional[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImage] = None
    audio: Optional[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudio] = None
    video: Optional[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideo] = None
    web_search_per_1_k: Optional[float] = None
@dataclass
class DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput:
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
    catalog_model: Optional[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputCatalogModel] = None
    pricing: Optional[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricing] = None
    context_tokens: Optional[float] = None
    output_tokens: Optional[float] = None
    last_seen_at: Optional[datetime] = None
    missing_since: Optional[datetime] = None


class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputCatalogModel:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputCatalogModel:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputCatalogModel(
        id=data.get('id'),
        slug=data.get('slug'),
        name=data.get('name')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputCatalogModel, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingText:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingText:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingText(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingTextCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingText, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImage:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImage(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImageCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudio:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudio:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudio(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudioCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudio, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideo:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideo:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideo(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideoCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideo, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers(
        min_input_tokens=data.get('min_input_tokens'),
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiersCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingUnits:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingUnits:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingUnits(
        modality=data.get('modality'),
        direction=data.get('direction'),
        unit=data.get('unit'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingUnits, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite(
        ttl=data.get('ttl'),
        price=data.get('price')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates(
        input=data.get('input'),
        output=data.get('output'),
        cache_read=data.get('cache_read'),
        cache_write=[mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRatesCacheWrite.from_dict(item) for item in data.get('cache_write', []) if item],
        reasoning=data.get('reasoning')
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditions:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditions:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditions(
        label=data.get('label'),
        description=data.get('description'),
        modality=data.get('modality'),
        rates=mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditionsRates.from_dict(data.get('rates')) if data.get('rates') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditions, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricing:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricing:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricing(
        currency=data.get('currency'),
        text=mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingText.from_dict(data.get('text')) if data.get('text') else None,
        image=mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingImage.from_dict(data.get('image')) if data.get('image') else None,
        audio=mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingAudio.from_dict(data.get('audio')) if data.get('audio') else None,
        video=mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingVideo.from_dict(data.get('video')) if data.get('video') else None,
        context_tiers=[mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingContextTiers.from_dict(item) for item in data.get('context_tiers', []) if item],
        units=[mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingUnits.from_dict(item) for item in data.get('units', []) if item],
        web_search_per_1_k=data.get('web_search_per_1k'),
        conditions=[mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricingConditions.from_dict(item) for item in data.get('conditions', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricing, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput:
        return DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput(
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
        catalog_model=mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputCatalogModel.from_dict(data.get('catalog_model')) if data.get('catalog_model') else None,
        pricing=mapDashboardInstanceAiGatewayCustomProvidersModelsDeleteOutputPricing.from_dict(data.get('pricing')) if data.get('pricing') else None,
        context_tokens=data.get('context_tokens'),
        output_tokens=data.get('output_tokens'),
        last_seen_at=datetime.fromisoformat(data.get('last_seen_at').replace('Z', '+00:00')) if data.get('last_seen_at') else None,
        missing_since=datetime.fromisoformat(data.get('missing_since').replace('Z', '+00:00')) if data.get('missing_since') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[DashboardInstanceAiGatewayCustomProvidersModelsDeleteOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

