"""Cross-package source-relative teaching and native coordination tests."""
import importlib
import inspect
from pathlib import Path
import tempfile
import unittest
from Core.activation import learning_index
from Tools import pedagogy, plan
from ICC.icc import Capability, Action, Delta, run

ROOT=Path(__file__).resolve().parents[1]


def inventory():
    modules={}
    # Files with non-module names are research artifacts, not native tool packages.
    for p in sorted(p for p in (ROOT/'Tools').glob('*.py') if p.stem.isidentifier())+[ROOT/'ICC'/'icc.py']:
        name='.'.join(p.relative_to(ROOT).with_suffix('').parts)
        m=importlib.import_module(name)
        modules[name]=tuple(sorted(k for k,v in vars(m).items() if not k.startswith('_')
            and inspect.isfunction(v) and v.__module__==name))
    specs=[p.relative_to(ROOT).as_posix() for p in
           (ROOT/'Documentation'/'Tool Specifications').glob('* Specification.md')]
    specs.append('ICC/ICC Specification.md')
    return specs,modules


class SystemPedagogyTests(unittest.TestCase):
    def test_all_native_packages_have_a_current_orientation(self):
        specs,ops=inventory()
        guide=learning_index(ROOT,specs,ops)
        self.assertEqual(guide['status'],'SOURCE_RELATIVE')
        self.assertEqual(set(guide['modules']),set(ops))
        for module,row in guide['modules'].items():
            with self.subTest(module=module):
                self.assertFalse(row['unresolved_operations'])
                if row['heading']=='Practical orientation':
                    self.assertTrue(row['referenced_operations'])
                    for marker in ('**Question:**','**Example:**','**Inputs:**',
                                   '**Interpretation boundary:**','**Transfer exercise:**','**Related tools:**'):
                        self.assertIn(marker,row['orientation'])

    def test_missing_spec_and_dangling_reference_remain_open(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            spec='Documentation/Tool Specifications/Example Specification.md'
            (root/spec).parent.mkdir(parents=True)
            (root/spec).write_text('# Example\n\n## Practical orientation\n\n'+
                '\x60Tools.example.missing\x60\n',encoding='utf-8')
            r=learning_index(root,[spec],{'Tools.example':['present'],'Tools.absent':['x']})
            self.assertEqual(r['status'],'OPEN')
            self.assertEqual(r['modules']['Tools.example']['unresolved_operations'],('missing',))
            self.assertEqual(r['modules']['Tools.absent']['reason'],'MISSING_OR_AMBIGUOUS_SPECIFICATION')

    def test_actual_plan_pedagogy_and_icc_package_review(self):
        specs,ops=inventory()
        data={}
        packages=(plan.WorkPackage('inventory'),plan.WorkPackage('orientation',('inventory',)),
                  plan.WorkPackage('review',('orientation',)))
        def graph():
            return plan.validate_work_graph(packages)
        def orientation():
            data['guide']=learning_index(ROOT,specs,ops)
            return data['guide']['status']
        def review():
            scopes={k:('interaction.discoverability','instructional.examples','instructional.transfer')
                    for k in ops}
            observations={}
            for k,row in data['guide']['modules'].items():
                if row['status']!='SOURCE_RELATIVE':
                    continue
                reviews={'interaction.discoverability':{'status':'examined',
                    'reason':'Orientation section and native reference check','evidence':row['path'],
                    'alternative':'Retain and evaluate task fit separately'}}
                if 'example' in row['orientation'].lower():
                    reviews['instructional.examples']={'status':'examined','reason':'Source example present',
                        'evidence':row['path']+' orientation','alternative':'Retain; test with learner later'}
                observations[k]={'basis':'fixture-current-source','reviews':reviews}
            data['review']=pedagogy.review_population(basis='fixture-current-source',scopes=scopes,
                                                        observations=observations)
            return data['review']['totals']
        caps=(Capability('inventory','native','declared graph',graph,tool_id='Plan'),
              Capability('orientation','native','source orientation',orientation,tool_id='Observe'),
              Capability('review','native','population review',review,tool_id='Pedagogy'))
        def consume(s,r):
            passed=(r.outcome.status=='VALID_RELATIVE' if r.name=='inventory' else
                    r.outcome=='SOURCE_RELATIVE' if r.name=='orientation' else
                    r.outcome['units']==len(ops))
            return Delta(proved=((r.name,'source-relative fixture'),)) if passed else Delta()
        result=run('Package orientation review only',('inventory','orientation','review'),
                   discover=lambda s:caps,
                   propose=lambda s,c,rs:(Action(s.remaining[0],{}),) if s.remaining else (),
                   consume=consume,verify=lambda s,rs:not s.remaining,
                   min_distinct_tools=3,max_calls=3)
        self.assertEqual(result.status,'COMPLETE_RELATIVE')
        self.assertEqual(data['review']['status'],'OPEN')
        self.assertTrue(all('instructional.transfer' in r['pending'] for r in data['review']['units'].values()))


if __name__=='__main__':
    unittest.main()
