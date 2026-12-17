from django.conf.urls import url
from authority import views

urlpatterns = [
    url('post_authority/',views.reg_authority),
    url('view_authority/',views.view_authority),
    url('view_authority_public/',views.view_authority_public),
    url('app/(?P<idd>\w+)', views.apprv),
    url('rej/(?P<idd>\w+)',views.reject)
]