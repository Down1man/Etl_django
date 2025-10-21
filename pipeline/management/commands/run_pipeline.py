from django.core.management.base import BaseCommand
from pipeline.flows import run_etl_flow

class Command(BaseCommand):
    help = 'Run the ETL Prefect flow (local/demonstration)'

    def handle(self, *args, **options):
        self.stdout.write('Starting ETL flow...')
        result = run_etl_flow()
        self.stdout.write(str(result))
