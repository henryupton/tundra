"""
This file describes the expected schema for a spec file.
These schemas are used to both parse and validate spec files.
"""

SNOWFLAKE_SPEC_SCHEMA = """
    version:
        type: string
        required: False

    require-owner:
        type: boolean
        required: False
        default: False

    tag-list-format:
        type: string
        required: False
        allowed:
            - json

    databases:
        type: list
        schema:
            type: dict
            keyschema:
                type: string
            valuesrules:
                type: dict
    roles:
        type: list
        schema:
            type: dict
            keyschema:
                type: string
            valuesrules:
                type: dict
    users:
        type: list
        schema:
            type: dict
            keyschema:
                type: string
            valuesrules:
                type: dict
    warehouses:
        type: list
        schema:
            type: dict
            keyschema:
                type: string
            valuesrules:
                type: dict
    integrations:
        type: list
        schema:
            type: dict
            keyschema:
                type: string
            valuesrules:
                type: dict
    external_volumes:
        type: list
        schema:
            type: dict
            keyschema:
                type: string
            valuesrules:
                type: dict
    """

SNOWFLAKE_SPEC_DATABASE_SCHEMA = """
    shared:
        type: boolean
        required: True
    owner:
        type: string
        required: False
    meta:
        type: dict
        required: False
        keyschema:
            type: string
    """


SNOWFLAKE_SPEC_ROLE_SCHEMA = """
    owner:
        type: string
        required: False
    warehouses:
        type: list
        schema:
            type: string
    integrations:
        type: list
        schema:
            type: string
    external_volumes:
        type: list
        schema:
            type: string
    account_privileges:
        type: list
        schema:
            type: string
    member_of:
        anyof:
            - type: dict
              allowed:
                  - include
                  - exclude
              schema:
                  include:
                      type: list
                      required: True
                      schema:
                          type: string
                  exclude:
                      type: list
                      required: False
                      schema:
                          type: string
            - type: list
              schema:
                  type: string
    privileges:
        type: dict
        allowed:
            - databases
            - schemas
            - tables
            - tasks
        valuesrules:
            type: dict
            allowed:
                - read
                - write
            valuesrules:
                type: list
                schema:
                    type: string
    owns:
        type: dict
        allowed:
            - databases
            - schemas
            - tables
        valuesrules:
            type: list
            schema:
                type: string
    meta:
        type: dict
        required: False
        keyschema:
            type: string
    """

SNOWFLAKE_SPEC_USER_SCHEMA = r"""
    owner:
        type: string
        required: False
    can_login:
        type: boolean
        required: True
    member_of:
        type: list
        schema:
            type: string
    has_password:
        type: boolean
        required: False
    display_name:
        type: string
        required: False
    first_name:
        type: string
        required: False
    middle_name:
        type: string
        required: False
    last_name:
        type: string
        required: False
    email:
        type: string
        required: False
    comment:
        type: string
        required: False
    default_warehouse:
        type: string
        required: False
    default_namespace:
        type: string
        required: False
    default_role:
        type: string
        required: False
    default_secondary_roles:
        type: list
        required: False
        schema:
            type: string
    parameters:
        type: dict
        required: False
        schema:
            timezone:
                type: string
                check_with: iana_timezone
            week_start:
                type: integer
            week_of_year_policy:
                type: integer
            date_output_format:
                type: string
            time_output_format:
                type: string
            timestamp_output_format:
                type: string
            timestamp_ltz_output_format:
                type: string
            timestamp_ntz_output_format:
                type: string
            timestamp_tz_output_format:
                type: string
            timestamp_type_mapping:
                type: string
            query_tag:
                type: string
            statement_timeout_in_seconds:
                type: integer
            statement_queued_timeout_in_seconds:
                type: integer
            client_session_keep_alive:
                type: boolean
    tags:
        type: dict
        required: False
        keysrules:
            type: string
            regex: '^[^.\s]+\.[^.\s]+\.[^.\s]+$'
        valuesrules:
            anyof:
                - type: string
                - type: list
                  schema:
                      type: string
    type:
        type: string
        required: False
    meta:
        type: dict
        required: False
        keyschema:
            type: string
    """

SNOWFLAKE_SPEC_WAREHOUSE_SCHEMA = """
    owner:
        type: string
        required: False
    size:
        type: string
        required: False
    meta:
        type: dict
        required: False
        keyschema:
            type: string
    """

SNOWFLAKE_SPEC_EXTERNAL_VOLUME_SCHEMA = """
    owner:
        type: string
        required: False
    storage_provider:
        type: string
        required: False
    meta:
        type: dict
        required: False
        keyschema:
            type: string
    """


SNOWFLAKE_SPEC_INTEGRATION_SCHEMA = """
    owner:
        type: string
        required: False
    category:
        type: string
        required: True
    meta:
        type: dict
        required: False
        keyschema:
            type: string
    """
