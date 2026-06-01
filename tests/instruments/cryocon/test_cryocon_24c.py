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

from pymeasure.test import expected_protocol
from pymeasure.instruments.cryocon import Cryocon24C


def test_init():
    with expected_protocol(
        Cryocon24C,
        [],
    ):
        pass


def test_input_properties():
    with expected_protocol(
        Cryocon24C,
        [
            (b"INPUT? A", b"34.56"),
            (b"INPUT B:UNITs?", b"K"),
            (b"INPUT B:UNITs C", None),
            (b"INPUT C:SENPr?", b"0.12345"),
            (b"INPUT D:SENsorix?", b"4"),
            (b"INPUT D:SENsorix 20", None),
            (b"INPUT A:NAMe?", b'"Sample Holder"'),
            (b"INPUT A:NAMe \"New Name\"", None),
            (b"INPUT B:ALARm?", b"LO"),
            (b"INPUT B:MINimum?", b"25.1"),
            (b"INPUT B:MAXimum?", b"295.4"),
            (b"INPUT B:VARiance?", b"0.02"),
            (b"INPUT B:SLOpe?", b"0.05"),
            (b"INPUT B:OFFSet?", b"-0.01"),
        ],
    ) as instr:
        assert instr.input_A.temperature == 34.56
        assert instr.input_B.unit == "K"
        instr.input_B.unit = "C"
        assert instr.input_C.sensor_reading == 0.12345
        assert instr.input_D.sensor_type == 4
        instr.input_D.sensor_type = 20
        assert instr.input_A.name == "Sample Holder"
        instr.input_A.name = "New Name"
        assert instr.input_B.alarm == "LO"
        assert instr.input_B.min_temperature == 25.1
        assert instr.input_B.max_temperature == 295.4
        assert instr.input_B.variance == 0.02
        assert instr.input_B.slope == 0.05
        assert instr.input_B.offset == -0.01


def test_loop_properties():
    with expected_protocol(
        Cryocon24C,
        [
            (b"LOOP 1:SOURce?", b"A"),
            (b"LOOP 1:SOURce B", None),
            (b"LOOP 1:SETPt?", b"50"),
            (b"LOOP 1:SETPt 77.5", None),
            (b"LOOP 1:TYPe?", b"PID"),
            (b"LOOP 1:TYPe MAN", None),
            (b"LOOP 1:PGAin?", b"5"),
            (b"LOOP 1:PGAin 10.5", None),
            (b"LOOP 1:IGAin?", b"60"),
            (b"LOOP 1:IGAin 120", None),
            (b"LOOP 1:DGAin?", b"7.5"),
            (b"LOOP 1:DGAin 0", None),
            (b"LOOP 1:PMAnual?", b"25"),
            (b"LOOP 1:PMAnual 50", None),
            (b"LOOP 1:OUTPwr?", b"12.3"),
            (b"LOOP 1:VSENse?", b"5.6"),
            (b"LOOP 1:ISENse?", b"0.22"),
            (b"LOOP 1:RATe?", b"1.2"),
            (b"LOOP 1:RATe 2.5", None),
            (b"LOOP 1:RAMP?", b"ON"),
        ],
    ) as instr:
        assert instr.loop_1.source == "A"
        instr.loop_1.source = "B"
        assert instr.loop_1.setpoint == 50.0
        instr.loop_1.setpoint = 77.5
        assert instr.loop_1.control_mode == "PID"
        instr.loop_1.control_mode = "MAN"
        assert instr.loop_1.p == 5.0
        instr.loop_1.p = 10.5
        assert instr.loop_1.i == 60.0
        instr.loop_1.i = 120.0
        assert instr.loop_1.d == 7.5
        instr.loop_1.d = 0.0
        assert instr.loop_1.manual_output == 25.0
        instr.loop_1.manual_output = 50.0
        assert instr.loop_1.output_power == 12.3
        assert instr.loop_1.voltage == 5.6
        assert instr.loop_1.current == 0.22
        assert instr.loop_1.ramp_rate == 1.2
        instr.loop_1.ramp_rate = 2.5
        assert instr.loop_1.ramp_in_progress is True


def test_specific_loop_properties():
    with expected_protocol(
        Cryocon24C,
        [
            (b"LOOP 1:RANGe?", b"MID"),
            (b"LOOP 1:RANGe HI", None),
            (b"LOOP 1:LOAD?", b"50"),
            (b"LOOP 1:LOAD 25", None),
            (b"LOOP 2:RANGe?", b"LOW"),
            (b"LOOP 2:RANGe HI", None),
            (b"LOOP 3:RANGe?", b"5V"),
            (b"LOOP 3:RANGe 10V", None),
        ],
    ) as instr:
        assert instr.loop_1.range == "MID"
        instr.loop_1.range = "HI"
        assert instr.loop_1.load_resistance == 50
        instr.loop_1.load_resistance = 25
        assert instr.loop_2.range == "LOW"
        instr.loop_2.range = "HI"
        assert instr.loop_3.range == "5V"
        instr.loop_3.range = "10V"


def test_system_properties():
    with expected_protocol(
        Cryocon24C,
        [
            (b"control?", b"ON"),
            (b"stop", None),
            (b"SYSTem:DISTc?", b"4"),
            (b"SYSTem:DISTc 16", None),
            (b"SYSTem:BEEP 2", None),
            (b"SYSTem:NVSave", None),
        ],
    ) as instr:
        assert instr.control_enabled is True
        instr.control_enabled = False
        assert instr.display_filter_tc == 4.0
        instr.display_filter_tc = 16.0
        instr.beep(2)
        instr.save_to_flash()
        
