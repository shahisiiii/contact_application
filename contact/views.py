# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .services import ContactService
from .forms import ContactForm


def create_contact(request):
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            ContactService.create_contact(name, email, message)
            return redirect('post_list')
    else:
        form = ContactForm()
    return render(request, 'create_post.html', {'form': form})
