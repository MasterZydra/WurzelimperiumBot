#!/usr/bin/env python
# -*- coding: utf-8 -*-

class HTTPStateError(Exception):
    """Raised if HTTP State is not OK or not found."""

class HTTPContentError(Exception):
    """Raised if an ingame error message was found in HTTP content."""

class JSONError(Exception):
    """Raised if JSON data is unavailable or invalid."""

class HTTPRequestError(Exception):
    """Raised if HTTP request failed."""

class YAMLError(Exception):
    """Raised if YAML content is unavailable or invalid."""