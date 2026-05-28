# # detector/urls.py

# from django.urls import path
# from django.contrib.auth import views as auth_views
# from . import views

# urlpatterns = [
#     # Core Pages
#     path('', views.home_page, name='home'),
#     path('detect/', views.detect_page, name='detect'),
#     path('history/', views.history_page, name='history'),
#     path('dashboard/', views.dashboard_page, name='dashboard'),
#     path('about/', views.about_page, name='about'),
    
#     # User Actions
#     path('flag/<int:prediction_id>/', views.flag_prediction, name='flag'),
    
#     # Authentication
#     path('register/', views.register_page, name='register'),
#     path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    
#     # ✅ THIS IS THE CORRECT LOGOUT PATH
#     # It uses Django's built-in LogoutView and is given the name 'logout'.
#     path('logout/', auth_views.LogoutView.as_view(), name='logout'),
# ]


# detector/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    path('', views.home_page, name='home'),
    path('detect/', views.detect_page, name='detect'),
    path('history/', views.history_page, name='history'),
    path('dashboard/', views.dashboard_page, name='dashboard'),
    path('about/', views.about_page, name='about'),
    path('flag/<int:prediction_id>/', views.flag_prediction, name='flag'),
    path('register/', views.register_page, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]