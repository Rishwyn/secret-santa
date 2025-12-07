from django.db import models

class Participant(models.Model):
    name = models.CharField(max_length=100, unique=True)
    assigned_to = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.name

