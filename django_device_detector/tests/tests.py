# coding=utf-8
from django.test import SimpleTestCase
from django.test.client import Client, RequestFactory
from django.test.utils import override_settings

from django_device_detector import utils
from django_device_detector.device import Device
from django_device_detector.templatetags import device_detector
from django_device_detector.utils import get_and_set_device, get_cache_key, get_device
from django.urls import reverse

iphone_ua_string = "Mozilla/5.0 (iPhone; CPU iPhone OS 5_1 like Mac OS X) AppleWebKit/534.46 (KHTML, like Gecko) Version/5.1 Mobile/9B179 Safari/7534.48.3"
ipad_ua_string = "Mozilla/5.0(iPad; U; CPU iPhone OS 3_2 like Mac OS X; en-us) AppleWebKit/531.21.10 (KHTML, like Gecko) Version/4.0.4 Mobile/7B314 Safari/531.21.10"
long_ua_string = "Mozilla/4.0 (compatible; MSIE 8.0; Windows NT 5.1; Trident/4.0; Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1; SV1) ; .NET CLR 1.1.4322; .NET CLR 2.0.50727; InfoPath.3; .NET CLR 3.0.04506.30; .NET CLR 3.0.04506.648; .NET CLR 3.5.21022; .NET CLR 3.0.4506.2152; .NET CLR 3.5.30729; .NET4.0C; .NET4.0E)"
empty_ua_string = ""

class MiddlewareTest(SimpleTestCase):

    def tearDown(self):
        cache = utils.get_device_cache_backend()
        if cache:
            cache.clear()

    def test_middleware_assigns_device(self):
        client = Client(HTTP_USER_AGENT=ipad_ua_string)
        response = client.get(reverse("device_detector_test"))
        self.assertIsInstance(response.context["device"], Device)

    def test_cache_is_set(self):
        request = RequestFactory(HTTP_USER_AGENT=iphone_ua_string).get("")
        device = get_device(request)
        self.assertIsInstance(device, Device)
        
        cache = utils.get_device_cache_backend()
        self.assertIsInstance(cache.get(get_cache_key(iphone_ua_string)), Device)

    def test_empty_device_does_not_cause_error(self):
        request = RequestFactory().get("")
        device = get_device(request)
        self.assertIsInstance(device, Device)

    def test_get_and_set_device(self):
        request = RequestFactory().get("")
        get_and_set_device(request)
        self.assertIsInstance(request.device, Device)

    def test_filters_can_be_loaded_in_template(self):
        client = Client(HTTP_USER_AGENT=ipad_ua_string)
        response = client.get(reverse("device_detector_test_filters"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response, "Just making sure all the filters can be used without errors"
        )

    def test_filters(self):
        request = RequestFactory(HTTP_USER_AGENT=iphone_ua_string).get("")
        self.assertTrue(device_detector.is_mobile(request))
        self.assertFalse(device_detector.is_television(request))
        self.assertFalse(device_detector.is_tablet(request))
        self.assertFalse(device_detector.is_desktop(request))
        self.assertFalse(device_detector.is_bot(request))
        
    def test_unknown_device(self):
        request = RequestFactory(HTTP_USER_AGENT=empty_ua_string).get("")
        device = get_device(request)
        self.assertFalse(device.is_known)
        self.assertEqual(device.device_type, "")
        self.assertEqual(device.pretty_print(), "Unknown")

    def test_get_cache_key(self):
        self.assertEqual(
            get_cache_key(long_ua_string),
            "django_device_detector.c226ec488bae76c60dd68ad58f03d729",
        )
        self.assertEqual(
            get_cache_key(iphone_ua_string),
            "django_device_detector.00705b9375a0e46e966515fe90f111da",
        )

    @override_settings(DEVICE_DETECTOR_CACHE=None)
    def test_disabled_cache(self):
        request = RequestFactory(HTTP_USER_AGENT=iphone_ua_string).get("")
        device = get_device(request)
        self.assertIsInstance(device, Device)
        self.assertIsNone(utils.get_device_cache_backend())


    @override_settings(DEVICE_DETECTOR_CACHE="test")
    def test_custom_cache(self):
        request = RequestFactory(HTTP_USER_AGENT=iphone_ua_string).get("")
        device = get_device(request)
        self.assertIsInstance(device, Device)
        
        test_cache = utils.get_device_cache_backend()
        self.assertIsInstance(test_cache.get(get_cache_key(iphone_ua_string)), Device)


unicode_ua_string = "Mozilla/5.0 (Linux; Android 4.4.2; X325 – Locked to Life Wireless Build/KOT49H) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/30.0.0.0 Mobile Safari/537.36"


class UtilsTest(SimpleTestCase):

    @override_settings(DEVICE_DETECTOR_CACHE=None)
    def test_unicode_ua_string(self):
        request = RequestFactory(HTTP_USER_AGENT=unicode_ua_string).get("")
        self.assertTrue(device_detector.is_mobile(request))