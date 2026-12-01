#
#
#

import sys

from phidias.Types  import *
from phidias.Main import *
from phidias.Lib import *

class position(Belief):pass
class block(Belief):pass

PHIDIAS.run()
PHIDIAS.shell(globals())

