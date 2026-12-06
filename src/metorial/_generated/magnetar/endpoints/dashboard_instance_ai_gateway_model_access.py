from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayModelAccessGetPolicyOutput, DashboardInstanceAiGatewayModelAccessGetPolicyOutput, mapDashboardInstanceAiGatewayModelAccessGetPolicyQuery, DashboardInstanceAiGatewayModelAccessGetPolicyQuery, mapDashboardInstanceAiGatewayModelAccessUpdatePolicyOutput, DashboardInstanceAiGatewayModelAccessUpdatePolicyOutput, mapDashboardInstanceAiGatewayModelAccessUpdatePolicyBody, DashboardInstanceAiGatewayModelAccessUpdatePolicyBody, mapDashboardInstanceAiGatewayModelAccessSearchTargetsOutput, DashboardInstanceAiGatewayModelAccessSearchTargetsOutput, mapDashboardInstanceAiGatewayModelAccessSearchTargetsQuery, DashboardInstanceAiGatewayModelAccessSearchTargetsQuery, mapDashboardInstanceAiGatewayModelAccessEvaluateOutput, DashboardInstanceAiGatewayModelAccessEvaluateOutput, mapDashboardInstanceAiGatewayModelAccessEvaluateQuery, DashboardInstanceAiGatewayModelAccessEvaluateQuery

class MetorialDashboardInstanceAiGatewayModelAccessEndpoint(BaseMetorialEndpoint):
    """Model access decides which models and providers the AI gateway lets requests use. Each ruleset has a policy with defaults for models and providers, and rules that allow or block a lab, model family, model, virtual model or provider. The most specific matching rule decides, and every ruleset that applies to a request has to allow it, unless a closer one overrides it."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get_policy(self, instance_id: str, *, scope: str, token_id: Optional[str] = None, consumer_id: Optional[str] = None, ruleset_id: Optional[str] = None) -> DashboardInstanceAiGatewayModelAccessGetPolicyOutput:
        """
    Get AI gateway model access policy
    Retrieves the model and provider defaults of one owner. Owners without rules or changed defaults allow everything.

    :param instance_id: str
    :param scope: str
    :param token_id: Optional[str] (optional)
    :param consumer_id: Optional[str] (optional)
    :param ruleset_id: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayModelAccessGetPolicyOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        query_dict["scope"] = scope
        if token_id is not None:
            query_dict["token_id"] = token_id
        if consumer_id is not None:
            query_dict["consumer_id"] = consumer_id
        if ruleset_id is not None:
            query_dict["ruleset_id"] = ruleset_id

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'policy'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayModelAccessGetPolicyOutput.from_dict)

    def update_policy(self, instance_id: str, *, scope: str, token_id: Optional[str] = None, consumer_id: Optional[str] = None, ruleset_id: Optional[str] = None, model_default: Optional[str] = None, provider_default: Optional[str] = None) -> DashboardInstanceAiGatewayModelAccessUpdatePolicyOutput:
        """
    Update AI gateway model access policy
    Updates the model and provider defaults of one owner. Omitted defaults keep their current value. Changes apply to new requests within seconds.

    :param instance_id: str
    :param scope: str
    :param token_id: Optional[str] (optional)
    :param consumer_id: Optional[str] (optional)
    :param ruleset_id: Optional[str] (optional)
    :param model_default: Optional[str] (optional)
    :param provider_default: Optional[str] (optional)
    :return: DashboardInstanceAiGatewayModelAccessUpdatePolicyOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["scope"] = scope
        if token_id is not None:
            body_dict["token_id"] = token_id
        if consumer_id is not None:
            body_dict["consumer_id"] = consumer_id
        if ruleset_id is not None:
            body_dict["ruleset_id"] = ruleset_id
        if model_default is not None:
            body_dict["model_default"] = model_default
        if provider_default is not None:
            body_dict["provider_default"] = provider_default

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'policy'],
            body=body_dict
        )
        return self._patch(request).transform(mapDashboardInstanceAiGatewayModelAccessUpdatePolicyOutput.from_dict)

    def search_targets(self, instance_id: str, *, query: Optional[str] = None, kind: Optional[Union[str, List[str]]] = None, limit: Optional[float] = None) -> DashboardInstanceAiGatewayModelAccessSearchTargetsOutput:
        """
    Search AI gateway model access targets
    Searches the model catalog for labs, model families, models and providers that rules can target.

    :param instance_id: str
    :param query: Optional[str] (optional)
    :param kind: Optional[Union[str, List[str]]] (optional)
    :param limit: Optional[float] (optional)
    :return: DashboardInstanceAiGatewayModelAccessSearchTargetsOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        if query is not None:
            query_dict["query"] = query
        if kind is not None:
            query_dict["kind"] = kind
        if limit is not None:
            query_dict["limit"] = limit

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'targets'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayModelAccessSearchTargetsOutput.from_dict)

    def evaluate(self, instance_id: str, *, token_id: str, model: str) -> DashboardInstanceAiGatewayModelAccessEvaluateOutput:
        """
    Evaluate AI gateway model access
    Shows whether a token may use a model, how each policy decided, and which of the model’s providers it may reach. Nothing is sent to a provider.

    :param instance_id: str
    :param token_id: str
    :param model: str
    :return: DashboardInstanceAiGatewayModelAccessEvaluateOutput
    """
        # Build query parameters from keyword arguments
        query_dict = {}
        query_dict["token_id"] = token_id
        query_dict["model"] = model

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'model-access', 'evaluate'],
            query=query_dict
        )
        return self._get(request).transform(mapDashboardInstanceAiGatewayModelAccessEvaluateOutput.from_dict)