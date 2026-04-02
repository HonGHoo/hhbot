"""通用工具函数"""

from nonebot.adapters.onebot.v11 import GroupMessageEvent


def is_group_admin(event: GroupMessageEvent) -> bool:
    """判断消息发送者是否为群管理员或群主"""
    return event.sender.role in ("admin", "owner")


def format_user(user_id: int, card: str = "", nickname: str = "") -> str:
    """格式化用户显示名"""
    name = card or nickname or str(user_id)
    return f"{name}({user_id})"
