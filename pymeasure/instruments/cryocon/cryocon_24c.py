#
# This file is part of the PyMeasure package.
#
# Copyright (c) 2013-2026 PyMeasure Developers
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.
#

from pymeasure.instruments import Instrument, SCPIMixin

from .cryocon_base import (
    CryoconAnalogLoop,
    CryoconBase,
    CryoconHeaterLoop1,
    CryoconHeaterLoop2,
    CryoconInputChannel,
)


class Cryocon24C(SCPIMixin, CryoconBase):
    """Represents the Cryo-con Model 24C Cryogenic Temperature Controller.

    Provides a high-level interface for interacting with the instrument.
    The Model 24C has four input channels (A, B, C, D) and four control loops (1, 2, 3, 4).

    .. code-block:: python

        controller = Cryocon24C("TCPIP::192.168.1.5::5000::SOCKET")

        print(controller.input_A.temperature)       # Print the temperature at sensor A
        controller.loop_1.setpoint = 50.0            # Set loop 1 setpoint to 50.0 K
        controller.loop_1.control_mode = "PID"       # Set loop 1 control mode to PID
        controller.loop_1.range = "LOW"              # Set loop 1 heater range to LOW
        controller.control_enabled = True            # Engage all control loops
    """

    input_A = Instrument.ChannelCreator(CryoconInputChannel, "A")
    input_B = Instrument.ChannelCreator(CryoconInputChannel, "B")
    input_C = Instrument.ChannelCreator(CryoconInputChannel, "C")
    input_D = Instrument.ChannelCreator(CryoconInputChannel, "D")

    loop_1 = Instrument.ChannelCreator(CryoconHeaterLoop1, 1)
    loop_2 = Instrument.ChannelCreator(CryoconHeaterLoop2, 2)
    loop_3 = Instrument.ChannelCreator(CryoconAnalogLoop, 3)
    loop_4 = Instrument.ChannelCreator(CryoconAnalogLoop, 4)

    def __init__(self, adapter, name="Cryocon Model 24C Temperature Controller", **kwargs):
        kwargs.setdefault("read_termination", "\n")
        kwargs.setdefault("write_termination", "\n")
        super().__init__(adapter, name, **kwargs)
