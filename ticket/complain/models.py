from django.db import models

class Ticket(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    priority = models.CharField(max_length=100)

    def __str__(self):
        return self.title

        