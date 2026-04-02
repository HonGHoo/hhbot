"""管理插件 - 禁言、踢人等群管理功能 (需要 Bot 为管理员)"""

from nonebot import on_command
from nonebot.adapters.onebot.v11 import Bot, GroupMessageEvent, Message, MessageSegment
from nonebot.params import CommandArg

from src.utils.helpers import is_group_admin

mute = on_command("禁言", aliases={"mute"}, priority=5, block=True)
unmute = on_command("解禁", aliases={"unmute"}, priority=5, block=True)
kick = on_command("踢出", aliases={"kick"}, priority=5, block=True)


def _extract_target_qq(args: Message) -> int | None:
    """从命令参数中提取目标 QQ 号 (支持 @somebody 或直接输入 QQ 号)"""
    for seg in args:
        if seg.type == "at":
            return int(seg.data["qq"])
    text = args.extract_plain_text().strip().split()
    if text:
        try:
            return int(text[0])
        except ValueError:
            return None
    return None


@mute.handle()
async def handle_mute(bot: Bot, event: GroupMessageEvent, args: Message = CommandArg()):
    if not is_group_admin(event):
        await mute.finish("仅管理员可操作")

    target = _extract_target_qq(args)
    if not target:
        await mute.finish("用法: /禁言 @某人 [时长(分钟)]\n或: /禁言 QQ号 [时长]")

    # 解析时长, 默认 10 分钟
    text_parts = args.extract_plain_text().strip().split()
    duration = 10
    for part in text_parts:
        try:
            duration = int(part)
            if duration != target:  # 不是 QQ 号的那个数字
                break
            duration = 10
        except ValueError:
            continue

    duration = max(1, min(duration, 43200))  # 1分钟 ~ 30天

    try:
        await bot.set_group_ban(
            group_id=event.group_id,
            user_id=target,
            duration=duration * 60,
        )
        await mute.finish(f"已禁言 {target}，时长 {duration} 分钟")
    except Exception as e:
        await mute.finish(f"禁言失败: {e}")


@unmute.handle()
async def handle_unmute(bot: Bot, event: GroupMessageEvent, args: Message = CommandArg()):
    if not is_group_admin(event):
        await unmute.finish("仅管理员可操作")

    target = _extract_target_qq(args)
    if not target:
        await unmute.finish("用法: /解禁 @某人")

    try:
        await bot.set_group_ban(
            group_id=event.group_id,
            user_id=target,
            duration=0,
        )
        await unmute.finish(f"已解除 {target} 的禁言")
    except Exception as e:
        await unmute.finish(f"解禁失败: {e}")


@kick.handle()
async def handle_kick(bot: Bot, event: GroupMessageEvent, args: Message = CommandArg()):
    if not is_group_admin(event):
        await kick.finish("仅管理员可操作")

    target = _extract_target_qq(args)
    if not target:
        await kick.finish("用法: /踢出 @某人")

    try:
        await bot.set_group_kick(
            group_id=event.group_id,
            user_id=target,
            reject_add_request=False,
        )
        await kick.finish(f"已将 {target} 移出群聊")
    except Exception as e:
        await kick.finish(f"踢出失败: {e}")
