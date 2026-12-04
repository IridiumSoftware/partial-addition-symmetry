import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))


def pytest_configure(config):
    config.addinivalue_line('markers', 'slow: long-running check, skipped by the fast suite')
