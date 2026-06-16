#!/usr/bin/env python3
"""Odoo RBAC Master AI audit runner.

Usage (called from the OpenClaw UI or another agent)::

    python3 run_audit.py <odoo_url> <db> <username> <password>

The script:
1. Authenticates to Odoo and obtains a session cookie.
2. Creates a temporary ``role.audit`` record for the user.
3. Retrieves the list of Odoo groups (XML IDs) assigned to the user.
4. Maps those groups to the logical business roles defined in ``role_mapping.ROLE_MAP``.
5. For each resolved role, executes the corresponding test‑suite script (if present).
   The convention is ``<role>_test_suite.py`` in the workspace root – e.g.
   ``team_director_test_suite.py`` for ``TEAM_DIRECTOR``.
6. Merges the JSON results of all suites and formats a final security‑audit
   report according to the *REQUIRED OUTPUT FORMAT* from the master prompt.
7. Deletes the temporary ``role.audit`` record.

The script never performs write/delete actions beyond what the role‑specific
test suites are allowed to do. All subprocess calls are limited to a 2‑minute
timeout.
"""

import sys
import json
import os
import subprocess
import time
from urllib.parse import urljoin
import requests

# --- Helpers ---------------------------------------------------------------

def authenticate(base_url, db, login, password):
    """Authenticate to Odoo and return a ``requests.Session`` with the cookie.
    Raises ``RuntimeError`` on failure.
    """
    session = requests.Session()
    auth_payload = {
        "jsonrpc": "2.0",
        "method": "call",
        "params": {"db": db, "login": login, "password": password},
    }
    resp = session.post(url