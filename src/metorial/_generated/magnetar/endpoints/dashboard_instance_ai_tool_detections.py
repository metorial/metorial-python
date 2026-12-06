from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiToolDetectionsListOutput, DashboardInstanceAiToolDetectionsListOutput, mapDashboardInstanceAiToolDetectionsListQuery, DashboardInstanceAiToolDetectionsListQuery

class MetorialDashboardInstanceAiToolDetectionsEndpoint(BaseMetorialEndpoint):
    """An AI tool detection records that Metorial Desktop found an AI tool on an enrolled device. It is updated by every report the device sends and marked gone once a report leaves the tool out."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, consumer_id: Optional[Union[str, List[str]]] = None, consumer_profile_id: Optional[Union[str, List[str]]] = None, consumer_device_id: Optional[Union[str, List[str]]] = None, tool_key: Optional[Union[str, List[str]]] = None, policy_status: Optional[Union[str, List[str]]] = None, status: Optional[Union[str, List[str]]] = None) -> DashboardInstanceAiToolDetectionsListOutput:
        """
    List AI tool detections
    Returns a paginated list of AI tool detections on signed-in devices. By default only tools the devices still report are returned.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param consumer_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_profile_id: Optional[Union[str, List[str]]] (optional)
    :param consumer_device_id: Optional[Union[str, List[str]]] (optional)
    :param tool_key: Optional[Union[str, List[str]]] (optional)
    :param policy_status: Optional[Union[str, List[str]]] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceAiToolDetectionsListOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if limit is not None:
            query_dict["limit"] = limit
        if after is not None:
            query_dict["after"] = after
        if before is not None:
            query_dict["before"] = before
        if cursor is not None:
            query_dict["cursor"] = cursor
        if order is not None:
            query_dict["order"] = order
        if consumer_id is not None:
            query_dict["consumer_id"] = consumer_id
        if consumer_profile_id is not None:
            query_dict["consumer_profile_id"] = consumer_profile_id
        if consumer_device_id is not None:
            query_dict["consumer_device_id"] = consumer_device_id
        if tool_key is not None:
            query_dict["tool_key"] = tool_key
        if policy_status is not None:
            query_dict["policy_status"] = policy_status
        if status is not None:
            query_dict["status"] = status

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-tool-detections'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiToolDetectionsListOutput.from_dict)