from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def activity(request):
    return render(request, 'activity.html')