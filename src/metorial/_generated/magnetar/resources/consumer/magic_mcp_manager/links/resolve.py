from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConsumerAuthorization:
    id: str
    client_name: str
    is_managed: bool
    access_change_confirmation: str
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputManage:
    invocation_token: str
    state: Dict[str, Any]
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConnectAccount:
    id: str
    status: str
    integration_id: str
    label: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConnectIntegration:
    catalog_item_id: str
    name: str
    availability: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrationsAccounts:
    id: str
    status: str
    type: str
    is_attached: bool
    label: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrations:
    id: str
    integration_id: str
    name: str
    can_add_account: bool
    accounts: List[ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrationsAccounts]
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConnect:
    status: str
    intent: str
    integration: ConsumerMagicMcpManagerLinksResolveOutputConnectIntegration
    added_account_ids: List[str]
    removed_account_ids: List[str]
    integrations: List[ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrations]
    account: Optional[ConsumerMagicMcpManagerLinksResolveOutputConnectAccount] = None
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableTools:
    key: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableTools:
    key: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableSkills:
    id: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableSkills:
    id: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequest:
    object: str
    id: str
    consumer_authorization_id: str
    kind: str
    status: str
    integration_name: str
    enable_tools: List[ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableTools]
    disable_tools: List[ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableTools]
    enable_skills: List[ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableSkills]
    disable_skills: List[ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableSkills]
    requested_from: str
    expires_at: datetime
    created_at: datetime
    updated_at: datetime
    tool_mode: Optional[str] = None
    skill_mode: Optional[str] = None
    decided_at: Optional[datetime] = None
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutputConfirm:
    access_change_request: ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequest
@dataclass
class ConsumerMagicMcpManagerLinksResolveOutput:
    object: str
    type: str
    consumer_authorization: ConsumerMagicMcpManagerLinksResolveOutputConsumerAuthorization
    expires_at: Optional[datetime] = None
    manage: Optional[ConsumerMagicMcpManagerLinksResolveOutputManage] = None
    connect: Optional[ConsumerMagicMcpManagerLinksResolveOutputConnect] = None
    confirm: Optional[ConsumerMagicMcpManagerLinksResolveOutputConfirm] = None


class mapConsumerMagicMcpManagerLinksResolveOutputConsumerAuthorization:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConsumerAuthorization:
        return ConsumerMagicMcpManagerLinksResolveOutputConsumerAuthorization(
        id=data.get('id'),
        client_name=data.get('client_name'),
        is_managed=data.get('is_managed'),
        access_change_confirmation=data.get('access_change_confirmation')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConsumerAuthorization, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputManage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputManage:
        return ConsumerMagicMcpManagerLinksResolveOutputManage(
        invocation_token=data.get('invocation_token'),
        state=data.get('state')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputManage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConnectAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConnectAccount:
        return ConsumerMagicMcpManagerLinksResolveOutputConnectAccount(
        id=data.get('id'),
        label=data.get('label'),
        status=data.get('status'),
        integration_id=data.get('integration_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConnectAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConnectIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConnectIntegration:
        return ConsumerMagicMcpManagerLinksResolveOutputConnectIntegration(
        catalog_item_id=data.get('catalog_item_id'),
        name=data.get('name'),
        description=data.get('description'),
        availability=data.get('availability')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConnectIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConnectIntegrationsAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrationsAccounts:
        return ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrationsAccounts(
        id=data.get('id'),
        label=data.get('label'),
        status=data.get('status'),
        type=data.get('type'),
        is_attached=data.get('is_attached')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrationsAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConnectIntegrations:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrations:
        return ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrations(
        id=data.get('id'),
        integration_id=data.get('integration_id'),
        name=data.get('name'),
        can_add_account=data.get('can_add_account'),
        accounts=[mapConsumerMagicMcpManagerLinksResolveOutputConnectIntegrationsAccounts.from_dict(item) for item in data.get('accounts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConnectIntegrations, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConnect:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConnect:
        return ConsumerMagicMcpManagerLinksResolveOutputConnect(
        status=data.get('status'),
        intent=data.get('intent'),
        account=mapConsumerMagicMcpManagerLinksResolveOutputConnectAccount.from_dict(data.get('account')) if data.get('account') else None,
        integration=mapConsumerMagicMcpManagerLinksResolveOutputConnectIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        added_account_ids=data.get('added_account_ids', []),
        removed_account_ids=data.get('removed_account_ids', []),
        integrations=[mapConsumerMagicMcpManagerLinksResolveOutputConnectIntegrations.from_dict(item) for item in data.get('integrations', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConnect, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableTools:
        return ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableTools(
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableTools:
        return ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableTools(
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableSkills:
        return ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableSkills(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableSkills:
        return ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableSkills(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequest:
        return ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequest(
        object=data.get('object'),
        id=data.get('id'),
        consumer_authorization_id=data.get('consumer_authorization_id'),
        kind=data.get('kind'),
        status=data.get('status'),
        integration_name=data.get('integration_name'),
        tool_mode=data.get('tool_mode'),
        enable_tools=[mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableTools.from_dict(item) for item in data.get('enable_tools', []) if item],
        disable_tools=[mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableTools.from_dict(item) for item in data.get('disable_tools', []) if item],
        skill_mode=data.get('skill_mode'),
        enable_skills=[mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestEnableSkills.from_dict(item) for item in data.get('enable_skills', []) if item],
        disable_skills=[mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequestDisableSkills.from_dict(item) for item in data.get('disable_skills', []) if item],
        requested_from=data.get('requested_from'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutputConfirm:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutputConfirm:
        return ConsumerMagicMcpManagerLinksResolveOutputConfirm(
        access_change_request=mapConsumerMagicMcpManagerLinksResolveOutputConfirmAccessChangeRequest.from_dict(data.get('access_change_request')) if data.get('access_change_request') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutputConfirm, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerLinksResolveOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveOutput:
        return ConsumerMagicMcpManagerLinksResolveOutput(
        object=data.get('object'),
        type=data.get('type'),
        consumer_authorization=mapConsumerMagicMcpManagerLinksResolveOutputConsumerAuthorization.from_dict(data.get('consumer_authorization')) if data.get('consumer_authorization') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        manage=mapConsumerMagicMcpManagerLinksResolveOutputManage.from_dict(data.get('manage')) if data.get('manage') else None,
        connect=mapConsumerMagicMcpManagerLinksResolveOutputConnect.from_dict(data.get('connect')) if data.get('connect') else None,
        confirm=mapConsumerMagicMcpManagerLinksResolveOutputConfirm.from_dict(data.get('confirm')) if data.get('confirm') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerMagicMcpManagerLinksResolveBody:
    token: str


class mapConsumerMagicMcpManagerLinksResolveBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerLinksResolveBody:
        return ConsumerMagicMcpManagerLinksResolveBody(
        token=data.get('token')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerLinksResolveBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

