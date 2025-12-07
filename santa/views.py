from django.shortcuts import render
from .models import Participant

def gift_lookup(request):
    result = None
    error = None

    if request.method == "POST":
        name = request.POST.get("name", "").strip()

        if not name:
            error = "Please enter a valid name."
        else:
            try:
                person = Participant.objects.get(name__iexact=name)
                if person.assigned_to:
                    result = person.assigned_to.name
                else:
                    result = "Assignments have not been generated yet."
            except Participant.DoesNotExist:
                error = "Name not found. Check spelling!"

    return render(request, "santa/index.html", {"result": result, "error": error})
