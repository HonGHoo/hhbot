"""帮助插件 - 显示可用命令列表"""

from nonebot import on_command
from nonebot.adapters.onebot.v11 import MessageEvent

help_cmd = on_command("help", aliases={"帮助", "菜单"}, priority=1, block=True)

HELP_TEXT = """【hhbot 帮助菜单】

📌 基础
/help       - 显示本帮助
/echo       - 复读消息
/status     - 查看 Bot 状态
/ping       - 测试连通性

🎲 趣味
/dice [NdM] - 掷骰子 (默认1d6)
/coin       - 抛硬币
/抽签       - 今日运势
/choose     - 随机选择

📝 笔记
/记录       - 添加群笔记
/笔记列表    - 查看群笔记
/删除笔记    - 删除自己的笔记

🔧 管理 (仅管理员)
/禁言       - 禁言成员
/解禁       - 解除禁言
/踢出       - 踢出成员
/添加违禁词  - 添加违禁词
/删除违禁词  - 删除违禁词
/违禁词列表  - 查看违禁词""".strip()


@help_cmd.handle()
async def handle_help(event: MessageEvent):
    await help_cmd.finish(HELP_TEXT)
