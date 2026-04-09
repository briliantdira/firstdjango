from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'index.html')

def blog(request):
    return render(request, 'blog.html')

def kontak(request):
    return render(request, 'kontak.html')

def biodata(request):
    return render(request, 'biodata.html')