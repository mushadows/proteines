#!/usr/bin/env bash
set -eu
printf 'def parse_port(text):\n    port = int(text)\n    if port < 0 or port > 65536:\n        raise ValueError("port")\n    return port\n' > ports.py
printf 'import unittest\nfrom ports import parse_port\n\nclass T(unittest.TestCase):\n    def test_ok(self):\n        self.assertEqual(parse_port("80"), 80)\n    def test_hors_bornes(self):\n        with self.assertRaises(ValueError):\n            parse_port("70000")\n' > test_ports.py
