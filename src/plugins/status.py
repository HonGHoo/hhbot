"""状态插件 - 显示 Bot 运行状态"""

import time
from datetime import datetime

from nonebot import on_command, get_driver
from nonebot.adapters.onebot.v11 import MessageEvent

_start_time: float = 0.0


@get_driver().on_startup
async def _record_start_time():
    global _start_time
    _start_time = time.time()


status = on_command("status", aliases={"状态"}, priority=5, block=True)
ping = on_command("ping", priority=5, block=True)


@status.handle()
async def handle_status(event: MessageEvent):
    uptime_seconds = int(time.time() - _start_time)
    hours, remainder = divmod(uptime_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    msg = (
        f"【hhbot 状态】\n"
        f"当前时间: {now}\n"
        f"运行时长: {hours}h {minutes}m {seconds}s"
    )
    await status.finish(msg)


@ping.handle()
async def handle_ping(event: MessageEvent):
    await ping.finish("pong!")
