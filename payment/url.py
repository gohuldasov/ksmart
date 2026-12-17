from django.conf.urls import url
from payment import views

urlpatterns = [
    url('post_birthpayment/(?P<idd>\w+)',views.post_birthpayment),
    url('post_marriagepayment/(?P<idd>\w+)',views.post_marriagepayment),
    url('post_deathpayment/(?P<idd>\w+)',views.post_deathpayment),
    url('post_incomepayment/(?P<idd>\w+)', views.post_incomepayment),
    url('post_castepayment/(?P<idd>\w+)', views.post_castepayment),
    url('view_payment',views.view_payment),
    url('view_admin/', views.view_payment_admin)

]