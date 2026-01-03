from django import template

from ..utils import get_and_set_device

register = template.Library()


@register.filter()
def is_mobile(request):
    # Access property .is_mobile, not method .is_mobile()
    return get_and_set_device(request).is_mobile


@register.filter()
def is_desktop(request):
    # Access property .is_desktop
    return get_and_set_device(request).is_desktop


@register.filter()
def is_tablet(request):
    # Access property .is_tablet
    return get_and_set_device(request).is_tablet


@register.filter()
def is_bot(request):
    # Access property .is_bot
    return get_and_set_device(request).is_bot


@register.filter()
def is_television(request):
    # Access property .is_television
    return get_and_set_device(request).is_television
