from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerProvidersFiltersGetOutput, ConsumerProvidersFiltersGetOutput

class MetorialConsumerProvidersFiltersEndpoint(BaseMetorialEndpoint):
    """Browse and configure portal providers from the consumer side."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def get(self) -> ConsumerProvidersFiltersGetOutput:
        """
    List consumer provider filters
    Returns the filters and filter values that narrow the provider list for the current consumer surface.


    :return: ConsumerProvidersFiltersGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'providers', 'filters']
        )
        return self._get(request).transform(mapConsumerProvidersFiltersGetOutput.from_dict)