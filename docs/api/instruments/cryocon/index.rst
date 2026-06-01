.. module:: pymeasure.instruments.cryocon

########
Cryo-con
########

This section contains specific documentation on the Cryo-con instruments that are implemented. If you are interested in an instrument not included, please consider :doc:`adding the instrument </dev/adding_instruments/index>`.

.. toctree::
   :maxdepth: 2

   cryocon_24c

.. _CryoconChannels:

Cryocon Channel Classes
-----------------------

Cryo-con instruments are channel-based and make use of the :ref:`Channel Interface <channels>`. For temperature monitoring and control loops, the following common :class:`Channel Classes <pymeasure.instruments.Channel>` are utilized:

.. autoclass:: pymeasure.instruments.cryocon.cryocon_base.CryoconInputChannel
    :members:
    :show-inheritance:

.. autoclass:: pymeasure.instruments.cryocon.cryocon_base.CryoconLoopChannel
    :members:
    :show-inheritance:

.. autoclass:: pymeasure.instruments.cryocon.cryocon_base.CryoconHeaterLoop1
    :members:
    :show-inheritance:

.. autoclass:: pymeasure.instruments.cryocon.cryocon_base.CryoconHeaterLoop2
    :members:
    :show-inheritance:

.. autoclass:: pymeasure.instruments.cryocon.cryocon_base.CryoconAnalogLoop
    :members:
    :show-inheritance:
