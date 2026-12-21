from typing import Any, Dict, List, TypedDict, Union


class DatabaseSchemaBase(TypedDict):
    shared: bool


class DatabaseSchema(DatabaseSchemaBase, total=False):
    # Optional owner, with required shared for each database
    owner: str


class MemberDictType(TypedDict, total=False):
    include: List[str]
    exclude: List[str]


class ReadWriteSchema(TypedDict, total=False):
    read: List[str]
    write: List[str]


class PrivilegeSchema(TypedDict, total=False):
    databases: ReadWriteSchema
    schemas: ReadWriteSchema
    tables: ReadWriteSchema
    tasks: ReadWriteSchema


class OwnsSchema(TypedDict):
    databases: List[str]
    schemas: List[str]
    tables: List[str]


class RoleSchemaBase(TypedDict, total=False):
    warehouses: List[str]
    integrations: List[str]
    external_volumes: List[str]
    account_privileges: List[str]
    member_of: Union[MemberDictType, List[str]]
    privileges: PrivilegeSchema
    owns: OwnsSchema


class RoleSchema(RoleSchemaBase, total=False):
    owner: str


class UserSchemaBase(TypedDict):
    can_login: bool
    member_of: List[str]


class UserSchema(UserSchemaBase, total=False):
    owner: str
    has_password: bool
    display_name: str
    first_name: str
    middle_name: str
    last_name: str
    email: str
    comment: str
    default_warehouse: str
    default_namespace: str
    default_role: str
    default_secondary_roles: List[str]
    type: str
    parameters: Dict[str, Any]
    tags: Dict[str, Union[str, List[str]]]


# size is optional: adaptive warehouses (Snowflake-managed sizing) have none.
class WarehouseSchema(TypedDict, total=False):
    size: str
    owner: str


class IntegrationSchemaBase(TypedDict):
    category: str


class IntegrationSchema(IntegrationSchemaBase, total=False):
    owner: str


class ExternalVolumeSchemaBase(TypedDict):
    storage_provider: str


class ExternalVolumeSchema(ExternalVolumeSchemaBase, total=False):
    owner: str


class TundraSpecSchemaBase(TypedDict):
    databases: List[Dict[str, DatabaseSchema]]
    roles: List[Dict[str, RoleSchema]]
    users: List[Dict[str, UserSchema]]
    warehouses: List[Dict[str, WarehouseSchema]]
    integrations: List[Dict[str, IntegrationSchema]]


class TundraSpecSchema(TundraSpecSchemaBase, total=False):
    version: str
    require_owner: bool
    tag_list_format: str
    external_volumes: List[Dict[str, ExternalVolumeSchema]]
