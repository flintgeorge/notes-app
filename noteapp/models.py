from django.db import models

class note(models.Model):
    description=models.TextField(max_length=100)

