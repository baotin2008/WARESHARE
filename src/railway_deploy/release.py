"""Database-only pre-deploy. No volume, no seed, no superuser."""
import os

import django
from django.conf import settings
from django.core.management import call_command
from django.db import connection, transaction
from django.db.migrations.executor import MigrationExecutor

RUNTIME = "wareshare_web"
MIGRATOR = "wareshare_migrate"


def configure():
    if settings.MODE == "setup":
        password = os.environ.get("MIGRATION_PASSWORD", "")
        if len(password) < 16 or password in (settings.SECRET_KEY, os.environ["DB_PASSWORD"]):
            raise RuntimeError("Missing or reused migration credential")
        settings.DATABASES["default"].update(USER=MIGRATOR, PASSWORD=password)
    django.setup()


def verify_role(expected):
    with connection.cursor() as cur:
        cur.execute("""
            SELECT current_user, current_setting('server_version_num')::int / 10000,
                   rolsuper OR rolcreatedb OR rolcreaterole OR rolreplication OR rolbypassrls,
                   has_schema_privilege('public','CREATE'),
                   has_database_privilege(current_database(),'CREATE'),
                   pg_has_role(current_user,'wareshare_migrate','MEMBER'),
                   EXISTS (SELECT FROM pg_stat_ssl WHERE pid=pg_backend_pid() AND ssl)
            FROM pg_roles WHERE rolname=current_user
        """)
        ddl = expected == MIGRATOR
        if cur.fetchone() != (expected, 17, False, ddl, False, ddl, True):
            raise RuntimeError("Expected PG17, SSL and isolated role privileges")


def check_runtime():
    verify_role(RUNTIME)
    executor = MigrationExecutor(connection)
    if executor.migration_plan(executor.loader.graph.leaf_nodes()):
        raise RuntimeError("Pending migrations. Use a controlled setup deployment")
    with connection.cursor() as cur:
        cur.execute("""
            SELECT has_table_privilege('django_migrations','INSERT,UPDATE,DELETE'),
                   has_table_privilege('booking','DELETE,TRUNCATE'),
                   has_table_privilege('platform_role','INSERT,UPDATE,DELETE'),
                   has_table_privilege('file_asset','UPDATE,DELETE'),
                   has_table_privilege('user_account','INSERT,DELETE'),
                   has_column_privilege('user_account','password','UPDATE'),
                   has_table_privilege('django_session','DELETE'),
                   has_table_privilege('login_attempt','DELETE')
        """)
        if cur.fetchone() != (False, False, False, False, False, False, True, True):
            raise RuntimeError("Unexpected wareshare_web grants")


@transaction.atomic
def grant_runtime():
    # Mirror the local append-only and DELETE rules, and lock down account provisioning.
    # Only Django's migrated application tables are writable. No blanket default grants.
    from django.apps import apps
    read_only = {"role", "permission", "role_permission", "platform_role"}
    append_only = set("""
        status_change_log match_check_result reconciliation_record file_asset handover_revision
        handover_confirmation handover_evidence handover_line dispute_message dispute_evidence
        incident_evidence mediation_consent membership_role
    """.split())
    tables = {m._meta.db_table for m in apps.get_app_config("market").get_models()}
    if not (read_only | append_only) <= tables:
        raise RuntimeError("Review grants for this revision")
    with connection.cursor() as cur:
        cur.execute("REVOKE ALL ON ALL TABLES IN SCHEMA public FROM wareshare_web")
        cur.execute("REVOKE ALL ON ALL SEQUENCES IN SCHEMA public FROM wareshare_web")
        for table in sorted(tables | {"user_account", "django_session", "django_migrations"}):
            name = connection.ops.quote_name(table)
            privileges = ["SELECT"]
            if table == "user_account":
                privileges.append("UPDATE (last_login)")
            elif table not in read_only | {"django_migrations"}:
                privileges.append("INSERT")
                if table not in append_only:
                    privileges.append("UPDATE")
                if table in {"django_session", "login_attempt"}:
                    privileges.append("DELETE")
                if table != "django_session":
                    cur.execute("SELECT pg_get_serial_sequence(%s, 'id')", [name])
                    sequence = cur.fetchone()[0]
                    if sequence:
                        cur.execute(f"GRANT USAGE ON SEQUENCE {sequence} TO wareshare_web")
            cur.execute(f"GRANT {', '.join(privileges)} ON TABLE {name} TO wareshare_web")


def main():
    configure()
    if settings.MODE == "setup":
        verify_role(MIGRATOR)
        call_command("migrate", interactive=False, verbosity=1)
        grant_runtime()
    else:
        check_runtime()
    connection.close()


if __name__ == "__main__":
    main()
