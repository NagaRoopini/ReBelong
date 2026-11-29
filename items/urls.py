from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),

    path('item/<int:pk>/', views.item_detail, name='item_detail'),

    path('register/', views.register_view, name='register'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),

    path('report/', views.report_item, name='report_item'),

    path('my-reports/', views.my_reports, name='my_reports'),

    path('item/<int:pk>/returned/', views.mark_as_returned, name='mark_as_returned'),

    path('item/<int:pk>/delete/', views.delete_report, name='delete_report'),

    path('item/<int:pk>/edit/', views.edit_report, name='edit_report'),

    path('profile/', views.profile_view, name='profile'),
    
    # PASSWORD RESET USING OTP

    path('password-reset/',views.password_reset_request,name='password_reset'),

    path('verify-otp/',views.verify_otp,name='verify_otp'),

    path('reset-new-password/',views.reset_new_password,name='reset_new_password'),

]
