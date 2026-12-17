from django.conf.urls import url
from temp import views

urlpatterns = [
        url('admin/',views.admin),
        url('authority/',views.authority),
        url('public/',views.pubic),
        url('user/',views.user),
        url('certificateform/',views.certificateform),
        url('loginpage/',views.loginpage),
        url('birth/',views.birth),
        url('marriage/',views.marriage),
        url('death/',views.death),
        url('sample/',views.sample),
        url('authoritydemo/',views.authoritydemo),
        url('publicdemo/',views.publicdemo),
        url('admindemo/',views.admindemo),
        url('contact/',views.contact),


]