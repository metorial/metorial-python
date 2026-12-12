from typing import Any, Dict, List, Optional, Union
from metorial._endpoint import BaseMetorialEndpoint, MetorialEndpointManager, MetorialRequest
from ..resources import mapConsumerConnectionsMergeSuggestionsListOutput, ConsumerConnectionsMergeSuggestionsListOutput, mapConsumerConnectionsMergeSuggestionsListQuery, ConsumerConnectionsMergeSuggestionsListQuery, mapConsumerConnectionsMergeSuggestionsAcceptOutput, ConsumerConnectionsMergeSuggestionsAcceptOutput, mapConsumerConnectionsMergeSuggestionsDismissOutput, ConsumerConnectionsMergeSuggestionsDismissOutput

class MetorialConsumerConnectionsMergeSuggestionsEndpoint(BaseMetorialEndpoint):
    """A consumer connection holds the accounts you connected to one integration, your own or shared service accounts. Your servers and agents use these accounts to run the integration’s tools."""

    def __init__(self, config: MetorialEndpointManager):
        super().__init__(config)

    def list(self, consumer_connection_id: str, *, limit: Optional[float] = None, after: Optional[str] = None, before: Optional[str] = None, cursor: Optional[str] = None, order: Optional[str] = None) -> ConsumerConnectionsMergeSuggestionsListOutput:
        """
    List consumer connection merge suggestions
    Returns a paginated list of accounts in the connection that look like duplicates of each other. Accept a suggestion to merge them or dismiss it to keep both.

    :param consumer_connection_id: str
    :param limit: Optional[float] (optional)
    :param after: Optional[str] (optional)
    :param before: Optional[str] (optional)
    :param cursor: Optional[str] (optional)
    :param order: Optional[str] (optional)
    :return: ConsumerConnectionsMergeSuggestionsListOutput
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

        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id, 'merge-suggestions'],
            query=query_dict
        )
        return self._get(request).transform(mapConsumerConnectionsMergeSuggestionsListOutput.from_dict)

    def accept(self, consumer_connection_id: str, merge_suggestion_id: str) -> ConsumerConnectionsMergeSuggestionsAcceptOutput:
        """
    Accept consumer connection merge suggestion
    Merges `duplicate_account` into `account`. Agents that used the duplicate use the kept account from then on, and servers keep using the credentials they used before. Returns the connection.

    :param consumer_connection_id: str
    :param merge_suggestion_id: str
    :return: ConsumerConnectionsMergeSuggestionsAcceptOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id, 'merge-suggestions', merge_suggestion_id, 'accept']
        )
        return self._post(request).transform(mapConsumerConnectionsMergeSuggestionsAcceptOutput.from_dict)

    def dismiss(self, consumer_connection_id: str, merge_suggestion_id: str) -> ConsumerConnectionsMergeSuggestionsDismissOutput:
        """
    Dismiss consumer connection merge suggestion
    Keeps both accounts. The two accounts aren’t suggested for merging again. Returns the connection.

    :param consumer_connection_id: str
    :param merge_suggestion_id: str
    :return: ConsumerConnectionsMergeSuggestionsDismissOutput
    """
        request = MetorialRequest(
            path=['consumer', 'connections', consumer_connection_id, 'merge-suggestions', merge_suggestion_id, 'dismiss']
        )
        return self._post(request).transform(mapConsumerConnectionsMergeSuggestionsDismissOutput.from_dict)