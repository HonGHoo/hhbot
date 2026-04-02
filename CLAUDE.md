# hhbot - QQ Bot 项目

## 项目概述

hhbot 是一个基于 NoneBot2 框架的 QQ 机器人，通过 OneBot v11 协议与 QQ 通信。

## 技术栈

| 层级 | 技术 | 说明 |
|------|------|------|
| QQ 协议端 | NapCatQQ | 基于 NTQQ 的 OneBot v11 实现，负责与 QQ 服务器通信 |
| Bot 框架 | NoneBot2 | Python 异步机器人框架，处理事件分发与插件管理 |
| 协议适配 | nonebot-adapter-onebot | OneBot v11/v12 协议适配器 |
| 通信方式 | WebSocket (反向) | NapCatQQ 主动连接 NoneBot2 |
| 语言 | Python 3.10+ | 使用 async/await 异步编程 |
| 包管理 | pip + pyproject.toml | 标准 Python 项目管理 |
| 数据存储 | SQLite (按需) | 轻量级本地存储 |

## 架构概览

```
┌─────────────────┐     WebSocket (反向)     ┌──────────────────┐
│   NapCatQQ      │ ◄──────────────────────► │    NoneBot2      │
│  (QQ 协议端)     │    OneBot v11 协议       │   (Bot 框架)      │
│                 │                          │                  │
│  - 登录 QQ      │                          │  - 事件处理       │
│  - 收发消息      │                          │  - 插件管理       │
│  - 群管理        │                          │  - 权限控制       │
└─────────────────┘                          └──────┬───────────┘
                                                    │
                                             ┌──────▼───────────┐
                                             │     Plugins      │
                                             │                  │
                                             │  echo     - 复读   │
                                             │  help     - 帮助   │
                                             │  status   - 状态   │
                                             │  fun      - 趣味   │
                                             │  note     - 笔记   │
                                             │  welcome  - 欢迎   │
                                             │  ban_word - 过滤   │
                                             │  admin    - 管理   │
                                             └──────────────────┘
```

## 项目结构

```
hhbot/
├── CLAUDE.md              # 项目文档 (本文件)
├── pyproject.toml         # Python 项目配置 & 依赖
├── bot.py                 # NoneBot2 入口文件
├── .env                   # 开发环境配置
├── .env.prod              # 生产环境配置
├── .gitignore             # Git 忽略规则
├── src/
│   ├── __init__.py
│   ├── utils/             # 工具模块
│   │   ├── __init__.py
│   │   ├── db.py          # SQLite 数据库管理
│   │   └── helpers.py     # 通用工具函数
│   └── plugins/           # 插件目录
│       ├── __init__.py
│       ├── echo.py        # 复读插件
│       ├── help.py        # 帮助菜单
│       ├── status.py      # Bot 状态
│       ├── fun.py         # 趣味功能 (骰子/硬币/抽签/选择)
│       ├── note.py        # 群笔记
│       ├── welcome.py     # 入群欢迎
│       ├── ban_word.py    # 违禁词过滤
│       └── admin.py       # 群管理 (禁言/踢人)
├── data/                  # 运行时数据 (SQLite 数据库)
├── logs/                  # 日志文件
└── tests/                 # 测试
    └── __init__.py
```

## 部署流程

### 1. 安装依赖

```bash
pip install nonebot2 nonebot-adapter-onebot
```

### 2. 配置 NapCatQQ

- 下载 NapCatQQ: https://github.com/NapNeko/NapCatQQ
- 配置反向 WebSocket 连接地址: `ws://127.0.0.1:8080/onebot/v11/ws`
- 登录 QQ 账号

### 3. 启动 Bot

```bash
python bot.py
```

## 开发规范

### 插件开发

每个插件是 `src/plugins/` 下的一个 `.py` 文件或子包，NoneBot2 自动加载。

```python
from nonebot import on_command
from nonebot.adapters.onebot.v11 import MessageEvent

cmd = on_command("示例")

@cmd.handle()
async def handle(event: MessageEvent):
    await cmd.finish("这是示例回复")
```

### 命名约定

- 插件文件: 小写下划线 (`my_plugin.py`)
- 命令名: 中文或英文均可，视场景决定
- 配置项: 大写下划线 (`SUPERUSERS`, `COMMAND_START`)

### 配置说明

- `.env` 中定义 `ENVIRONMENT=dev` 以选择环境
- `.env.prod` / `.env.dev` 中定义具体配置
- 敏感信息（QQ号、token）只在 `.env*` 中，不提交到 Git

## 关键配置项

| 配置项 | 说明 | 示例值 |
|--------|------|--------|
| `DRIVER` | 驱动器 | `~fastapi+~websockets` |
| `HOST` | 监听地址 | `127.0.0.1` |
| `PORT` | 监听端口 | `8080` |
| `SUPERUSERS` | 超级用户 QQ 号 | `["123456"]` |
| `COMMAND_START` | 命令前缀 | `["/", "!"]` |
| `COMMAND_SEP` | 命令分隔符 | `["."]` |
