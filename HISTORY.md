# **History**

## **0.1.0 (18/11/2025)**

* **Initial Release**: First public release of django-device-detector.  
* **Core Features**:  
  * Middleware (DeviceDetectorMiddleware) for lazy detection.  
  * Context processors for template access ({{ device }}).  
  * Template tags ({% if request|is\_mobile %}) for direct checks.  
* **Performance**:  
  * Implemented Device class using @dataclass(slots=True) for minimal memory footprint.  
  * Integrated with Django's cache framework to prevent redundant parsing.  
* **Robustness**:  
  * Added safe fallback logic to ensure request.device is always a typed Device object, even if caching is disabled.  
  * Added comprehensive test suite covering caching, middleware, and template tags.  
* **Compatibility**:  
  * Supports Django 3.2+.  
  * Supports Python 3.7+.