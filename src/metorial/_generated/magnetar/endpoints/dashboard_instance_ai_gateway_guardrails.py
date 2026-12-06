from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapDashboardInstanceAiGatewayGuardrailsTestOutput, DashboardInstanceAiGatewayGuardrailsTestOutput, mapDashboardInstanceAiGatewayGuardrailsTestBody, DashboardInstanceAiGatewayGuardrailsTestBody

class MetorialDashboardInstanceAiGatewayGuardrailsEndpoint(BaseMetorialEndpoint):
    """Guardrails are checks the AI gateway runs on every request, which block, redact or flag personal data, credentials and terms you list. They are set in the AI gateway configuration and can be overridden per token."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def test(self, instance_id: str, *, text: str, policy: Optional[Dict[str, Any]] = None) -> DashboardInstanceAiGatewayGuardrailsTestOutput:
        """
    Test AI gateway guardrails
    Runs guardrails on a text and returns what they would do to a request containing it. Nothing is sent to a model or logged. Uses the instance's guardrails unless a policy is given.

    :param instance_id: str
    :param text: str
    :param policy: Optional[Dict[str, Any]] (optional)
    :return: DashboardInstanceAiGatewayGuardrailsTestOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        body_dict["text"] = text
        if policy is not None:
            body_dict["policy"] = policy

        request = MetorialRequest(
            path=['dashboard', 'instances', instance_id, 'ai-gateway', 'guardrails', 'test'],
            body=body_dict
        )
        return self._post(request).transform(mapDashboardInstanceAiGatewayGuardrailsTestOutput.from_dict)