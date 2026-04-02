"""复读插件 - 回显用户消息，用于测试连通性"""

from nonebot import on_command
from nonebot.adapters.onebot.v11 import MessageEvent
from nonebot.params import CommandArg
from nonebot.adapters.onebot.v11 import Message

echo = on_command("echo", aliases={"复读"}, priority=10, block=True)


@echo.handle()
async def handle_echo(event: MessageEvent, args: Message = CommandArg()):
    text = args.extract_plain_text().strip()
    if text:
        await echo.finish(text)
    else:
        await echo.finish("用法: /echo <内容>")
