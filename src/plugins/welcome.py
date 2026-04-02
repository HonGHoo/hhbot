"""入群欢迎插件 - 新成员加入时自动发送欢迎消息"""

from nonebot import on_notice
from nonebot.adapters.onebot.v11 import GroupIncreaseNoticeEvent, Bot

welcome = on_notice(priority=5, block=False)


@welcome.handle()
async def handle_welcome(bot: Bot, event: GroupIncreaseNoticeEvent):
    if event.user_id == int(bot.self_id):
        # Bot 自己入群，不发欢迎
        return

    await bot.send(
        event=event,
        message=f"欢迎 [CQ:at,qq={event.user_id}] 加入本群！\n发送 /help 查看可用命令~",
    )
