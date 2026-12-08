"""The LOM side channel now lives in its own repository, lom-bridge (shared with mindstream).

This name stays so every script that imports `thelmic.live_channel` keeps working: it IS `lom_bridge.channel`
(the same module object, so its constants, classes and `is_enabled` are one and the same).
Install: `pip install -e ../lom-bridge`. The remote script and its deploy script are in lom-bridge too.
"""

import sys

from lom_bridge import channel as _channel

sys.modules[__name__] = _channel
