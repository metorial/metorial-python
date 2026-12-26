from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerConnectionSetupsCreateOutput, ConsumerConnectionSetupsCreateOutput, mapConsumerConnectionSetupsCreateBody, ConsumerConnectionSetupsCreateBody, mapConsumerConnectionSetupsGetOutput, ConsumerConnectionSetupsGetOutput, mapConsumerConnectionSetupsCompleteOutput, ConsumerConnectionSetupsCompleteOutput

class MetorialConsumerConnectionSetupsEndpoint(BaseMetorialEndpoint):
    """A connection setup is a sign-in flow that adds an account to your connection for an integration, or renews the credentials of one. You sign in at its URL, then complete it."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def create(self, *, intent: str, integration_id: Optional[str] = None, catalog_item_id: Optional[str] = None, connector_id: Optional[str] = None, account_id: Optional[str] = None, provider_id: Optional[str] = None, redirect_url: Optional[str] = None) -> ConsumerConnectionSetupsCreateOutput:
        """
    Create connection setup
    Creates a connection setup. Send the user to its `url`; once its status is `ready`, call `complete`. Fails with `consumer_connections_disabled` while the instance doesn’t use connections yet.

    :param integration_id: Optional[str] (optional)
    :param catalog_item_id: Optional[str] (optional)
    :param connector_id: Optional[str] (optional)
    :param intent: str
    :param account_id: Optional[str] (optional)
    :param provider_id: Optional[str] (optional)
    :param redirect_url: Optional[str] (optional)
    :return: ConsumerConnectionSetupsCreateOutput
    """
        # Build body parameters from keyword arguments
        body_dict = {}
        if integration_id is not None:
            body_dict["integration_id"] = integration_id
        if catalog_item_id is not None:
            body_dict["catalog_item_id"] = catalog_item_id
        if connector_id is not None:
            body_dict["connector_id"] = connector_id
        body_dict["intent"] = intent
        if account_id is not None:
            body_dict["account_id"] = account_id
        if provider_id is not None:
            body_dict["provider_id"] = provider_id
        if redirect_url is not None:
            body_dict["redirect_url"] = redirect_url

        request = MetorialRequest(
            path=['consumer', 'connection-setups'],
            body=body_dict
        )
        return self._post(request).transform(mapConsumerConnectionSetupsCreateOutput.from_dict)

    def get(self, connection_setup_id: str) -> ConsumerConnectionSetupsGetOutput:
        """
    Get connection setup
    Retrieves a connection setup, with the resulting connection and accounts once completed.

    :param connection_setup_id: str
    :return: ConsumerConnectionSetupsGetOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connection-setups', connection_setup_id]
        )
        return self._get(request).transform(mapConsumerConnectionSetupsGetOutput.from_dict)

    def complete(self, connection_setup_id: str) -> ConsumerConnectionSetupsCompleteOutput:
        """
    Complete connection setup
    Adds the accounts you signed in with to your connection, creating it on first use, or renews the reauthenticated account. Fails with `precondition_failed` until the status is `ready`. Completing again returns the same result.

    :param connection_setup_id: str
    :return: ConsumerConnectionSetupsCompleteOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connection-setups', connection_setup_id, 'complete']
        )
        return self._post(request).transform(mapConsumerConnectionSetupsCompleteOutput.from_dict)