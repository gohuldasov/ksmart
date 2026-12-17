from django.conf.urls import url
from complaint import views

urlpatterns = [
    url('post_complaint',views.post_complaint),
    url('view_complaint',views.view_complaint),
    url('uuu/',views.view_complaint_authority),
    url('post_reply/(?P<idd>\w+)',views.post_reply),
    url('view_reply',views.view_reply),
    url('view_reply_user',views.view_reply_user),


]