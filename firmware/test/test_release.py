import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"tools/release"))
from plan import next_tag, merge_pr

class ReleaseTest(unittest.TestCase):
    def test_initial(self):
        self.assertEqual(next_tag(["v0.0.0-ci.gabcd"]), "v0.1.0")
    def test_patch(self):
        self.assertEqual(next_tag(["v0.1.0", "v0.1.1-rc.1"]), "v0.1.1")
        self.assertEqual(next_tag(["v3.1.9"]), "v3.2.0")
        self.assertEqual(next_tag(["v3.9.9"]), "v4.0.0")
        with self.assertRaises(ValueError): next_tag(["v9.9.9"])
    def test_verified_merge(self):
        p={"merged_at":"2027-01-01","merge_commit_sha":"abc","number":1,
           "base":{"ref":"main","repo":{"full_name":"a/b"}}}
        self.assertEqual(merge_pr([p],"a/b","abc"),1)
        self.assertIsNone(merge_pr([p],"a/b","def"))
        self.assertIsNone(merge_pr([p],"other/b","abc"))
        self.assertIsNone(merge_pr([{**p,"merged_at":None}],"a/b","abc"))
        self.assertIsNone(merge_pr([],"a/b","abc"))

if __name__=="__main__": unittest.main()
