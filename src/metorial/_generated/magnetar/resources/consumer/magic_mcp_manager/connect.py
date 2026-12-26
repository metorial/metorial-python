from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
import dataclasses

@dataclass
class ConsumerMagicMcpManagerConnectOutputConsumerAuthorization:
    id: str
    client_name: str
    is_managed: bool
    access_change_confirmation: str
@dataclass
class ConsumerMagicMcpManagerConnectOutputManage:
    invocation_token: str
    state: Dict[str, Any]
@dataclass
class ConsumerMagicMcpManagerConnectOutputConnectAccount:
    id: str
    status: str
    integration_id: str
    label: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerConnectOutputConnectIntegration:
    catalog_item_id: str
    name: str
    availability: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerConnectOutputConnectIntegrationsAccounts:
    id: str
    status: str
    type: str
    is_attached: bool
    label: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerConnectOutputConnectIntegrations:
    id: str
    integration_id: str
    name: str
    can_add_account: bool
    accounts: List[ConsumerMagicMcpManagerConnectOutputConnectIntegrationsAccounts]
@dataclass
class ConsumerMagicMcpManagerConnectOutputConnect:
    status: str
    intent: str
    integration: ConsumerMagicMcpManagerConnectOutputConnectIntegration
    added_account_ids: List[str]
    removed_account_ids: List[str]
    integrations: List[ConsumerMagicMcpManagerConnectOutputConnectIntegrations]
    account: Optional[ConsumerMagicMcpManagerConnectOutputConnectAccount] = None
@dataclass
class ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableTools:
    key: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableTools:
    key: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableSkills:
    id: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableSkills:
    id: str
    name: str
    description: Optional[str] = None
@dataclass
class ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequest:
    object: str
    id: str
    consumer_authorization_id: str
    kind: str
    status: str
    integration_name: str
    enable_tools: List[ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableTools]
    disable_tools: List[ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableTools]
    enable_skills: List[ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableSkills]
    disable_skills: List[ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableSkills]
    requested_from: str
    expires_at: datetime
    created_at: datetime
    updated_at: datetime
    tool_mode: Optional[str] = None
    skill_mode: Optional[str] = None
    decided_at: Optional[datetime] = None
@dataclass
class ConsumerMagicMcpManagerConnectOutputConfirm:
    access_change_request: ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequest
@dataclass
class ConsumerMagicMcpManagerConnectOutput:
    object: str
    type: str
    consumer_authorization: ConsumerMagicMcpManagerConnectOutputConsumerAuthorization
    expires_at: Optional[datetime] = None
    manage: Optional[ConsumerMagicMcpManagerConnectOutputManage] = None
    connect: Optional[ConsumerMagicMcpManagerConnectOutputConnect] = None
    confirm: Optional[ConsumerMagicMcpManagerConnectOutputConfirm] = None


class mapConsumerMagicMcpManagerConnectOutputConsumerAuthorization:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConsumerAuthorization:
        return ConsumerMagicMcpManagerConnectOutputConsumerAuthorization(
        id=data.get('id'),
        client_name=data.get('client_name'),
        is_managed=data.get('is_managed'),
        access_change_confirmation=data.get('access_change_confirmation')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConsumerAuthorization, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputManage:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputManage:
        return ConsumerMagicMcpManagerConnectOutputManage(
        invocation_token=data.get('invocation_token'),
        state=data.get('state')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputManage, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConnectAccount:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConnectAccount:
        return ConsumerMagicMcpManagerConnectOutputConnectAccount(
        id=data.get('id'),
        label=data.get('label'),
        status=data.get('status'),
        integration_id=data.get('integration_id')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConnectAccount, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConnectIntegration:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConnectIntegration:
        return ConsumerMagicMcpManagerConnectOutputConnectIntegration(
        catalog_item_id=data.get('catalog_item_id'),
        name=data.get('name'),
        description=data.get('description'),
        availability=data.get('availability')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConnectIntegration, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConnectIntegrationsAccounts:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConnectIntegrationsAccounts:
        return ConsumerMagicMcpManagerConnectOutputConnectIntegrationsAccounts(
        id=data.get('id'),
        label=data.get('label'),
        status=data.get('status'),
        type=data.get('type'),
        is_attached=data.get('is_attached')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConnectIntegrationsAccounts, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConnectIntegrations:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConnectIntegrations:
        return ConsumerMagicMcpManagerConnectOutputConnectIntegrations(
        id=data.get('id'),
        integration_id=data.get('integration_id'),
        name=data.get('name'),
        can_add_account=data.get('can_add_account'),
        accounts=[mapConsumerMagicMcpManagerConnectOutputConnectIntegrationsAccounts.from_dict(item) for item in data.get('accounts', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConnectIntegrations, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConnect:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConnect:
        return ConsumerMagicMcpManagerConnectOutputConnect(
        status=data.get('status'),
        intent=data.get('intent'),
        account=mapConsumerMagicMcpManagerConnectOutputConnectAccount.from_dict(data.get('account')) if data.get('account') else None,
        integration=mapConsumerMagicMcpManagerConnectOutputConnectIntegration.from_dict(data.get('integration')) if data.get('integration') else None,
        added_account_ids=data.get('added_account_ids', []),
        removed_account_ids=data.get('removed_account_ids', []),
        integrations=[mapConsumerMagicMcpManagerConnectOutputConnectIntegrations.from_dict(item) for item in data.get('integrations', []) if item]
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConnect, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableTools:
        return ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableTools(
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableTools:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableTools:
        return ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableTools(
        key=data.get('key'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableTools, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableSkills:
        return ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableSkills(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableSkills:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableSkills:
        return ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableSkills(
        id=data.get('id'),
        name=data.get('name'),
        description=data.get('description')
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableSkills, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequest:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequest:
        return ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequest(
        object=data.get('object'),
        id=data.get('id'),
        consumer_authorization_id=data.get('consumer_authorization_id'),
        kind=data.get('kind'),
        status=data.get('status'),
        integration_name=data.get('integration_name'),
        tool_mode=data.get('tool_mode'),
        enable_tools=[mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableTools.from_dict(item) for item in data.get('enable_tools', []) if item],
        disable_tools=[mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableTools.from_dict(item) for item in data.get('disable_tools', []) if item],
        skill_mode=data.get('skill_mode'),
        enable_skills=[mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestEnableSkills.from_dict(item) for item in data.get('enable_skills', []) if item],
        disable_skills=[mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequestDisableSkills.from_dict(item) for item in data.get('disable_skills', []) if item],
        requested_from=data.get('requested_from'),
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        decided_at=datetime.fromisoformat(data.get('decided_at').replace('Z', '+00:00')) if data.get('decided_at') else None,
        created_at=datetime.fromisoformat(data.get('created_at').replace('Z', '+00:00')) if data.get('created_at') else None,
        updated_at=datetime.fromisoformat(data.get('updated_at').replace('Z', '+00:00')) if data.get('updated_at') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequest, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutputConfirm:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutputConfirm:
        return ConsumerMagicMcpManagerConnectOutputConfirm(
        access_change_request=mapConsumerMagicMcpManagerConnectOutputConfirmAccessChangeRequest.from_dict(data.get('access_change_request')) if data.get('access_change_request') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutputConfirm, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        return dataclasses.asdict(value)

class mapConsumerMagicMcpManagerConnectOutput:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectOutput:
        return ConsumerMagicMcpManagerConnectOutput(
        object=data.get('object'),
        type=data.get('type'),
        consumer_authorization=mapConsumerMagicMcpManagerConnectOutputConsumerAuthorization.from_dict(data.get('consumer_authorization')) if data.get('consumer_authorization') else None,
        expires_at=datetime.fromisoformat(data.get('expires_at').replace('Z', '+00:00')) if data.get('expires_at') else None,
        manage=mapConsumerMagicMcpManagerConnectOutputManage.from_dict(data.get('manage')) if data.get('manage') else None,
        connect=mapConsumerMagicMcpManagerConnectOutputConnect.from_dict(data.get('connect')) if data.get('connect') else None,
        confirm=mapConsumerMagicMcpManagerConnectOutputConfirm.from_dict(data.get('confirm')) if data.get('confirm') else None
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectOutput, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

@dataclass
class ConsumerMagicMcpManagerConnectBody:
    token: str
    connection_account_ids: List[str]


class mapConsumerMagicMcpManagerConnectBody:
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> ConsumerMagicMcpManagerConnectBody:
        return ConsumerMagicMcpManagerConnectBody(
        token=data.get('token'),
        connection_account_ids=data.get('connection_account_ids', [])
        )

    @staticmethod
    def to_dict(value: Union[ConsumerMagicMcpManagerConnectBody, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        if value is None:
            return None
        if isinstance(value, dict):
            return value
        # assume dataclass for generated models
        return dataclasses.asdict(value)

