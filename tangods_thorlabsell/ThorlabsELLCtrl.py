#!/usr/bin/python3 -u
from tango import AttrWriteType, DevState, DispLevel
from tango.server import Device, attribute, command, device_property
from time import sleep
import elliptec


class ThorlabsELLCtrl(Device):
    """ThorlabsELLCtrl

    This connects to a Thorlabs Elliptec controller

    """

    Port = device_property(dtype="str", default_value="/dev/ttyThorlabsELL")

    def init_device(self):
        Device.init_device(self)
        self.info_stream("Connecting to controller on port {:s} ...".format(self.Port))
        try:
            self.controller = elliptec.Controller(self.Port, debug=False)
            self.stages = {}
            self.set_state(DevState.ON)
        except:
            self.error_stream("Cannot connect!")
            self.set_state(DevState.OFF)

    def delete_device(self):
        self.controller.close_connection()

    @command(dtype_in=str)
    def add_rotator(self, address):
        self.stages[address] = elliptec.Rotator(self.controller, address, debug=False)

    @command(dtype_in=str, dtype_out=float)
    def get_angle(self, address):
        return self.stages[address].get_angle()
    
    @command(dtype_in=str)
    def set_angle(self, cmd):
        self.stages[cmd.split(';')[0]].set_angle(float(cmd.split(';')[1]))
    
    @command(dtype_in=str)
    def home(self, address):
        self.stages[address].home()

# start the server
if __name__ == "__main__":
    ThorlabsELLCtrl.run_server()
