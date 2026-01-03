# -*- coding: utf-8 -*-
import os
from setuptools import setup, find_packages
import os
import re
from setuptools import setup, find_packages

os.chdir(os.path.normpath(os.path.join(os.path.abspath(__file__), os.pardir)))

def get_version(package):
    """
    Return package version as listed in `__init__.py`.
    """
    init_py = open(os.path.join(package, '__init__.py')).read()
    match = re.search("__version__ = ['\"]([^'\"]+)['\"]", init_py)
    if match:
        return match.group(1)
    raise RuntimeError("Cannot find version string.")

version = get_version('django_device_detector')

with open(os.path.join(os.path.dirname(__file__), 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='django-device-detector',
    version=version,
    packages=find_packages(exclude=['tests*']),
    long_description=long_description,
    long_description_content_type='text/markdown',
    include_package_data=True,
)