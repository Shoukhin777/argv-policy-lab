# Created and owned by Shoukhin.
import unittest
from tool import decide
def rule(i="a",args=None,required=False):return dict(id=i,argv=["example","--status"] if args is None else args,approval_required=required)
def run(rules,args=None,approved=False):return decide(dict(rules=rules,request=dict(argv=["example","--status"] if args is None else args,approved=approved)))
class Tests(unittest.TestCase):
    def test_exact(self):self.assertTrue(run([rule()])["allowed"])
    def test_default(self):self.assertEqual(run([])["reason"],"no_exact_rule")
    def test_extra(self):self.assertFalse(run([rule()],["example","--status","extra"])["allowed"])
    def test_order(self):self.assertFalse(run([rule()],["--status","example"])["allowed"])
    def test_approval(self):
        self.assertEqual(run([rule(required=True)])["reason"],"approval_required")
        self.assertTrue(run([rule(required=True)],approved=True)["allowed"])
    def test_no_echo(self):self.assertNotIn("argv",run([rule()]))
    def test_duplicate(self):
        for rs in ([rule(),rule("b")],[rule(),rule(args=["other"])]):
            with self.assertRaises(ValueError):run(rs)
    def test_invalid(self):
        for args in ([],[""],["x",1],["x","line\nnext"]):
            with self.assertRaises(ValueError):run([],args)
        with self.assertRaises(ValueError):run([],approved=1)
