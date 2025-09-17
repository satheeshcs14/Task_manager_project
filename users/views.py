from django.shortcuts import render, redirect 
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q





User = get_user_model()


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if hasattr(user, "role"):  
                if user.role == "SUPERADMIN":
                    return redirect("superadmin_dashboard")
                elif user.role == "ADMIN":
                    return redirect("admin_dashboard")
                else:
                    return redirect("user_dashboard")
            else:  
                if user.is_superuser:
                    return redirect("superadmin_dashboard")
                elif user.is_staff:
                    return redirect("admin_dashboard")
                else:
                    return redirect("user_dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "users/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


########### Dashboard Views for all  ##############

@login_required
def superadmin_dashboard(request):
    return render(request, "users/superadmin_dashboard.html")

@login_required
def admin_dashboard(request):
    return render(request, "users/admin_dashboard.html")


@login_required
def user_dashboard(request):
    return render(request, "users/user_dashboard.html")


########### for the superadmin functions  ##############
@login_required
def superadmin_category_view(request):
    categories = User.Categories.choices  
    roles = User.Roles.choices  

    category_users = {}

    for category_key, category_name in categories:
        category_users[category_name] = {}
        for role_key, role_name in roles:
            users = User.objects.filter(category=category_key, role=role_key)
            category_users[category_name][role_name] = users

    context = {
        "category_users": category_users
    }
    return render(request, "users/superadmin_category.html", context)
