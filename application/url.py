from django.conf.urls import url
from application import views


urlpatterns=[
    url('post_appliction/', views.post_application),
    url('view_application/',views.view_application),
    url('view_application_authoity/',views.view_application_authority),
    url('view_applicationstatus/',views.view_applicationstatus),
    url('app/(?P<idd>\w+)', views.apprv),
    url('rej/(?P<idd>\w+)',views.reject),
    url('approved_app/', views.approved_application)
]