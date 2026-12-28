from django.urls import path
from . import views

app_name = "website"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("features/", views.features, name="features"),
    path("how-it-works/", views.how_it_works, name="how_it_works"),
    path("software-integration/", views.software_integration, name="software_integration"),
    path("specifications/", views.specifications, name="specifications"),
    path("gallery/", views.gallery, name="gallery"),
    path("purchase/", views.purchase, name="purchase"),
    path("faq/", views.faq, name="faq"),
    path("contact/", views.contact, name="contact"),
    path("thanks/<str:tracking_code>/", views.thanks, name="thanks"),
]
