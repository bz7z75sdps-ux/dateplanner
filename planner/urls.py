from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.invitation,
        name='invitation'
    ),

    path(
        'success/',
        views.success,
        name='success'
    ),
]