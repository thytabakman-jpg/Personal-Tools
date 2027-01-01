import unittest
from pedagogy_campaign import components


class CampaignDiscoveryTests(unittest.TestCase):
    def test_nested_python_objects(self):
        rows=components('a.py','class A:\n    def f(self):\n        def _inner():\n            pass\n        return _inner()\n')
        self.assertEqual([(r['kind'],r['name']) for r in rows],
                         [('class-schema','A'),('operation','A.f'),('internal-operation','A.f._inner')])

    def test_markdown_fences_and_hierarchy(self):
        rows=components('a.md','# A\ntext\n## B\n~~~python\n# Not a heading\n~~~\n## C\nend')
        self.assertEqual([(r['name'],r['start'],r['end']) for r in rows],
                         [('A',1,8),('B',3,6),('C',7,8)])

    def test_decoded_and_config_objects(self):
        self.assertEqual(components('a.xz.b64','{"receipt":1}')[0]['kind'],'evidence-field')
        self.assertEqual(components('a.yml','jobs:\n  export:\n    steps:\n')[1]['name'],'export')


if __name__=='__main__':
    unittest.main()
