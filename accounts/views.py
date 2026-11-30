from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegisterForm

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, '🎉 Account created successfully! Please sign in with your credentials.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{error}")
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        if request.user.role == 'student':
            return redirect('student_dashboard')
        elif request.user.role == 'recruiter':
            return redirect('recruiter_dashboard')
        return redirect('home')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        # CustomUser uses email as USERNAME_FIELD
        user = authenticate(request, username=email, password=password)
        if user is None:
            user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            if request.POST.get('remember_me'):
                request.session.set_expiry(1209600)  # Keep logged in for 2 weeks
            else:
                request.session.set_expiry(0)  # Browser session only
            messages.success(request, f"Welcome back, {user.username}!")

            # Redirect to next parameter if present
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)

            if user.role == 'student':
                return redirect('student_dashboard')
            elif user.role == 'recruiter':
                return redirect('recruiter_dashboard')
            return redirect('home')
        else:
            messages.error(request, 'Invalid email or password. Please verify your credentials and try again.')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, "You have been successfully logged out.")
    return redirect('login')
