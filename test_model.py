import unittest
from model import Parameters, equilibrium, simulate, residual

class FoundationTests(unittest.TestCase):
    def test_original_terminal(self):
        p=Parameters()
        s=simulate(p)
        for x,y in zip(s,(0.832932,0.735200,1.454134)):
            self.assertAlmostEqual(x,y,places=6)
        self.assertAlmostEqual(s[0]*s[1],0.612372,places=6)
        self.assertLess(residual(s,p),1e-6)

    def test_grid_replay(self):
        expected=((0.050877,0.245208,0.370629),(0.260495,0.612372,0.742803),(0.324125,0.687519,0.815042))
        for i,a in enumerate((0.2,1.2,2.5)):
            for j,c in enumerate((0.2,1.0,2.5)):
                p=Parameters(a=a,c=c)
                r,s,_=simulate(p)
                self.assertAlmostEqual(r*s,expected[i][j],places=6)
                eq=equilibrium(p)
                self.assertLess(residual(eq,p),1e-12)

    def test_multiple_initial_conditions(self):
        p=Parameters()
        eq=equilibrium(p)
        for initial in ((0,0,0),(1,1,2),(0.9,0.1,0.2)):
            s=simulate(p,steps=6000,initial=initial)
            self.assertLess(max(abs(x-y) for x,y in zip(s,eq)),1e-8)

    def test_sensitivity(self):
        for a in (0.2,1.2,2.5):
            for c in (0.2,1,2.5):
                p=Parameters(a=a,c=c)
                x=equilibrium(p)
                for q in (Parameters(a=a+0.1,c=c),Parameters(a=a,c=c+0.1)):
                    y=equilibrium(q)
                    self.assertGreater(y[0],x[0])
                    self.assertGreater(y[1],x[1])
                    self.assertLess(y[0]*y[1],1)

    def test_invalid_domain(self):
        with self.assertRaises(ValueError):
            Parameters(T=0)
        with self.assertRaises(ValueError):
            simulate(Parameters(),initial=(-1,0,0))

if __name__=="__main__":
    unittest.main()

