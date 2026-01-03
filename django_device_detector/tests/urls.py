from django.urls import re_path
from django_device_detector.tests import views

urlpatterns = [
    re_path(r"^device_detector/", views.test, name="device_detector_test"),
    re_path(r"^filters/", views.test_filters, name="device_detector_test_filters"),
]