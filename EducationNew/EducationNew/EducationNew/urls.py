"""EducationNew URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from EducationNewsApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.log),
    path('add_notification',views.add_notification),
    path('change_password', views.change_password),
    path('edit_notification/<id>', views.edit_notification),
    path('home_page', views.home_page),
    path('view_feedback', views.view_feedback),
    path('view_institution', views.view_institution),
    path('view_notification', views.view_notification),
    path('view_user', views.view_user),
    path('view_verified_institution', views.view_verified_institution),
    path('login_post', views.login_post),
    path('add_notification_post', views.add_notification_post),
    path('change_password_post', views.change_password_post),
    path('edit_notification_post', views.edit_notification_post),
    path('approve/<id>', views.approve),
    path('reject/<id>', views.reject),
    path('delete_notification/<id>', views.delete_notification),
    path('search_post', views.search_post),
]
