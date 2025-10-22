from django.db import models

class CustomUser(models.Model):
    username = models.CharField(max_length=50, unique=True, primary_key=True)
    password = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'login'
        app_label = 'login'

    def __str__(self):
        return self.username
