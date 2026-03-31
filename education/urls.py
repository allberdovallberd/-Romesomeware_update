# education/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Esasy URL-ler
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('history/', views.history, name='history'),
    path('how-it-works/', views.how_it_works, name='how_it_works'),
    path('protection/', views.protection, name='protection'),
    path('demo-start/', views.demo_start, name='demo_start'),
    path('login-phish/', views.login_phish, name='login_phish'),
    path('sms-notification/', views.sms_notification, name='sms_notification'),
    path('gmail-phish/', views.gmail_phish, name='gmail_phish'),
    path('second-sms/', views.second_sms, name='second_sms'),
    path('ransom-demand/', views.ransom_demand, name='ransom_demand'),
    path('payment-processing/', views.payment_processing, name='payment_processing'),
    path('payment-result/', views.payment_result, name='payment_result'),
    path('lesson-learned/', views.lesson_learned, name='lesson_learned'),
    path('reset-demo/', views.reset_demo, name='reset_demo'),
    
    # ADMIN URL-ler
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-logs/', views.admin_logs, name='admin_logs'),
    path('admin-payments/', views.admin_payments, name='admin_payments'),
    path('admin-settings/', views.admin_settings, name='admin_settings'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),

    
]