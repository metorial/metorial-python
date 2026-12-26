from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceConnectorsFlowGetOutput, DashboardInstanceConnectorsFlowGetOutput, mapDashboardInstanceConnectorsFlowPreviewEntitlementOutput, DashboardInstanceConnectorsFlowPreviewEntitlementOutput, mapDashboardInstanceConnectorsFlowPreviewEntitlementBody, DashboardInstanceConnectorsFlowPreviewEntitlementBody, mapDashboardInstanceConnectorsFlowPublishOutput, DashboardInstanceConnectorsFlowPublishOutput, mapDashboardInstanceConnectorsFlowPublishBody, DashboardInstanceConnectorsFlowPublishBody, mapDashboardInstanceConnectorsFlowRollbackOutput, DashboardInstanceConnectorsFlowRollbackOutput, mapDashboardInstanceConnectorsFlowRollbackBody, DashboardInstanceConnectorsFlowRollbackBody, mapDashboardInstanceConnectorsFlowResetOutput, DashboardInstanceConnectorsFlowResetOutput

class MetorialDashboardInstanceConnectorsFlowEndpoint(BaseMetorialEndpoint):
    """A connector flow decides which tools, prompts and resources of a connector’s integrations each audience sees, and which checks run on calls. Every connector has one; while it is basic, consumers get every tool of every integration."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self, instance_id: str, connector_id: str) -> DashboardInstanceConnectorsFlowGetOutput:
        """
    Get connector flow
    Retrieves the flow of a connector, including the draft, its problems and the published version. A basic flow returns the generated draft.

    :param instance_id: str
    :param connector_id: str
    :return: DashboardInstanceConnectorsFlowGetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow']
        )
        return self._get(request).transform(mapDashboardInstanceConnectorsFlowGetOutput.from_dict)

    def preview_entitlement(self, instance_id: str, connector_id: str, *, consumer_profile_id: Optional[str] = None, consumer_group_ids: Optional[List[str]] = None) -> DashboardInstanceConnectorsFlowPreviewEntitlementOutput:
        """
    Preview connector flow entitlement
    Shows which providers a consumer, or a member of exactly the given groups, would be asked to connect under the saved draft, with their credential options. Nothing is published or stored.

    :param instance_id: str
    :param connector_id: str
    :param consumer_profile_id: Optional[str] (optional)
    :param consumer_group_ids: Optional[List[str]] (optional)
    :return: DashboardInstanceConnectorsFlowPreviewEntitlementOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if consumer_profile_id is not None:
            body_dict["consumer_profile_id"] = consumer_profile_id
        if consumer_group_ids is not None:
            body_dict["consumer_group_ids"] = consumer_group_ids

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'preview-entitlement'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceConnectorsFlowPreviewEntitlementOutput.from_dict)

    def publish(self, instance_id: str, connector_id: str, *, expected_revision: float, message: Optional[str] = None, confirm_breaking: Optional[bool] = None, adopt_audience_ids: Optional[List[str]] = None) -> DashboardInstanceConnectorsFlowPublishOutput:
        """
    Publish connector flow
    Publishes the draft as a new version through a `publish` commit. The version then serves new connections, and integration providers the flow does not use stop being exposed. A draft with code blocks returns a `pending` commit while its code builds; poll the version until it is `ready` or `failed`. Fails with `connector_flow_has_problems` while the draft has errors, with `breaking_changes_unconfirmed` for unconfirmed breaking changes, and with `audience_adoption_required` when an audience returns with earlier grants.

    :param instance_id: str
    :param connector_id: str
    :param expected_revision: float
    :param message: Optional[str] (optional)
    :param confirm_breaking: Optional[bool] (optional)
    :param adopt_audience_ids: Optional[List[str]] (optional)
    :return: DashboardInstanceConnectorsFlowPublishOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["expected_revision"] = expected_revision
        if message is not None:
            body_dict["message"] = message
        if confirm_breaking is not None:
            body_dict["confirm_breaking"] = confirm_breaking
        if adopt_audience_ids is not None:
            body_dict["adopt_audience_ids"] = adopt_audience_ids

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'publish'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceConnectorsFlowPublishOutput.from_dict)

    def rollback(self, instance_id: str, connector_id: str, *, connector_flow_version_id: str, message: Optional[str] = None, confirm_breaking: Optional[bool] = None, adopt_audience_ids: Optional[List[str]] = None) -> DashboardInstanceConnectorsFlowRollbackOutput:
        """
    Roll back connector flow
    Makes an earlier version the published one again through a `rollback` commit. The draft is unchanged. Fails when the version never finished publishing or uses integration providers that were archived since, and needs the same confirmations as publishing.

    :param instance_id: str
    :param connector_id: str
    :param connector_flow_version_id: str
    :param message: Optional[str] (optional)
    :param confirm_breaking: Optional[bool] (optional)
    :param adopt_audience_ids: Optional[List[str]] (optional)
    :return: DashboardInstanceConnectorsFlowRollbackOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["connector_flow_version_id"] = connector_flow_version_id
        if message is not None:
            body_dict["message"] = message
        if confirm_breaking is not None:
            body_dict["confirm_breaking"] = confirm_breaking
        if adopt_audience_ids is not None:
            body_dict["adopt_audience_ids"] = adopt_audience_ids

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'rollback'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceConnectorsFlowRollbackOutput.from_dict)

    def reset(self, instance_id: str, connector_id: str) -> DashboardInstanceConnectorsFlowResetOutput:
        """
    Reset connector flow
    Switches the flow back to basic: consumers get every tool of every integration of the connector again. The draft is discarded; versions and commits are kept.

    :param instance_id: str
    :param connector_id: str
    :return: DashboardInstanceConnectorsFlowResetOutput
    """
        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'connectors', connector_id, 'flow', 'reset']
        )
        return self._post(request).transform(mapDashboardInstanceConnectorsFlowResetOutput.from_dict)