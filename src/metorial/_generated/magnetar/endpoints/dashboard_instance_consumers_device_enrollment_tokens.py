from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConsumersDeviceEnrollmentTokensListOutput, DashboardInstanceConsumersDeviceEnrollmentTokensListOutput, mapDashboardInstanceConsumersDeviceEnrollmentTokensListQuery, DashboardInstanceConsumersDeviceEnrollmentTokensListQuery, mapDashboardInstanceConsumersDeviceEnrollmentTokensGetOutput, DashboardInstanceConsumersDeviceEnrollmentTokensGetOutput, mapDashboardInstanceConsumersDeviceEnrollmentTokensCreateOutput, DashboardInstanceConsumersDeviceEnrollmentTokensCreateOutput, mapDashboardInstanceConsumersDeviceEnrollmentTokensCreateBody, DashboardInstanceConsumersDeviceEnrollmentTokensCreateBody, mapDashboardInstanceConsumersDeviceEnrollmentTokensRevokeOutput, DashboardInstanceConsumersDeviceEnrollmentTokensRevokeOutput, mapDashboardInstanceConsumersDeviceEnrollmentTokensRevokeDevicesOutput, DashboardInstanceConsumersDeviceEnrollmentTokensRevokeDevicesOutput

class MetorialDashboardInstanceConsumersDeviceEnrollmentTokensEndpoint(BaseMetorialEndpoint):
    """A consumer device enrollment token is a secret your device management tool uses to install Metorial Desktop without anyone signing in. Each device it installs stays `pending` until a person signs in on it."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, status: Optional[Union[str, List[str]]] = None) -> DashboardInstanceConsumersDeviceEnrollmentTokensListOutput:
        """
    List consumer device enrollment tokens
    Returns a paginated list of consumer device enrollment tokens.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param status: Optional[Union[str, List[str]]] (optional)
    :return: DashboardInstanceConsumersDeviceEnrollmentTokensListOutput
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
        if status is not None:
            query_dict["status"] = status

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'consumer-device-enrollment-tokens'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceConsumersDeviceEnrollmentTokensListOutput.from_dict)

    def get(self, instance_id: str, consumer_device_enrollment_token_id: str) -> DashboardInstanceConsumersDeviceEnrollmentTokensGetOutput:
        """
    Get consumer device enrollment token
    Retrieves a consumer device enrollment token. The token itself is not included.

    :param instance_id: str
    :param consumer_device_enrollment_token_id: str
    :return: DashboardInstanceConsumersDeviceEnrollmentTokensGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'consumer-device-enrollment-tokens', consumer_device_enrollment_token_id]
        )
        return self._get(request).transform(mapDashboardInstanceConsumersDeviceEnrollmentTokensGetOutput.from_dict)

    def create(self, instance_id: str, *, name: str, expires_at: Optional[datetime] = None, max_uses: Optional[float] = None) -> DashboardInstanceConsumersDeviceEnrollmentTokensCreateOutput:
        """
    Create consumer device enrollment token
    Creates a consumer device enrollment token. The response is the only one that contains the token itself. An instance can have at most 20 active tokens.

    :param instance_id: str
    :param name: str
    :param expires_at: Optional[datetime] (optional)
    :param max_uses: Optional[float] (optional)
    :return: DashboardInstanceConsumersDeviceEnrollmentTokensCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["name"] = name
        if expires_at is not None:
            body_dict["expires_at"] = expires_at
        if max_uses is not None:
            body_dict["max_uses"] = max_uses

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'consumer-device-enrollment-tokens'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceConsumersDeviceEnrollmentTokensCreateOutput.from_dict)

    def revoke(self, instance_id: str, consumer_device_enrollment_token_id: str) -> DashboardInstanceConsumersDeviceEnrollmentTokensRevokeOutput:
        """
    Revoke consumer device enrollment token
    Revokes a consumer device enrollment token, so it enrolls no more devices. Devices it already enrolled keep working. This cannot be undone.

    :param instance_id: str
    :param consumer_device_enrollment_token_id: str
    :return: DashboardInstanceConsumersDeviceEnrollmentTokensRevokeOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'consumer-device-enrollment-tokens', consumer_device_enrollment_token_id, 'revoke']
        )
        return self._post(request).transform(mapDashboardInstanceConsumersDeviceEnrollmentTokensRevokeOutput.from_dict)

    def revoke_devices(self, instance_id: str, consumer_device_enrollment_token_id: str) -> DashboardInstanceConsumersDeviceEnrollmentTokensRevokeDevicesOutput:
        """
    Revoke consumer device enrollment token devices
    Queues revocation of the devices pending on this token when the request is made. Devices enrolled later or signed in before revocation are unaffected. The token stays as it is.

    :param instance_id: str
    :param consumer_device_enrollment_token_id: str
    :return: DashboardInstanceConsumersDeviceEnrollmentTokensRevokeDevicesOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'consumer-device-enrollment-tokens', consumer_device_enrollment_token_id, 'revoke-devices']
        )
        return self._post(request).transform(mapDashboardInstanceConsumersDeviceEnrollmentTokensRevokeDevicesOutput.from_dict)