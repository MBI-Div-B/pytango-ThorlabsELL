from .ThorlabsELLCtrl import ThorlabsELLCtrl
from .ThorlabsELLStage import ThorlabsELLStage

def main():
    import sys
    import tango.server

    args = ["ThorlabsELL"] + sys.argv[1:]
    tango.server.run((ThorlabsELLCtrl, ThorlabsELLStage), args=args)
