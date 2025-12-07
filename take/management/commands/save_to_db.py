from django.core.management import BaseCommand

from take.utils import save_results


class Command(BaseCommand):
    help = "Сохранить результаты в БД"

    def handle(self, *args, **options):
        save_results()

        self.stdout.write("Successful saved")
