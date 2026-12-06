from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayRulesetAssignmentsListOutput, DashboardInstanceAiGatewayRulesetAssignmentsListOutput, mapDashboardInstanceAiGatewayRulesetAssignmentsListQuery, DashboardInstanceAiGatewayRulesetAssignmentsListQuery, mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutput, DashboardInstanceAiGatewayRulesetAssignmentsAssignOutput, mapDashboardInstanceAiGatewayRulesetAssignmentsAssignBody, DashboardInstanceAiGatewayRulesetAssignmentsAssignBody, mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput, DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput, mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignBody, DashboardInstanceAiGatewayRulesetAssignmentsUnassignBody, mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutput, DashboardInstanceAiGatewayRulesetAssignmentsSetOutput, mapDashboardInstanceAiGatewayRulesetAssignmentsSetBody, DashboardInstanceAiGatewayRulesetAssignmentsSetBody

class MetorialDashboardInstanceAiGatewayRulesetAssignmentsEndpoint(BaseMetorialEndpoint):
    """An assignment applies a shared ruleset to a consumer group, a consumer or a token. A subject can have several rulesets, and the order of their priority decides which one wins when they disagree."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, instance_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None, ruleset_id: Optional[str] = None, subject_kind: Optional[str] = None, subject_id: Optional[str] = None) -> DashboardInstanceAiGatewayRulesetAssignmentsListOutput:
        """
    List AI gateway ruleset assignments
    Returns the assignments of a ruleset, or of a consumer group, consumer or token. Pass `ruleset_id`, or `subject_kind` together with `subject_id`.

    :param instance_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :param ruleset_id: Optional[str] (optional)
    :param subject_kind: Optional[str] (optional)
    :param subject_id: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayRulesetAssignmentsListOutput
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
        if ruleset_id is not None:
            query_dict["ruleset_id"] = ruleset_id
        if subject_kind is not None:
            query_dict["subject_kind"] = subject_kind
        if subject_id is not None:
            query_dict["subject_id"] = subject_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'ruleset-assignments'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayRulesetAssignmentsListOutput.from_dict)

    def assign(self, instance_id: str, ruleset_id: str, *, subjects: List[Dict[str, Any]]) -> DashboardInstanceAiGatewayRulesetAssignmentsAssignOutput:
        """
    Assign AI gateway ruleset
    Assigns a ruleset to up to 100 consumer groups, consumers or tokens at once. Subjects that already have it keep their assignment. The everyone group cannot be assigned a ruleset, use the global rules instead.

    :param instance_id: str
    :param ruleset_id: str
    :param subjects: List[Dict[str, Any]]
    :return: DashboardInstanceAiGatewayRulesetAssignmentsAssignOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["subjects"] = subjects

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'rulesets', ruleset_id, 'assignments'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayRulesetAssignmentsAssignOutput.from_dict)

    def unassign(self, instance_id: str, ruleset_id: str, *, subjects: List[Dict[str, Any]]) -> DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput:
        """
    Unassign AI gateway ruleset
    Removes a ruleset from up to 100 consumer groups, consumers or tokens at once. Subjects that do not have it are ignored.

    :param instance_id: str
    :param ruleset_id: str
    :param subjects: List[Dict[str, Any]]
    :return: DashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["subjects"] = subjects

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'rulesets', ruleset_id, 'assignments', 'delete'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayRulesetAssignmentsUnassignOutput.from_dict)

    def set(self, instance_id: str, *, subject: Dict[str, Any], ruleset_ids: List[str]) -> DashboardInstanceAiGatewayRulesetAssignmentsSetOutput:
        """
    Set AI gateway rulesets of a subject
    Replaces the rulesets assigned to one consumer group, consumer or token with the list you send. Rulesets missing from the list are unassigned.

    :param instance_id: str
    :param subject: Dict[str, Any]
    :param ruleset_ids: List[str]
    :return: DashboardInstanceAiGatewayRulesetAssignmentsSetOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["subject"] = subject
        body_dict["ruleset_ids"] = ruleset_ids

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'ruleset-assignments'],
            body=body_dict
        )
        return self._put(request).transform(mapDashboardInstanceAiGatewayRulesetAssignmentsSetOutput.from_dict)