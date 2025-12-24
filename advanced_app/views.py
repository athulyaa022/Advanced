from django.shortcuts import render, redirect
from .forms import NewsletterSubscriptionForm

# Create your views here.
def home(request):
    return render(request, 'index.html') 

from django.shortcuts import redirect

def newsletter_subscription(request):
    if request.method == 'POST':
        form = NewsletterSubscriptionForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('/')
