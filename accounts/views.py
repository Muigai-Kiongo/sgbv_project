# accounts/views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, authenticate
from .forms import CustomUserCreationForm, UserEditForm
from django.contrib.auth.decorators import login_required

def signUp(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f"Account created for {username}!")
            # Optionally log the user in immediately after registration:
            # login(request, user)
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    context = {
        'form': form,
        'title': 'Register'
    }
    return render(request, 'registration/register.html', context)


@login_required
def profile(request):
    user = request.user
    if request.method == 'POST':
        form = UserEditForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect('profile')
    else:
        form = UserEditForm(instance=user)
    context = {
        'form': form,
        'title': 'Profile'
    }
    return render(request, 'profile/profile.html', context)
