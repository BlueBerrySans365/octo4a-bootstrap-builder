import glob
import logging

import octoprint.plugin
from octoprint.util.version import is_octoprint_compatible

_logger = logging.getLogger(__name__)

# Bind-mounted into the proot chroot by BootstrapRepository.kt
# ("-b .../serialpipe:/dev/ttyOcto4a"). Doesn't match OctoPrint's
# regex_serial_devices, so it must be contributed via this hook.
OCTO4A_SERIAL_PORT_PATTERN = "/dev/ttyOcto4a*"


class Octo4aSerialPortPlugin(octoprint.plugin.Plugin):
    def get_additional_port_names(self, *args, **kwargs):
        try:
            return glob.glob(OCTO4A_SERIAL_PORT_PATTERN)
        except Exception:
            _logger.exception("Error while looking for octo4a's virtual serial port")
            return []


__plugin_name__ = "octo4a serial port fix"
__plugin_pythoncompat__ = ">=3.0,<4"
__plugin_implementation__ = Octo4aSerialPortPlugin()
__plugin_hooks__ = {
    "octoprint.comm.transport.serial.additional_port_names": __plugin_implementation__.get_additional_port_names
}


def __plugin_check__():
    return is_octoprint_compatible(">=1.8.0")
