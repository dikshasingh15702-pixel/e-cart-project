from django.urls import path
from . import views
urlpatterns=[
    path("",views.index),
    path("index/",views.index),
    path("about/",views.about),
    path("team/",views.team),
    path("gallery/",views.gallery),
    path("category/",views.category),
    path("services/",views.services),
    path("product/",views.product),
    path("login/",views.login),
    path("details/",views.details),
    path("register/",views.register),
    path("profile/",views.profile),
    path("orders/",views.orders),
    path("cart/",views.cart),
    path("contact/",views.contact),
    path("dashboard/",views.dashboard),
    path("logout/",views.logout),
    path("myorders/",views.myorders),

]