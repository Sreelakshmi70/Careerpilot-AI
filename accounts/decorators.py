from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages

def role_required(allowed_roles):
    """
    Decorator to restrict view access to specific roles.
    allowed_roles can be a string ('student') or list/tuple of strings (['student', 'admin']).
    """
    if isinstance(allowed_roles, str):
        allowed_roles = [allowed_roles]

    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')

            if request.user.role not in allowed_roles and not request.user.is_superuser:
                messages.warning(
                    request,
                    f"Access restricted: Your account does not have permission to access this page."
                )
                if request.user.role == 'student':
                    return redirect('student_dashboard')
                elif request.user.role == 'recruiter':
                    return redirect('recruiter_dashboard')
                return redirect('home')

            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator


def student_required(view_func):
    return role_required('student')(view_func)


def recruiter_required(view_func):
    return role_required('recruiter')(view_func)


def admin_required(view_func):
    """Restrict view access to users with role='admin', staff, or superuser."""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')

        if request.user.role != 'admin' and not request.user.is_superuser and not request.user.is_staff:
            messages.warning(
                request,
                "Access restricted: Administrator privileges are required to view this page."
            )
            if request.user.role == 'student':
                return redirect('student_dashboard')
            elif request.user.role == 'recruiter':
                return redirect('recruiter_dashboard')
            return redirect('home')

        return view_func(request, *args, **kwargs)
    return _wrapped_view
