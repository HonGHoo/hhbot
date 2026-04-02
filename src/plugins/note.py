"""群笔记插件 - 在群内记录和查看笔记"""

from nonebot import on_command
from nonebot.adapters.onebot.v11 import GroupMessageEvent, Message
from nonebot.params import CommandArg

from src.utils.db import get_db

add_note = on_command("记录", aliases={"note"}, priority=10, block=True)
list_notes = on_command("笔记列表", aliases={"notes"}, priority=10, block=True)
del_note = on_command("删除笔记", priority=10, block=True)


@add_note.handle()
async def handle_add(event: GroupMessageEvent, args: Message = CommandArg()):
    content = args.extract_plain_text().strip()
    if not content:
        await add_note.finish("用法: /记录 <内容>")

    db = get_db()
    db.execute(
        "INSERT INTO notes (group_id, user_id, content) VALUES (?, ?, ?)",
        (event.group_id, event.user_id, content),
    )
    db.commit()
    await add_note.finish("已记录 ✓")


@list_notes.handle()
async def handle_list(event: GroupMessageEvent):
    db = get_db()
    rows = db.execute(
        "SELECT id, content, created_at FROM notes WHERE group_id = ? ORDER BY id DESC LIMIT 10",
        (event.group_id,),
    ).fetchall()

    if not rows:
        await list_notes.finish("暂无笔记")

    lines = ["【群笔记 (最近10条)】"]
    for row in rows:
        lines.append(f"#{row['id']} {row['content']}")
    await list_notes.finish("\n".join(lines))


@del_note.handle()
async def handle_del(event: GroupMessageEvent, args: Message = CommandArg()):
    text = args.extract_plain_text().strip()
    if not text:
        await del_note.finish("用法: /删除笔记 <编号>")

    try:
        note_id = int(text)
    except ValueError:
        await del_note.finish("请输入笔记编号 (数字)")

    db = get_db()
    cursor = db.execute(
        "DELETE FROM notes WHERE id = ? AND group_id = ? AND user_id = ?",
        (note_id, event.group_id, event.user_id),
    )
    db.commit()

    if cursor.rowcount > 0:
        await del_note.finish(f"已删除笔记 #{note_id}")
    else:
        await del_note.finish("未找到该笔记 (只能删除自己的笔记)")
