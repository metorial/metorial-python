from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputSkillPlugin:
    id: str
    name: Optional[str] = None
    slug: Optional[str] = None
@dataclass
class ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClientSkillPlugin:
    id: str
    name: Optional[str] = None
    slug: Optional[str] = None
@dataclass
class ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClient:
    object: str
    id: str
    name: str
    client_id: str
    redirect_uris: List[str]
    token_endpoint_auth_method: str
    created_at: datetime
    expires_at: datetime
    portal_id: Optional[str] = None
    consumer_surface_id: Optional[str] = None
    consumer_client_id: Optional[str] = None
    skill_plugin: Optional[ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClientSkillPlugin] = None
    magic_mcp_server_id: Optional[str] = None
    magic_mcp_endpoint_id: Optional[str] = None
@dataclass
class ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput:
    object: str
    id: str
    status: str
    redirect_uri: str
    skill_plugin_supported_provider_ids: List[str]
    created_at: datetime
    updated_at: datetime
    expires_at: datetime
    oauth_client: ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClient
    redirect_url: Optional[str] = None
    consumer_profile_id: Optional[str] = None
    magic_mcp_endpoint_id: Optional[str] = None
    skill_plugin: Optional[ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputSkillPlugin] = None
    authorized_at: Optional[datetime] = None
    denied_at: Optional[datetime] = None


class mapConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputSkillPlugin:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputSkillPlugin:
        return ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputSkillPlugin(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputSkillPlugin, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClientSkillPlugin:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClientSkillPlugin:
        return ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClientSkillPlugin(
        id=data.get('id'),
        name=data.get('name'),
        slug=data.get('slug')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClientSkillPlugin, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClient:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClient:
        return ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClient(
        object=data.get('object'),
        id=data.get('id'),
        name=data.get('name'),
        client_id=data.get('client_id'),
        redirect_uris=data.get('redirect_uris', []),
        token_endpoint_auth_method=data.get('token_endpoint_auth_method'),
        portal_id=data.get('portal_id'),
        consumer_surface_id=data.get('consumer_surface_id'),
        consumer_client_id=data.get('consumer_client_id'),
        skill_plugin=mapConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClientSkillPlugin.from_dict(data.get('skill_plugin')) if data.get('skill_plugin') else None,
        magic_mcp_server_id=data.get('magic_mcp_server_id'),
        magic_mcp_endpoint_id=data.get('magic_mcp_endpoint_id'),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClient, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput:
        return ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput(
        object=data.get('object'),
        id=data.get('id'),
        status=data.get('status'),
        redirect_uri=data.get('redirect_uri'),
        redirect_url=data.get('redirect_url'),
        consumer_profile_id=data.get('consumer_profile_id'),
        magic_mcp_endpoint_id=data.get('magic_mcp_endpoint_id'),
        skill_plugin=mapConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputSkillPlugin.from_dict(data.get('skill_plugin')) if data.get('skill_plugin') else None,
        skill_plugin_supported_provider_ids=data.get('skill_plugin_supported_provider_ids', []),
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        authorized_at=datetime.fromisoformat(data.get('authorized_at').replace('Z', '+00:00')) if data.get('authorized_at') else None,
        denied_at=datetime.fromisoformat(data.get('denied_at').replace('Z', '+00:00')) if data.get('denied_at') else None,
        oauth_client=mapConsumerConsumerInternalOauthAuthorizationsSelectAccessOutputOauthClient.from_dict(data.get('oauth_client')) if data.get('oauth_client') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConsumerInternalOauthAuthorizationsSelectAccessOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyAccounts:
    account_id: str
    connector_id: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServiceAccounts:
    integration_id: str
    service_account_id: str
    provider_id: Optional[str] = None
    connector_id: Optional[str] = None
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServers:
    server_id: str
    tool_filters: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None
@dataclass
class ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodySkills:
    resources_enabled: Optional[bool] = None
    editing_enabled: Optional[bool] = None
    selection: Optional[Dict[str, Any]] = None
@dataclass
class ConsumerConsumerInternalOauthAuthorizationsSelectAccessBody:
    accounts: Optional[List[ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyAccounts]] = None
    service_accounts: Optional[List[ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServiceAccounts]] = None
    servers: Optional[List[ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServers]] = None
    skills: Optional[ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodySkills] = None


class mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyAccounts:
        return ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyAccounts(
        account_id=data.get('account_id'),
        connector_id=data.get('connector_id'),
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServiceAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServiceAccounts:
        return ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServiceAccounts(
        integration_id=data.get('integration_id'),
        service_account_id=data.get('service_account_id'),
        provider_id=data.get('provider_id'),
        connector_id=data.get('connector_id'),
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServiceAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServers:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServers:
        return ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServers(
        server_id=data.get('server_id'),
        tool_filters=data.get('tool_filters')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServers, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBodySkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodySkills:
        return ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodySkills(
        resources_enabled=data.get('resources_enabled'),
        editing_enabled=data.get('editing_enabled'),
        selection=data.get('selection')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConsumerInternalOauthAuthorizationsSelectAccessBodySkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerConsumerInternalOauthAuthorizationsSelectAccessBody:
        return ConsumerConsumerInternalOauthAuthorizationsSelectAccessBody(
        accounts=[mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyAccounts.from_dict(item) for item in data.get('accounts', []) if item],
        service_accounts=[mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServiceAccounts.from_dict(item) for item in data.get('service_accounts', []) if item],
        servers=[mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBodyServers.from_dict(item) for item in data.get('servers', []) if item],
        skills=mapConsumerConsumerInternalOauthAuthorizationsSelectAccessBodySkills.from_dict(data.get('skills')) if data.get('skills') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerConsumerInternalOauthAuthorizationsSelectAccessBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

