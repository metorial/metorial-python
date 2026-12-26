from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerNotificationsReadAllOutput:
    object: str
    unread_count: float


class mapConsumerNotificationsReadAllOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerNotificationsReadAllOutput:
        return ConsumerNotificationsReadAllOutput(
        object=data.get('object'),
        unread_count=data.get('unread_count')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerNotificationsReadAllOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

