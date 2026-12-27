import unittest
from core import redact
class Tests(unittest.TestCase):
 def test_assignment(self):self.assertNotIn('secret123',redact('password=secret123'))
 def test_quoted(self):self.assertNotIn('my value',redact('"api_key": "my value", "user":"x"'))
 def test_bearer(self):self.assertNotIn('abc123',redact('Authorization: Bearer abc123'))
 def test_pem(self):self.assertNotIn('privatepayload',redact('-----BEGIN PRIVATE KEY-----\nprivatepayload\n-----END PRIVATE KEY-----'))
 def test_truncated(self):self.assertNotIn('payload',redact('-----BEGIN PRIVATE KEY-----\npayload'))
 def test_personal(self):self.assertNotIn('a@example.com',redact('a@example.com 127.0.0.1',True))
 def test_clean(self):self.assertEqual(redact('INFO process ready'),'INFO process ready')
