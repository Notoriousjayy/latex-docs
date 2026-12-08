import unittest
from dataclasses import replace
from datetime import datetime, timezone, timedelta
from runtime_reference import *

class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 7, tzinfo=timezone.utc)
        self.req = Request("t", frozenset({"headless"}), frozenset({"private"}),
                           "internal", 3, 20, frozenset({"patch"}))
        self.r = RuntimeDescriptor("a", "config-a", frozenset({"headless"}),
                                   "private", frozenset({"internal"}), 3, 10, 5, True)
        self.q = Qualification("config-a", "QUALIFIED", frozenset({"headless"}),
                               self.now + timedelta(days=1), ("evidence",), 80)
    def choose(self, r, q, revoked=frozenset()):
        return select(self.req, ((r,q),), self.now, revoked)
    def test_allowed(self):
        self.assertEqual(self.choose(self.r,self.q), self.r)
    def test_expired(self):
        with self.assertRaises(PermissionError):
            self.choose(self.r,replace(self.q,expires=self.now))
    def test_mismatch(self):
        with self.assertRaises(PermissionError):
            self.choose(self.r,replace(self.q,config_digest="other"))
    def test_capability(self):
        with self.assertRaises(PermissionError):
            self.choose(self.r,replace(self.q,capabilities=frozenset()))
    def test_missing_evidence(self):
        with self.assertRaises(PermissionError):
            self.choose(self.r,replace(self.q,evidence=()))
    def test_route_budget_isolation(self):
        for r in (replace(self.r,route="public"),replace(self.r,cost_bound=21),
                  replace(self.r,isolation=2)):
            with self.assertRaises(PermissionError):
                self.choose(r,self.q)
    def test_revoked(self):
        with self.assertRaises(PermissionError):
            self.choose(self.r,self.q,frozenset({"config-a"}))
    def test_stable_order(self):
        b = replace(self.r,runtime_id="b",config_digest="config-b")
        qb = replace(self.q,config_digest="config-b")
        self.assertEqual(select(self.req,((b,qb),(self.r,self.q)),self.now,frozenset()),self.r)
    def test_independent_verifier(self):
        candidate = FakeRuntime().run(self.req,self.r.config_digest)
        self.assertTrue(verify(self.req,candidate,{"patch":"fixture"}))
        self.assertFalse(verify(self.req,candidate,{"patch":"different"}))
        self.assertFalse(verify(self.req,replace(candidate,claimed_digest="wrong"),{"patch":"fixture"}))
