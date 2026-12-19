import logging
import os

import octoprint.plugin
from octoprint.util.version import is_octoprint_compatible

_logger = logging.getLogger(__name__)

# Bind-mounted into the proot chroot by BootstrapRepository.kt
# ("-b .../serialpipe:/dev/ttyOcto4a"). Doesn't match OctoPrint's
# regex_serial_devices, so it must be contributed via this hook.
#
# This is a direct path check rather than a glob -- this proot/Android
# environment allows opening a known path under /dev but not listing /dev's
# contents (PermissionError on readdir), and glob.glob() silently swallows
# that PermissionError internally and returns [] rather than raising it,
# which made this hook contribute nothing with no visible error anywhere.
OCTO4A_SERIAL_PORT = "/dev/ttyOcto4a"


class Octo4aSerialPortPlugin(octoprint.plugin.Plugin):
    def get_additional_port_names(self, *args, **kwargs):
        try:
            return [OCTO4A_SERIAL_PORT] if os.path.exists(OCTO4A_SERIAL_PORT) else []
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
