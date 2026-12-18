# -*- coding: utf-8 -*-
"""Backend entry adapter for the embedded Chaquopy runtime (DZ GUILD BOT).

The Android bridge (android_bridge.py) imports the module ``main`` and awaits
``main()`` when it is a coroutine function, so this adapter exposes an async
``main()`` that delegates to the JXE backend's entry point.

The actual backend lives in the PYCRYPT-shielded launcher ``app.py``, which
self-decrypts on import (its integrity check reads its own file, so it must
stay byte-identical to the bundled asset) and defines ``async def main()``
inside its own module namespace. Importing it as a module does NOT auto-start
the backend: the shielded code keeps the standard
``if __name__ == "__main__": asyncio.run(main())`` guard, which is False in
module context.

Loading detail handled here: the shielded CLI references ``asyncio`` at module
level (e.g. ``_global_match_lock = asyncio.Lock()``) without importing it, and
the shield's cleanup strips non-essential names from its exec globals before
running the decrypted payload. Seeding ``asyncio`` into ``builtins`` makes the
name resolvable regardless of which globals dict the payload executes in.

``run_selftest()`` is invoked by DependencyInstaller (setup step 8/10) and
verifies every engine module imports cleanly (protobuf runtime version
included) without starting any bot session.
"""

import asyncio
import builtins

builtins.asyncio = asyncio  # shielded CLI uses asyncio at module level without importing it

import app  # noqa: E402  (shield decrypts; exposes async main() in module 'app')


async def main():
    """Run the interactive JXE backend CLI until stopped or cancelled."""
    await app.main()


def run_selftest():
    """Import-check the full backend module graph; return 0 on success."""
    import br_engine  # noqa: F401  (shield decrypts the UDP engine module)
    import guest_generator  # noqa: F401
    import message_ids  # noqa: F401
    import JXEFF_pb2  # noqa: F401
    import JXETeam_pb2  # noqa: F401
    import StartMatch_pb2  # noqa: F401
    import infoClan_pb2  # noqa: F401
    import reqClan_pb2  # noqa: F401
    import thunderFF_pb2  # noqa: F401

    print("[selftest] JXE backend modules imported OK (engine + protobuf maps)")
    return 0
