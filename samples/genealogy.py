# library imports
from phidias.Types import *
from phidias.Main import *
from phidias.Lib import *

# definizione dei beliefs
class parent(Belief): pass
class male(Belief): pass
class female(Belief): pass

# definizione dei goal
class father(Goal): pass
class mother(Goal): pass
class sibling(Goal): pass
class brother(Goal): pass
class sister(Goal): pass

# definizione delle variabili usate
# nel programma (occhio agli apici!)
def_vars('X','Y','P')

# definizione dei goal come predicati logici
father(X,Y) << ( parent(X,Y) & male(X) )
mother(X,Y) << ( parent(X,Y) & female(X) )

sibling(X,Y) << ( parent(P, X) & parent(P, Y) & neq(X,Y) ) # X != Y
brother(X,Y) << (sibling(X,Y) & male(X))
sister(X,Y) << (sibling(X,Y) & female(X))

# inserimento iniziale nella knowledge base
PHIDIAS.assert_belief(male('james1')),
PHIDIAS.assert_belief(male('charles1'))
PHIDIAS.assert_belief(male('charles2'))
PHIDIAS.assert_belief(male('james2'))
PHIDIAS.assert_belief(male('george1'))
PHIDIAS.assert_belief(female('catherine'))
PHIDIAS.assert_belief(female('elizabeth'))
PHIDIAS.assert_belief(female('sophia'))
PHIDIAS.assert_belief(parent('james1', 'charles1'))
PHIDIAS.assert_belief(parent('james1', 'elizabeth'))
PHIDIAS.assert_belief(parent('charles1', 'charles2'))
PHIDIAS.assert_belief(parent('charles1', 'catherine'))
PHIDIAS.assert_belief(parent('charles1', 'james2'))
PHIDIAS.assert_belief(parent('elizabeth', 'sophia'))
PHIDIAS.assert_belief(parent('sophia', 'george1'))

# start dell’engine di PHIDIAS
PHIDIAS.run()

# start della shell interattiva
PHIDIAS.shell(globals())




