"""违禁词过滤插件 - 群管理员可添加/删除违禁词，自动撤回含违禁词的消息"""

from nonebot import on_command, on_message
from nonebot.adapters.onebot.v11 import (
    Bot,
    GroupMessageEvent,
    Message,
)
from nonebot.params import CommandArg

from src.utils.db import get_db
from src.utils.helpers import is_group_admin

# ========== 违禁词管理命令 ==========

add_ban = on_command("添加违禁词", priority=5, block=True)
del_ban = on_command("删除违禁词", priority=5, block=True)
list_ban = on_command("违禁词列表", priority=5, block=True)


@add_ban.handle()
async def handle_add(event: GroupMessageEvent, args: Message = CommandArg()):
    if not is_group_admin(event):
        await add_ban.finish("仅管理员可操作")

    word = args.extract_plain_text().strip()
    if not word:
        await add_ban.finish("用法: /添加违禁词 <词语>")

    db = get_db()
    try:
        db.execute(
            "INSERT INTO ban_words (group_id, word, added_by) VALUES (?, ?, ?)",
            (event.group_id, word, event.user_id),
        )
        db.commit()
        await add_ban.finish(f"已添加违禁词: {word}")
    except Exception:
        await add_ban.finish(f"违禁词 [{word}] 已存在")


@del_ban.handle()
async def handle_del(event: GroupMessageEvent, args: Message = CommandArg()):
    if not is_group_admin(event):
        await del_ban.finish("仅管理员可操作")

    word = args.extract_plain_text().strip()
    if not word:
        await del_ban.finish("用法: /删除违禁词 <词语>")

    db = get_db()
    cursor = db.execute(
        "DELETE FROM ban_words WHERE group_id = ? AND word = ?",
        (event.group_id, word),
    )
    db.commit()
    if cursor.rowcount > 0:
        await del_ban.finish(f"已删除违禁词: {word}")
    else:
        await del_ban.finish(f"未找到违禁词: {word}")


@list_ban.handle()
async def handle_list(event: GroupMessageEvent):
    db = get_db()
    rows = db.execute(
        "SELECT word FROM ban_words WHERE group_id = ?", (event.group_id,)
    ).fetchall()

    if not rows:
        await list_ban.finish("当前群暂无违禁词")

    words = "、".join(row["word"] for row in rows)
    await list_ban.finish(f"违禁词列表: {words}")


# ========== 消息过滤 (高优先级) ==========

word_filter = on_message(priority=1, block=False)


@word_filter.handle()
async def handle_filter(bot: Bot, event: GroupMessageEvent):
    text = event.get_plaintext()
    if not text:
        return

    db = get_db()
    rows = db.execute(
        "SELECT word FROM ban_words WHERE group_id = ?", (event.group_id,)
    ).fetchall()

    for row in rows:
        if row["word"] in text:
            try:
                await bot.delete_msg(message_id=event.message_id)
                await bot.send(
                    event=event,
                    message=f"[CQ:at,qq={event.user_id}] 消息包含违禁词，已撤回",
                )
            except Exception:
                pass  # Bot 可能没有撤回权限
            return
