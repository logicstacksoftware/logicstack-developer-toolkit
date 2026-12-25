import unittest
from api_idempotency_example import Store, IdempotencyConflict

class ContractTests(unittest.TestCase):
    def test_replay(self):
        s=Store()
        self.assertEqual(s.submit("a","key",{"n":1}),s.submit("a","key",{"n":1}))
        self.assertEqual(s.effects,1)
    def test_mismatch(self):
        s=Store()
        s.submit("a","key",{"n":1})
        with self.assertRaises(IdempotencyConflict): s.submit("a","key",{"n":2})
        self.assertEqual(s.effects,1)
    def test_tenant_scope(self):
        s=Store()
        self.assertNotEqual(s.submit("a","key",{}),s.submit("b","key",{}))
        self.assertEqual(s.effects,2)
    def test_invalid(self):
        with self.assertRaises(ValueError): Store().submit("","key",{})
    def test_return_copy(self):
        s=Store(); first=s.submit("a","key",{}); first["status"]="changed"
        self.assertEqual(s.submit("a","key",{})["status"],"accepted")

if __name__ == "__main__":
    unittest.main()
