from django.core.management.base import BaseCommand
from santa.models import Participant
import random


class Command(BaseCommand):
    help = "Assigns Secret Santa pairs randomly."

    def handle(self, *args, **kwargs):
        participants = list(Participant.objects.all())

        if len(participants) < 2:
            self.stdout.write(self.style.ERROR("Not enough participants. Add at least 2 people."))
            return

        random.shuffle(participants)

        # Circular assignment: each person gifts the next one
        for i in range(len(participants)):
            giver = participants[i]
            receiver = participants[(i + 1) % len(participants)]
            giver.assigned_to = receiver
            giver.save()

        self.stdout.write(
            self.style.SUCCESS(f"Secret Santa assignments generated for {len(participants)} participants!")
        )
