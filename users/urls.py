from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("superadmin-dashboard/", views.superadmin_dashboard, name="superadmin_dashboard"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("user-dashboard/", views.user_dashboard, name="user_dashboard"),
    path("superadmin/category/", views.superadmin_category_view, name="superadmin_category"),

]
