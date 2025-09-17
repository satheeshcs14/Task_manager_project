from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required,user_passes_test
from users.models import User
from .models import Task
from users.models import User
from tasks.forms import TaskForm

@login_required
def assign_task(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.assigned_to = user
            task.created_by = request.user
            task.save()
            return redirect("superadmin_dashboard") 
    else:
        form = TaskForm()

    return render(request, "tasks/assign_task.html", {"form": form, "user": user})

@login_required
def admin_view_tasks(request):
    tasks = Task.objects.filter(assigned_to=request.user)   
    return render(request, "users/admin_view_tasks.html", {"tasks": tasks})


@login_required
def admin_assign_user_list(request):
    users = User.objects.filter(category=request.user.category, role=User.Roles.USER)
    return render(request, "users/admin_assign_user_list.html", {"users": users})


@login_required
def admin_assign_task(request, user_id):
    user = get_object_or_404(User, id=user_id, category=request.user.category)

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.assigned_to = user
            task.category = request.user.category
            task.save()
            return redirect("admin_dashboard")
    else:
        form = TaskForm()

    return render(request, "tasks/assign_task.html", {"form": form, "user": user})

def is_admin(user):
    return user.is_staff or user.is_superuser  

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    return render(request, "tasks/admin_dashboard.html")

@login_required
def user_view_tasks(request):
    tasks = Task.objects.filter(assigned_to=request.user)
    return render(request, "users/user_view_tasks.html", {"tasks": tasks})


@login_required
def superadmin_view_tasks(request):
    tasks = Task.objects.all().select_related("assigned_to", "created_by")
    return render(request, "tasks/superadmin_view_tasks.html", {"tasks": tasks})
