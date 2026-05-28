from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Note(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    
    title = models.CharField(max_length=100)
    content = models.TextField()
    
    # FLAW 4 SETUP (Cryptographic Failures)
    # We will use this field to store a backup PIN in plain text initially.
    backup_pin = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title} by {self.author.username}"