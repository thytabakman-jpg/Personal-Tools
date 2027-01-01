import unittest
from Tools import architect as a, root_cause as r, repair as p, show_me_the_math as m, verify as v
class OpportunityTests(unittest.TestCase):
 def test_shared_path(self):
  self.assertEqual(a.shared_dependency_opportunities({'A':['x'],'B':['y'],'y':['x'],'x':[]},consumers=['A','B']),{'x':{'A':('A','x'),'B':('B','y','x')}})
 def test_no_shared(self):
  self.assertEqual(a.shared_dependency_opportunities({'a':[],'b':[]}),{})
 def test_exposure(self):
  x=r.map_mechanism_exposure(basis='b',population=['a','b','c'],mechanisms={'a':['m'],'b':['m']},observations={'a':{'basis':'b','state':'opportunity'},'b':{'basis':'old','state':'no_opportunity'}})
  self.assertEqual(x['mechanisms']['m'],{'opportunity':['a'],'no_opportunity':[],'open':['b']});self.assertEqual(x['unmapped'],('c',));self.assertEqual(x['causality'],'OPEN')
 def test_generator_gain(self):
  x=p.compare_generators(lambda x:x,{'gain':abs,'regress':lambda x:-1},{'a':-1,'b':2},{'nonnegative':lambda x:x>=0});self.assertEqual(x['candidates']['gain']['status'],'VERIFIED_GAIN_IN_FRAME');self.assertEqual(x['candidates']['regress']['status'],'REJECTED')
 def test_generator_unknown(self):
  x=p.compare_generators(lambda x:x,{'a':lambda x:1/0},{'a':1},{'c':lambda x:x>=0});self.assertEqual(x['candidates']['a']['status'],'OPEN')
 def test_trace(self):
  x=m.assess_render_trace(basis='b',expected=['1','2'],observations={'1':{'basis':'b','metrics':{'jump':3}},'2':{'basis':'old','metrics':{'jump':0}}},upper_bounds={'jump':2});self.assertEqual(x['status'],'FAIL');self.assertEqual(x['frames']['2']['jump'],'OPEN')
 def test_trace_pass(self):
  self.assertEqual(m.assess_render_trace(basis='b',expected=['1'],observations={'1':{'basis':'b','metrics':{'jump':0}}},upper_bounds={'jump':2})['status'],'PASS_RELATIVE')
 def test_population_gain(self):
  k='["a","x"]';w=lambda b,s:v.Witness(k,b,'test',s)
  self.assertEqual(v.verify_population_change(before_basis='a',after_basis='b',units={'a':['x']},before=[w('a','FAIL')],after=[w('b','PASS')])['status'],'GAIN_RELATIVE')
  self.assertEqual(v.verify_population_change(before_basis='a',after_basis='b',units={'a':['x']},before=[w('a','PASS')],after=[])['status'],'OPEN')
  self.assertEqual(v.verify_population_change(before_basis='a',after_basis='b',units={'a':['x']},before=[w('a','PASS')],after=[w('b','FAIL')])['status'],'FAIL')
