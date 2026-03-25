from django.shortcuts import render
from .models import Event

def event_dashboard(request):
    events = Event.objects.all().order_by('-id') # Newest first as seen in image
    return render(request, 'dashboard.html', {'events': events})
