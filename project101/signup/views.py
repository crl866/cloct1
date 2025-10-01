from django.shortcuts import render, redirect
from .forms import UserForm

def user_signup(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success_page')  # Redirect to a success page
    else:
        form = UserForm()
    return render(request, 'signup/user_signup.html', {'form': form})

def success_page(request):
    return render(request, 'signup/success.html')

