"""Regression test: startup must survive a machine with no locale configured.

Bare containers may have no locale installed, so locale.setlocale(LC_ALL, "")
raises locale.Error. main() must fall back to the default C locale and keep
going instead of crashing before curses starts.
"""
import locale
import sys

import pomocli


def test_main_survives_broken_locale(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["pomocli"])

    def boom(*args, **kwargs):
        raise locale.Error("unsupported locale setting")

    monkeypatch.setattr(locale, "setlocale", boom)

    calls = []
    monkeypatch.setattr(pomocli.curses, "wrapper", lambda fn: calls.append(fn))
    pomocli.main()
    assert calls, "main should reach curses.wrapper even without a locale"
