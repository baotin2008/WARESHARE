import time
from django.core.management.base import BaseCommand
from django.db import connection, close_old_connections
from market.jobs import tick


class Command(BaseCommand):
    help = "Evaluate deadlines and resume mock provider operations committed to PostgreSQL."

    def add_arguments(self, parser):
        parser.add_argument("--once", action="store_true")

    def handle(self, once=False, **opts):
        if once:
            return tick()
        while True:
            try:
                close_old_connections()
                if "business_event" in connection.introspection.table_names():
                    tick()
            except Exception as exc:
                # Never log callbacks, credentials, raw tokens, contact data or SQL parameters.
                self.stderr.write(f"Worker error ({type(exc).__name__}). Retrying in 15s.")
            finally:
                close_old_connections()
            time.sleep(15)
