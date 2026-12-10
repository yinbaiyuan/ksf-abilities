"""Run: PLANTUML_JAR=/absolute/plantuml.jar python3 this-file.py"""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/render-markdown.py'
spec = importlib.util.spec_from_file_location('renderer', SCRIPT)
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)
VALID = '@startuml\n!pragma layout smetana\nstart\n:提交申请;\nstop\n@enduml\n'


class Extraction(unittest.TestCase):
    def test_ignores_other_fences_and_supports_tildes(self):
        text = '````markdown\n```plantuml\nnot a real diagram\n```\n````\n~~~plantuml\n' + VALID + '~~~\n'
        self.assertEqual(renderer.extract(text), [(7, VALID)])

    def test_missing_closing_fence(self):
        with self.assertRaisesRegex(ValueError, 'unclosed'):
            renderer.extract('```plantuml\n' + VALID)

    def test_multiple_diagrams_in_one_fence(self):
        with self.assertRaisesRegex(ValueError, 'exactly one'):
            renderer.extract('```plantuml\n' + VALID * 2 + '```\n')

    def test_no_diagram_is_not_success(self):
        with self.assertRaisesRegex(ValueError, 'no plantuml'):
            renderer.extract('ordinary markdown')


class Rendering(unittest.TestCase):
    def invoke(self, root, text, jar, name='out', java='java'):
        md = root / 'source.md'
        md.write_text(text, encoding='utf-8')
        before = md.read_bytes()
        result = subprocess.run([sys.executable, str(SCRIPT), str(md), '--jar', jar,
                                 '--java', java, '--out', str(root / name)], capture_output=True, text=True)
        self.assertEqual(before, md.read_bytes())
        report_path = root / name / 'render.json'
        return result, json.loads(report_path.read_text()) if report_path.exists() else None

    def test_missing_jar_keeps_sources(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            result, report = self.invoke(root, '```plantuml\n' + VALID + '```\n', str(root / 'missing.jar'))
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(report['status'], 'failed')
            self.assertEqual((root / 'out/01.puml').read_text(), VALID)
            self.assertFalse((root / 'out/01.svg').exists())

    @unittest.skipUnless(os.environ.get('PLANTUML_JAR'), 'PLANTUML_JAR required for integration')
    def test_missing_java_keeps_sources(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            result, report = self.invoke(root, '```plantuml\n' + VALID + '```\n', os.environ['PLANTUML_JAR'], java=str(root / 'missing-java'))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('error', report)
            self.assertTrue((root / 'out/01.puml').exists())

    @unittest.skipUnless(os.environ.get('PLANTUML_JAR'), 'PLANTUML_JAR required for integration')
    def test_bad_graph_does_not_hide_good_graph(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            text = '```plantuml\n@startuml\nthis is definitely invalid ???\n@enduml\n```\n```plantuml\n' + VALID + '```\n'
            result, report = self.invoke(root, text, os.environ['PLANTUML_JAR'])
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual([x['status'] for x in report['diagrams']], ['failed', 'rendered'])
            self.assertFalse((root / 'out/01.svg').exists())
            self.assertTrue((root / 'out/02.svg').exists())
            again, _ = self.invoke(root, text, os.environ['PLANTUML_JAR'])
            self.assertNotEqual(again.returncode, 0)

    @unittest.skipUnless(os.environ.get('PLANTUML_JAR'), 'PLANTUML_JAR required for integration')
    def test_upstream_change_has_new_source_digest_and_preview(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            text = '```plantuml\n' + VALID + '```\n'
            first, a = self.invoke(root, text, os.environ['PLANTUML_JAR'], name='before')
            second, b = self.invoke(root, text.replace('提交申请', '保存草稿'), os.environ['PLANTUML_JAR'], name='after')
            self.assertEqual((first.returncode, second.returncode), (0, 0))
            self.assertNotEqual(a['sha256'], b['sha256'])
            self.assertNotEqual(a['diagrams'][0]['sha256'], b['diagrams'][0]['sha256'])
            self.assertIn('保存草稿', (root / 'after/01.svg').read_text())
            self.assertNotIn('提交申请', (root / 'after/01.svg').read_text())


if __name__ == '__main__':
    unittest.main(verbosity=2)
