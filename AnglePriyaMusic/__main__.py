import asyncio
import importlib

from pyrogram import idle
from pytgcalls.exceptions import NoActiveGroupCall

import config
from AnglePriyaMusic import LOGGER, nand, userbot
from AnglePriyaMusic.core.call import AnglePriya
from AnglePriyaMusic.misc import sudo
from AnglePriyaMusic.plugins import ALL_MODULES
from AnglePriyaMusic.utils.database import get_banned_users, get_gbanned
from config import BANNED_USERS


async def init():
    if (
        not config.STRING1
        and not config.STRING2
        and not config.STRING3
        and not config.STRING4
        and not config.STRING5
    ):
        LOGGER(__name__).error("Assistant client variables not defined, exiting...")
        exit()
    await sudo()
    try:
        users = await get_gbanned()
        for user_id in users:
            BANNED_USERS.add(user_id)
        users = await get_banned_users()
        for user_id in users:
            BANNED_USERS.add(user_id)
    except:
        pass
    await nand.start()
    for all_module in ALL_MODULES:
        importlib.import_module("AnglePriyaMusic.plugins" + all_module)
    LOGGER("AnglePriyaMusic.plugins").info("Successfully Imported Modules...")
    await userbot.start()
    await AnglePriya.start()
    try:
        await AnglePriya.stream_call("https://te.legra.ph/file/29f784eb49d230ab62e9e.mp4")
    except NoActiveGroupCall:
        LOGGER("AnglePriyaMusic").error(
            "Please turn on the videochat of your log group\channel.\n\nStopping Bot..."
        )
        exit()
    except:
        pass
    await AnglePriya.decorators()
    LOGGER("AnglePriyaMusic").info(
    "\x41\x6e\x67\x6c\x65\x20\x50\x72\x69\x79\x61\x20\x4d\x75\x73\x69\x63\x20\x42\x6f\x74\x20\x53\x74\x61\x72\x74\x65\x64\x20\x53\x75\x63\x63\x65\x73\x73\x66\x75\x6c\x6c\x79\x2e\n\n\x44\x6f\x6e\x27\x74\x20\x66\x6f\x72\x67\x65\x74\x20\x74\x6f\x20\x76\x69\x73\x69\x74\x20\x40\x41\x6e\x67\x6c\x65\x50\x72\x69\x79\x61\x42\x6f\x74\x73"
)
    await idle()
    await nand.stop()
    await userbot.stop()
    LOGGER("AnglePriyaMusic").info("Stopping AnglePriyaMusic Music Bot...")


if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(init())
