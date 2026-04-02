"""趣味功能插件 - 骰子、硬币、抽签、随机选择"""

import random

from nonebot import on_command
from nonebot.adapters.onebot.v11 import MessageEvent, Message
from nonebot.params import CommandArg

# ========== 掷骰子 ==========

dice = on_command("dice", aliases={"骰子", "roll"}, priority=10, block=True)


@dice.handle()
async def handle_dice(args: Message = CommandArg()):
    text = args.extract_plain_text().strip()

    # 解析 NdM 格式, 默认 1d6
    n, m = 1, 6
    if text:
        if "d" in text.lower():
            parts = text.lower().split("d", 1)
            try:
                n = int(parts[0]) if parts[0] else 1
                m = int(parts[1]) if parts[1] else 6
            except ValueError:
                await dice.finish("格式错误，用法: /dice [N]d[M]  例: /dice 2d20")
        else:
            try:
                m = int(text)
            except ValueError:
                await dice.finish("格式错误，用法: /dice [N]d[M]  例: /dice 2d20")

    n = max(1, min(n, 100))
    m = max(1, min(m, 10000))

    results = [random.randint(1, m) for _ in range(n)]
    total = sum(results)

    if n == 1:
        await dice.finish(f"🎲 掷出了 {total} 点 (d{m})")
    else:
        detail = " + ".join(str(r) for r in results)
        await dice.finish(f"🎲 {n}d{m} = {detail} = {total}")


# ========== 抛硬币 ==========

coin = on_command("coin", aliases={"硬币", "抛硬币"}, priority=10, block=True)


@coin.handle()
async def handle_coin():
    result = random.choice(["正面", "反面"])
    await coin.finish(f"🪙 {result}！")


# ========== 抽签 ==========

FORTUNE_LIST = [
    ("大吉", "万事如意，心想事成！"),
    ("中吉", "运势不错，继续保持！"),
    ("小吉", "平稳顺利，小有收获。"),
    ("吉", "普普通通，平平淡淡。"),
    ("末吉", "虽有波折，终会转好。"),
    ("凶", "小心行事，注意安全。"),
    ("大凶", "今日宜静不宜动，多加小心。"),
]

fortune = on_command("抽签", aliases={"fortune", "运势"}, priority=10, block=True)


@fortune.handle()
async def handle_fortune(event: MessageEvent):
    # 用日期+用户ID做种子, 每人每天结果固定
    from datetime import date

    seed = hash((date.today().isoformat(), event.user_id))
    rng = random.Random(seed)
    luck, desc = rng.choice(FORTUNE_LIST)
    await fortune.finish(f"🔮 今日运势: 【{luck}】\n{desc}")


# ========== 随机选择 ==========

choose = on_command("choose", aliases={"选择", "帮我选"}, priority=10, block=True)


@choose.handle()
async def handle_choose(args: Message = CommandArg()):
    text = args.extract_plain_text().strip()
    if not text:
        await choose.finish("用法: /choose 选项1 选项2 选项3 ...")

    # 支持空格、逗号、顿号分隔
    for sep in ["，", "、", ","]:
        text = text.replace(sep, " ")
    options = [o.strip() for o in text.split() if o.strip()]

    if len(options) < 2:
        await choose.finish("至少提供两个选项")

    pick = random.choice(options)
    await choose.finish(f"🎯 我选择: {pick}")
