# -*- coding: utf-8 -*-
"""Backend entry adapter for the embedded Chaquopy runtime (DZ GUILD BOT).

The Android bridge (android_bridge.py) imports the module ``main`` and awaits
``main()`` when it is a coroutine function, so this adapter exposes an async
``main()`` that delegates to the DZ backend's entry point.

The actual backend lives in ``app.py``, which defines ``async def main()`` in
its own module namespace. Importing it as a module does NOT auto-start the
backend; the CLI is only driven by awaiting ``main()``.

Loading detail handled here: ``app.py`` uses ``asyncio`` at module level
(e.g. ``_global_match_lock = asyncio.Lock()``). Seeding ``asyncio`` into
``builtins`` keeps the name resolvable even if this adapter is loaded through
an unusual globals dict; ``app.py`` also imports ``asyncio`` directly now.

``run_selftest()`` is invoked by DependencyInstaller (setup step 8/10) and
verifies every engine module imports cleanly (protobuf runtime version
included) without starting any bot session.
"""

import asyncio
import builtins

builtins.asyncio = asyncio  # defensive: backend uses asyncio at module level

import app  # noqa: E402  (exposes async main() in module 'app')


async def main():
    """Run the interactive DZ backend CLI until stopped or cancelled."""
    # Defense-in-depth: cancel any guest-generation worker threads orphaned by
    # a previous backend session in this same Python runtime, so a fresh
    # session can never inherit a half-finished generation from the old one.
    # (The bridge already cancels on stop; this covers crash/replacement paths.)
    try:
        import guest_generator as _gg

        _signalled = _gg.request_generation_cancel("new backend session")
        if _signalled:
            print(f"[SYS] Cancelled {_signalled} orphan guest-generation worker(s) from the previous session.")
    except Exception:
        pass
    await app.main()


def run_selftest():
    """Import-check the full backend module graph; return 0 on success."""
    import br_engine  # noqa: F401  (UDP engine module)
    import guest_generator  # noqa: F401
    import message_ids  # noqa: F401
    import DZFF_pb2  # noqa: F401
    import DZTeam_pb2  # noqa: F401
    import StartMatch_pb2  # noqa: F401
    import infoClan_pb2  # noqa: F401
    import reqClan_pb2  # noqa: F401
    import thunderFF_pb2  # noqa: F401

    print("[selftest] DZ backend modules imported OK (engine + protobuf maps)")
    return 0
