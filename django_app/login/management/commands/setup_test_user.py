from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from login.models import CustomUser


class Command(BaseCommand):
    help = 'Setup test user for demonstration'

    def handle(self, *args, **options):
        username = 'ITB744'
        password = 'REPLACE_WITH_RISHI_PASSWORD'
        
        # Delete existing user if it exists
        CustomUser.objects.filter(username=username).delete()
        
        # Create new user
        user = CustomUser.objects.create(
            username=username,
            password=make_password(password)
        )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created test user: {username}'
            )
        )