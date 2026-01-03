def device(request):
    """
    Adds the 'device' object to the template context.

    Relies on DeviceDetectorMiddleware being installed.
    """
    # getattr is used for safety, in case middleware is not installed
    return {"device": getattr(request, "device", None)}
