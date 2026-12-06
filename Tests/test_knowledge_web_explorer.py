import unittest
from Tools.knowledge_web_explorer import audit, closure, propose_repairs

class TestKnowledgeWebExplorer(unittest.TestCase):
    def setUp(self):
        self.src={'README.md':'# Home\n[child](sub/a.md)', 'sub/README.md':'[home](../README.md)', 'sub/a.md':'[home](../README.md#home)'}
    def scan(self, src=None, complete=True):
        return audit('frozen',self.src,self.src if src is None else src,['README.md'],complete=complete)
    def test_all_entries(self):
        r=self.scan(); self.assertEqual(r['status'],'PASS_RELATIVE'); self.assertEqual(set(r['entries']),set(self.src)|{'.','sub'}); self.assertEqual(r['unreachable'],{})
    def test_reverse_is_not_forward(self):
        src=dict(self.src); src['sub/a.md']='nothing'; r=self.scan(src)
        self.assertIn('sub/a.md',r['unreachable']); self.assertIn('README.md',closure(r,['sub/a.md'])['distances']); self.assertNotIn('README.md',closure(r,['sub/a.md'],direction='forward')['distances'])
    def test_missing_body_and_incomplete(self):
        self.assertEqual(self.scan(complete=False)['status'],'OPEN'); self.assertEqual(self.scan({'README.md':'# Home'})['missing_bodies'],['sub/README.md','sub/a.md'])
    def test_broken_and_anchor(self):
        src=dict(self.src); src['sub/a.md']='[bad](../lost.md) [anchor](../README.md#gone)'; r=self.scan(src); self.assertEqual({x['reason'] for x in r['defects']},{'MISSING_TARGET','MISSING_OR_UNSUPPORTED_ANCHOR'})
    def test_folder_not_dependency(self):
        r=self.scan(); self.assertEqual(closure(r,['sub'])['distances'],{'sub':0})
    def test_repair(self):
        src=dict(self.src); src['sub/a.md']='[home](../old.md#old)'; r=propose_repairs('b',src,src,['README.md'],{'old.md#old':'README.md#home'},complete=True); self.assertEqual(r['status'],'CANDIDATE_PASS_RELATIVE'); self.assertEqual(r['edits']['sub/a.md'],'[home](../README.md#home)'); self.assertEqual(src['sub/a.md'],'[home](../old.md#old)')
    def test_no_guess(self):
        src=dict(self.src); src['sub/a.md']='[home](../old.md#old)'; self.assertEqual(propose_repairs('b',src,src,['README.md'],{},complete=True)['edits'],{}); self.assertRaises(ValueError,propose_repairs,'b',src,src,['README.md'],{'old.md#old':'README.md'},complete=True)
    def test_code_not_links(self):
        src=dict(self.src); src['sub/a.md']+='\n```md\n[x](bad)\n```\n`[x](bad)`\n<!-- [x](bad) -->'; self.assertEqual(self.scan(src)['defects'],[])
    def test_unsupported_open(self):
        src=dict(self.src); src['sub/a.md']+='\n[x](a(b).md)'; self.assertEqual(self.scan(src)['status'],'OPEN')
    def test_external_explicit(self):
        src=dict(self.src); src['sub/a.md']+='\n[web](https://example.org)'; self.assertEqual(self.scan(src)['unchecked'][0]['reason'],'EXTERNAL_NOT_CHECKED')
    def test_invalid_entry(self):
        self.assertRaises(ValueError,audit,'b',self.src,self.src,['README.md'],folder_entries={'sub':'README.md'})
    def test_image_not_clickable_route(self):
        src=dict(self.src); src['sub/a.md']='![home](../README.md)'; r=self.scan(src); self.assertIn('sub/a.md',r['unreachable']); self.assertIn('README.md',closure(r,['sub/a.md'])['distances'])
    def test_partial_inventory_no_rewrite(self):
        src=dict(self.src); src['sub/a.md']='[home](../old.md)'; r=propose_repairs('b',src,src,['README.md'],{'old.md':'README.md'},complete=False); self.assertFalse(r['edits'])

    def test_authority_columns_match_directed_shortest_path_oracle(self):
        from itertools import product
        ids=('a.md','b.md','c.md')
        for bits in product((False,True),repeat=9):
            src={a:'\n'.join('[link]('+b+')' for j,b in enumerate(ids)
                            if bits[3*i+j]) for i,a in enumerate(ids)}
            for targets in (('a.md',),('c.md','a.md'),ids):
                r=audit('frozen',ids,src,targets,complete=True)
                # Independent Floyd-Warshall oracle; no reverse traversal.
                d={(a,b):0 if a==b else 1 if bits[3*i+j] else 99
                   for i,a in enumerate(ids) for j,b in enumerate(ids)}
                for k in ids:
                    for a in ids:
                        for b in ids:
                            d[a,b]=min(d[a,b],d[a,k]+d[k,b])
                expected={a:{b:d[a,b] for b in targets if d[a,b]<99} for a in ids}
                expected['.']={}
                self.assertEqual(r['distances'],expected)
                self.assertEqual(r['unreachable'],{a:sorted(set(targets)-ds.keys())
                    for a,ds in expected.items() if set(targets)-ds.keys()})
    def test_only_one_traversal_per_declared_authority(self):
        from unittest.mock import patch
        from Tools import knowledge_web_explorer as kwe
        with patch.object(kwe,'_reachable',wraps=kwe._reachable) as traverse:
            self.scan()
            self.assertEqual(traverse.call_count,1)
