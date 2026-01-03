import logging
from hashlib import md5

from django.conf import settings
from django.core.cache import DEFAULT_CACHE_ALIAS, caches
from django.utils.module_loading import import_string
from device_detector import DeviceDetector

from .device import Device, get_cacheable_device

logger = logging.getLogger(__name__)

def get_cache_key(ua_string: str) -> str:
    # Ensure we have bytes for md5 hashing
    if isinstance(ua_string, str):
        ua_bytes = ua_string.encode("utf-8")
    else:
        ua_bytes = ua_string
    return "".join(["django_device_detector.", md5(ua_bytes).hexdigest()])

def get_detector_class():
    class_path = getattr(
        settings, "DEVICE_DETECTOR_CLASS", "device_detector.DeviceDetector"
    )
    try:
        return import_string(class_path)
    except ImportError:
        logger.error(f"Could not import {class_path}. Defaulting to device_detector.DeviceDetector.")
        return DeviceDetector

def get_device_cache_backend():
    alias = getattr(settings, "DEVICE_DETECTOR_CACHE", DEFAULT_CACHE_ALIAS)
    if not alias:
        return None
    try:
        return caches[alias]
    except KeyError:
        return None

def get_device(request):
    if not hasattr(request, "META"):
        return Device()

    # Django request.META is standard str in Py3
    ua_string = request.META.get("HTTP_USER_AGENT", "") or ""

    detector_class = get_detector_class()
    cache_backend = get_device_cache_backend()

    if cache_backend:
        key = get_cache_key(ua_string)
        device = cache_backend.get(key)
        if device is None:
            device = get_cacheable_device(ua_string, parser_class=detector_class)
            cache_backend.set(key, device)
        return device

    return get_cacheable_device(ua_string, parser_class=detector_class)

def get_and_set_device(request):
    if hasattr(request, "device"):
        return request.device
    
    # Safety check if request is None (though unlikely in middleware context)
    if not request:
        return Device()

    request.device = get_device(request)
    return request.device