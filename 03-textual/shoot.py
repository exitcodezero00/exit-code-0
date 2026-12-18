"""Run an app headless, press keys, and save a real SVG screenshot of its screen."""
import asyncio
import sys
from importlib import import_module

from textual.app import App


async def shoot(name, module, *keys):
    found = vars(import_module(module)).values()
    apps = [c for c in found if isinstance(c, type) and issubclass(c, App) and c is not App]
    app = apps[0]()
    async with app.run_test(size=(100, 30)) as pilot:
        await pilot.press(*keys)
        await pilot.pause(0.5)
        app.save_screenshot(f"{name}.svg")
    print(f"saved {name}.svg")


asyncio.run(shoot(*sys.argv[1:]))
