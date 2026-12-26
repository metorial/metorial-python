from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceFilesLinksListOutput, DashboardInstanceFilesLinksListOutput, mapDashboardInstanceFilesLinksListQuery, DashboardInstanceFilesLinksListQuery, mapDashboardInstanceFilesLinksGetOutput, DashboardInstanceFilesLinksGetOutput, mapDashboardInstanceFilesLinksCreateOutput, DashboardInstanceFilesLinksCreateOutput, mapDashboardInstanceFilesLinksCreateBody, DashboardInstanceFilesLinksCreateBody, mapDashboardInstanceFilesLinksDeleteOutput, DashboardInstanceFilesLinksDeleteOutput

class MetorialDashboardInstanceFilesLinksEndpoint(BaseMetorialEndpoint):
    """A file link is a public URL for a file. Anyone with the link can download the file without authenticating, until the link expires or is deleted."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, file_id: Optional[str] = None) -> DashboardInstanceFilesLinksListOutput:
        """
    List file links
    Returns a paginated list of file links. Links to files written by exports are left out.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param file_id: Optional[str] (optional)
    :return: DashboardInstanceFilesLinksListOutput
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
        if file_id is not None:
            query_dict["file_id"] = file_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'file-links'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceFilesLinksListOutput.from_dict)

    def get(self, instance_id: str, link_id: str) -> DashboardInstanceFilesLinksGetOutput:
        """
    Get file link
    Retrieves a file link. Links to files written by exports are not found here.

    :param instance_id: str
    :param link_id: str
    :return: DashboardInstanceFilesLinksGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'file-links', link_id]
        )
        return self._get(request).transform(mapDashboardInstanceFilesLinksGetOutput.from_dict)

    def create(self, instance_id: str, *, file_id: str, expires_at: Optional[datetime] = None) -> DashboardInstanceFilesLinksCreateOutput:
        """
    Create file link
    Creates a link for a file. Files written by exports cannot be linked here; create a download link through the export instead.

    :param instance_id: str
    :param file_id: str
    :param expires_at: Optional[datetime] (optional)
    :return: DashboardInstanceFilesLinksCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["file_id"] = file_id
        if expires_at is not None:
            body_dict["expires_at"] = expires_at

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'file-links'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceFilesLinksCreateOutput.from_dict)

    def delete(self, instance_id: str, link_id: str) -> DashboardInstanceFilesLinksDeleteOutput:
        """
    Delete file link
    Deletes a file link. The file itself is kept.

    :param instance_id: str
    :param link_id: str
    :return: DashboardInstanceFilesLinksDeleteOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'file-links', link_id]
        )
        return self._delete(request).transform(mapDashboardInstanceFilesLinksDeleteOutput.from_dict)