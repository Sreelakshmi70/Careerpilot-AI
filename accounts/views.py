from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegisterForm
from .models import CustomUser

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            if user.role == 'recruiter':
                from recruiters.models import RecruiterProfile
                company_name = form.cleaned_data.get('company_name') or f"{user.username.capitalize()} Technologies"
                RecruiterProfile.objects.get_or_create(
                    user=user,
                    defaults={
                        'company_name': company_name,
                        'company_location': 'Not Set',
                        'designation': 'Recruiter / Hiring Manager'
                    }
                )
            messages.success(request, 'Account created successfully! Please sign in with your credentials.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{error}")
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def _redirect_by_role(user):
    """Redirect authenticated user to their role-specific dashboard."""
    if user.role == 'student':
        return redirect('student_dashboard')
    if user.role == 'recruiter':
        return redirect('recruiter_dashboard')
    if user.role == 'admin' or user.is_superuser or user.is_staff:
        return redirect('admin_dashboard')
    return redirect('home')


def login_view(request):
    if request.user.is_authenticated:
        return _redirect_by_role(request.user)

    if request.method == 'POST':
        identifier = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        # Resolve user case-insensitively by email first, then username
        matched_user = (
            CustomUser.objects.filter(email__iexact=identifier).first()
            or CustomUser.objects.filter(username__iexact=identifier).first()
        )
        auth_email = matched_user.email if matched_user else identifier

        # CustomUser uses email as USERNAME_FIELD
        user = authenticate(request, username=auth_email, password=password)
        if user is None:
            user = authenticate(request, email=auth_email, password=password)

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

            return _redirect_by_role(user)
        else:
            messages.error(request, 'Invalid email/username or password. Please verify your credentials and try again.')
            return render(request, 'accounts/login.html', {'email_value': identifier})

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, "You have been successfully logged out.")
    return redirect('login')
