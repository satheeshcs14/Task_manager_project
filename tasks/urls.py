from django.urls import path
from . import views


urlpatterns = [
    path("assign/<int:user_id>/", views.assign_task, name="assign_task"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("admin/tasks/", views.admin_view_tasks, name="admin_view_tasks"),
    path("admin/assign/", views.admin_assign_user_list, name="admin_assign_user_list"),
    path("admin/assign/<int:user_id>/", views.admin_assign_task, name="admin_assign_task"),
    path("user/tasks/", views.user_view_tasks, name="user_view_tasks"),
    path("superadmin/tasks/", views.superadmin_view_tasks, name="superadmin_view_tasks"),
]
