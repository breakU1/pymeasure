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

import logging
from time import sleep, time

import numpy as np

from pymeasure.instruments import Channel, Instrument
from pymeasure.instruments.validators import strict_discrete_set, strict_range

log = logging.getLogger(__name__)
log.addHandler(logging.NullHandler())


class CryoconInputChannel(Channel):
    """Temperature input channel on a Cryo-con temperature controller.

    Reads the temperature in the configured units, the raw sensor reading,
    alarms, and statistical quantities.
    """

    temperature = Channel.measurement(
        "INPUT? {ch}", """Measure the temperature on the channel in current units (float)."""
    )

    unit = Channel.control(
        "INPUT {ch}:UNITs?",
        "INPUT {ch}:UNITs %s",
        """Control the display temperature unit (str, options: K, C, F, S).""",
        validator=strict_discrete_set,
        values=["K", "C", "F", "S"],
    )

    sensor_reading = Channel.measurement(
        "INPUT {ch}:SENPr?", """Measure the primitive sensor reading in Volts or Ohms (float)."""
    )

    sensor_type = Channel.control(
        "INPUT {ch}:SENsorix?",
        "INPUT {ch}:SENsorix %d",
        """Control the sensor type index (int from 0 to 68).""",
        validator=strict_range,
        values=[0, 68],
    )

    name = Channel.control(
        "INPUT {ch}:NAMe?",
        'INPUT {ch}:NAMe "%s"',
        """Control the input channel name (str).""",
        preprocess_reply=lambda v: v.replace('"', "").strip(),
    )

    alarm = Channel.measurement(
        "INPUT {ch}:ALARm?", """Measure the alarm status of the input channel (str)."""
    )

    min_temperature = Channel.measurement(
        "INPUT {ch}:MINimum?",
        """Measure the minimum temperature occurred since statistics reset (float).""",
    )

    max_temperature = Channel.measurement(
        "INPUT {ch}:MAXimum?",
        """Measure the maximum temperature occurred since statistics reset (float).""",
    )

    variance = Channel.measurement(
        "INPUT {ch}:VARiance?",
        """Measure the temperature variance occurred since statistics reset (float).""",
    )

    slope = Channel.measurement(
        "INPUT {ch}:SLOpe?",
        """Measure the best-fit slope of temperature history in units/minute (float).""",
    )

    offset = Channel.measurement(
        "INPUT {ch}:OFFSet?",
        """Measure the best-fit offset of temperature history in current units (float).""",
    )

    def wait_for_temperature(
        self, target, accuracy=0.1, interval=1, timeout=360, should_stop=lambda: False
    ):
        """Block the program until the temperature reaches the target within the accuracy (%).

        :param target: Target temperature in current display units.
        :param accuracy: An acceptable percentage deviation between the target and temperature.
        :param interval: Interval time in seconds between queries.
        :param timeout: A timeout in seconds after which an exception is raised.
        :param should_stop: A function that returns True if waiting should stop.
        """
        abs_tolerance = target * (accuracy / 100)
        target_reached = False
        t = time()
        while not target_reached:
            reading = self.temperature
            target_reached = np.allclose(reading, target, atol=abs_tolerance)
            sleep(interval)
            if (time() - t) > timeout:
                raise TimeoutError(
                    f"Timeout occurred after waiting {timeout} seconds for "
                    f"the temperature to reach {target}."
                )
            if should_stop():
                return


class CryoconLoopChannel(Channel):
    """Base control loop output channel on a Cryo-con temperature controller.

    Provides properties to control setpoint, PID constants, manual output,
    ramp rate, and read output power, voltage, and current.
    """

    source = Channel.control(
        "LOOP {ch}:SOURce?",
        "LOOP {ch}:SOURce %s",
        """Control the controlling input source channel (str, options: A, B, C, D).""",
        validator=strict_discrete_set,
        values=["A", "B", "C", "D"],
    )

    setpoint = Channel.control(
        "LOOP {ch}:SETPt?",
        "LOOP {ch}:SETPt %g",
        """Control the loop setpoint temperature in current units (float).""",
    )

    control_mode = Channel.control(
        "LOOP {ch}:TYPe?",
        "LOOP {ch}:TYPe %s",
        """Control the control mode of the loop (str, options: OFF, PID, MAN,
        TABLE, RAMPP, RAMPT).""",
        validator=strict_discrete_set,
        values=["OFF", "PID", "MAN", "TABLE", "RAMPP", "RAMPT"],
    )

    p = Channel.control(
        "LOOP {ch}:PGAin?",
        "LOOP {ch}:PGAin %g",
        """Control the proportional gain term P (float, 0 to 1000).""",
        validator=strict_range,
        values=[0, 1000],
    )

    i = Channel.control(
        "LOOP {ch}:IGAin?",
        "LOOP {ch}:IGAin %g",
        """Control the integral gain term I in seconds (float, 0 to 10000).""",
        validator=strict_range,
        values=[0, 10000],
    )

    d = Channel.control(
        "LOOP {ch}:DGAin?",
        "LOOP {ch}:DGAin %g",
        """Control the derivative gain term D in inverse seconds (float, 0 to 1000).""",
        validator=strict_range,
        values=[0, 1000],
    )

    manual_output = Channel.control(
        "LOOP {ch}:PMAnual?",
        "LOOP {ch}:PMAnual %g",
        """Control the manual heater output percentage (float, 0 to 100).""",
        validator=strict_range,
        values=[0, 100],
    )

    output_power = Channel.measurement(
        "LOOP {ch}:OUTPwr?", """Measure the output power as a percentage of full scale (float)."""
    )

    voltage = Channel.measurement(
        "LOOP {ch}:VSENse?", """Measure the loop output voltage in Volts (float)."""
    )

    current = Channel.measurement(
        "LOOP {ch}:ISENse?", """Measure the loop output current in Amps (float)."""
    )

    ramp_rate = Channel.control(
        "LOOP {ch}:RATe?",
        "LOOP {ch}:RATe %g",
        """Control the temperature ramp rate in units/minute (float, 0 to 100).""",
        validator=strict_range,
        values=[0, 100],
    )

    ramp_in_progress = Channel.measurement(
        "LOOP {ch}:RAMP?",
        """Measure whether a temperature ramp is active (bool).""",
        values={True: "ON", False: "OFF"},
        map_values=True,
    )


class CryoconHeaterLoop1(CryoconLoopChannel):
    """Loop 1 heater control channel on a Cryo-con temperature controller.

    Adds Loop 1-specific output range and load resistance properties.
    """

    range = Channel.control(
        "LOOP 1:RANGe?",
        "LOOP 1:RANGe %s",
        """Control the output range of Loop 1 (str, options: HI, MID, LOW).""",
        validator=strict_discrete_set,
        values=["HI", "MID", "LOW"],
    )

    load_resistance = Channel.control(
        "LOOP 1:LOAD?",
        "LOOP 1:LOAD %d",
        """Control the heater load resistance for Loop 1 in Ohms (int, 25 or 50).""",
        validator=strict_discrete_set,
        values=[25, 50],
    )


class CryoconHeaterLoop2(CryoconLoopChannel):
    """Loop 2 heater control channel on a Cryo-con temperature controller.

    Adds Loop 2-specific output range property.
    """

    range = Channel.control(
        "LOOP 2:RANGe?",
        "LOOP 2:RANGe %s",
        """Control the output range of Loop 2 (str, options: HI, LOW).""",
        validator=strict_discrete_set,
        values=["HI", "LOW"],
    )


class CryoconAnalogLoop(CryoconLoopChannel):
    """Loop 3 or 4 analog voltage control channel on a Cryo-con temperature controller.

    Adds loop-specific voltage output range property.
    """

    range = Channel.control(
        "LOOP {ch}:RANGe?",
        "LOOP {ch}:RANGe %s",
        """Control the voltage output range (str, options: 5V, 10V).""",
        validator=strict_discrete_set,
        values=["5V", "10V"],
    )


class CryoconBase(Instrument):
    """Base class for Cryo-con Temperature Controllers.

    All models share the same SCPI command language. Subclasses should define the
    specific input and loop channels.
    """

    control_enabled = Instrument.control(
        "control?",
        "%s",
        """Control whether the control loops are engaged (True) or disengaged (False).""",
        validator=strict_discrete_set,
        values=[True, False],
        set_process=lambda v: "control" if v else "stop",
        get_process=lambda v: v == "ON",
    )

    display_filter_tc = Instrument.control(
        "SYSTem:DISTc?",
        "SYSTem:DISTc %g",
        """Control the display filter time constant in seconds (float, options:
        0.5, 1, 2, 4, 8, 16, 32, 64).""",
        validator=strict_discrete_set,
        values=[0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0],
    )

    def beep(self, seconds=1):
        """Assert the audible alarm for the specified number of seconds."""
        self.write(f"SYSTem:BEEP {seconds}")

    def save_to_flash(self):
        """Save the current instrument configuration to flash memory."""
        self.write("SYSTem:NVSave")
