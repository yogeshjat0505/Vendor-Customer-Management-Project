from home import views
from django.urls import path

urlpatterns = [
    path("", views.show_customers),
    path("customers/", views.show_customers),
    path("addvendor/", views.add_vendor),
    path("addcustomer/", views.add_customer),
    path("updatecustomer/", views.update_customer),
    path("deletecustomer/", views.delete_customer),
]
