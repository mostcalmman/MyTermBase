import csv
import tempfile
import unittest
from pathlib import Path

from merge import HEADER, ROOT, build, read_terms


class MergeTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.output = self.root / "merged"

    def source(self, name, *rows):
        path = self.root / "subsets" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join([",".join(HEADER), *rows]), encoding="utf-8-sig")

    def test_nested_sources_share_only_their_own_subset(self):
        self.source("a/names/main.csv", "same,甲,zh-CN")
        self.source("a/titles/sub/films.csv", '"same, longer","甲,乙",zh-CN')
        self.source("b/basic.csv", "same,丙,zh-CN")
        build(self.root)
        self.assertEqual({p.name for p in self.output.iterdir()}, {"a.csv", "b.csv"})
        with (self.output / "a.csv").open(encoding="utf-8") as f:
            self.assertEqual(list(csv.reader(f)), [
                HEADER, ["same, longer", "甲,乙", "zh-CN"], ["same", "甲", "zh-CN"]
            ])
        self.assertEqual((self.output / "b.csv").read_text(encoding="utf-8").splitlines()[1:],
                         ["same,丙,zh-CN"])

    def test_single_subset_and_stale_output(self):
        self.source("a/basic.csv", "x,甲,zh-CN")
        self.source("b/basic.csv", "x,乙,zh-CN")
        build(self.root, "a")
        self.assertFalse((self.output / "b.csv").exists())
        self.source("a/basic.csv", "x,新,zh-CN")
        with self.assertRaisesRegex(ValueError, "stale"):
            build(self.root, "a", check=True)
        self.assertIn("甲", (self.output / "a.csv").read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            build(self.root, "../merged")
        build(self.root)
        (self.output / "old.csv").touch()
        with self.assertRaisesRegex(ValueError, "Unexpected output"):
            build(self.root, check=True)

    def test_invalid_data_stops_all_outputs(self):
        self.source("a/main.csv", "x,甲,zh-CN")
        self.source("b/basic.csv", "y,乙,zh-CN")
        for bad in ("Y,丙,zh-CN", "z,,zh-CN", "z,丙", "z,丙,en", "z ,丙,zh-CN", ""):
            with self.subTest(row=bad):
                self.source("b/nested/other.csv", bad)
                with self.assertRaises(ValueError):
                    build(self.root)
                self.assertFalse(self.output.exists())

    def test_published_glossaries(self):
        build(ROOT, check=True)
        uma, ll = [
            {src: target for src, target, _ in read_terms(ROOT / "subsets" / name)}
            for name in ("umamusume", "lovelive")
        ]
        self.assertEqual(uma["ヴィブロス"], "强击")
        self.assertNotIn("ラブライブ", uma)
        self.assertNotIn("ウマ娘", ll)
        self.assertEqual(ll["ラブライブ"], "lovelive")
        for source, target in ll.items():
            if "ラブライブ" in source:
                self.assertIn("lovelive", target, source)
                self.assertNotIn("ラブライブ", target, source)


if __name__ == "__main__":
    unittest.main()
