#!/usr/bin/python3 -u
from tango import AttrWriteType, DevState, DeviceProxy
from tango.server import Device, attribute, command, device_property
from time import sleep

class ThorlabsELLStage(Device):
    """ThorlabsELLStage

    This controls a Thorlabs Elliptec stage

    """

    CtrlDevice = device_property(dtype="str", default_value="domain/family/member")
    Address = device_property(dtype="str", default_value="0")

    position = attribute(
        min_value=0.0,
        max_value=359.99,
        dtype="float",
        access=AttrWriteType.READ_WRITE,
        label="Position",
        unit="degree",
        format="%10.5f",
        doc="absolute position in degrees",
    )

    def init_device(self):
        Device.init_device(self)
        self.info_stream("Connecting to Tango controller device {:s} ...".format(self.CtrlDevice))
        try:
            self.ctrl = DeviceProxy(self.CtrlDevice)
            self.ctrl.add_rotator(self.Address)
            self.set_state(DevState.ON)
        except:
            self.error_stream("Cannot connect!")
            self.set_state(DevState.OFF)

    def delete_device(self):
        pass

    def read_position(self):
        return self.ctrl.get_angle(self.Address)

    def write_position(self, value):
        self.ctrl.set_angle(self.Address+';'+str(value))

    @command()
    def Home(self):
        self.ctrl.home(self.Address)

# start the server
if __name__ == "__main__":
    ThorlabsELLStage.run_server()
