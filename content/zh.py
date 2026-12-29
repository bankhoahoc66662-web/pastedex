# Pastedex 网站的简体中文内容。结构与 content/en.py 完全一致。
# {花括号} 中的内容由 build.py 自动填写：{price}、{version}、{min_os}、{contact}、{link_...}。

T = {
    "dir": "zh",
    "html_lang": "zh-Hans",
    "hreflang": "zh-Hans",
    "label": "简体中文",
    "short": "中文",
    "og_locale": "zh_CN",
    "date_format": "{y}年{m}月{d}日",
    "months": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"],

    "ui": {
        "skip": "跳到正文",
        "menu": "菜单",
        "language": "语言",
        "home": "首页",
        "breadcrumbs": "导航路径",
        "on_this_page": "本页内容",
        "updated": "更新于",
        "related": "相关文章",
        "read": "阅读",
        "download_trial": "下载免费试用",
        "nav": {
            "features": "功能",
            "pricing": "价格",
            "help": "帮助",
            "guides": "技巧",
            "download": "下载",
            "faq": "常见问题",
        },
        "footer_columns": [
            ("产品", ["features", "pricing", "download", "changelog"]),
            ("资源", ["help", "guides", "faq", "releases"]),
            ("Pastedex", ["about", "privacy", "support"]),
        ],
        "footer_links": {
            "features": "功能",
            "pricing": "价格",
            "download": "下载",
            "changelog": "更新内容",
            "help": "帮助中心",
            "guides": "技巧",
            "faq": "常见问题",
            "releases": "所有版本",
            "about": "关于",
            "privacy": "隐私",
            "support": "联系支持",
        },
        "made_by": "Pastedex 由越南河内的独立开发者 Lâm Dũng 开发。",
        "rights": "保留所有权利。",
        "cta_band": {
            "title": "免费试用 Pastedex 14 天",
            "text": "无需账户，无需信用卡。下载后照常复制，看看能为你节省多少时间。",
            "price": "${price} · 一次买断",
        },
        "not_found": {
            "title": "找不到页面",
            "text": "你要找的页面不存在，或已被移动。",
            "home": "返回首页",
        },
    },

    "mock": {
        "search": "输入以搜索…",
        "items": [
            ("备忘录", "⌘1", "2 分钟前", "发布清单\n• 网站文案\n• 截图\n• 价格页面", False, False),
            ("Safari", "⌘2", "5 分钟前", "https://pastedex.com/zh/", False, False),
            ("预览", "⌘3", "1 小时前", "", True, False),
            ("邮件", "⌘R", "已置顶", "感谢你的来信！我会在 24 小时内回复。", False, True),
        ],
    },

    "pages": {
        "home": {
            "title": "Pastedex — Mac 剪贴板管理工具",
            "description": "Pastedex 会记住你在 Mac 上复制的一切。一秒内搜索、置顶并重新粘贴文本、链接和图片。私密、快速、轻巧。免费试用 14 天。",
            "eyebrow": "Mac 剪贴板管理工具",
            "h1": "复制过的一切，一键即达。",
            "lead": "Pastedex 记住你在 Mac 上复制的文本、链接和图片，让你一秒内找到并重新粘贴，双手无需离开键盘。",
            "price_button": "${price} · 一次买断",
            "meta": ["macOS {min_os} 或更高版本", "支持 Apple 芯片和 Intel", "免费试用 14 天，无需账户"],
            "features": {
                "title": "为你的工作方式而生",
                "lead": "快速、私密，在你需要之前绝不打扰。",
                "more": "查看全部功能",
                "items": [
                    ("keyboard", "瞬间打开", "在任何地方按 <kbd>⇧⌘C</kbd> 打开历史记录。输入几个字，按 <kbd>Return</kbd>，搞定。"),
                    ("search", "边输入边查找", "支持精确、模糊和正则表达式搜索，并高亮匹配内容。连截图里的文字也能搜到。"),
                    ("pin", "置顶重要内容", "把地址、常用片段和回复固定在最上方，每一项都有专属快捷键。"),
                    ("cards", "文本、链接、图片和文件", "每一项都显示来源应用和复制时间，一键即可查看完整预览。"),
                    ("lock", "从设计上保护隐私", "历史记录永远不会离开你的 Mac。无账户、无云端。"),
                    ("paste", "直接粘贴到输入处", "开启自动粘贴后，所选内容会直接进入你正在使用的应用，可保留或去除格式。"),
                ],
            },
            "how": {
                "title": "复制一次，随时找回。",
                "lead": "无需学习新东西。Pastedex 安静地待在菜单栏里工作。",
                "steps": [
                    ("照常复制", "在任何应用中按 <kbd>⌘C</kbd>。Pastedex 会自动保存每一项。"),
                    ("打开并搜索", "按 <kbd>⇧⌘C</kbd>，输入你要找的内容中的几个字。"),
                    ("立即使用", "按 <kbd>Return</kbd> 即可粘贴，或开启自动粘贴，让内容直接出现在你正在输入的位置。"),
                ],
            },
            "privacy": {
                "title": "你的剪贴板只属于你",
                "text": "密码、消息、客户资料：你复制的内容都是私人的。Pastedex 把它们全部保存在你的 Mac 上，从不发送到任何地方。",
                "more": "阅读隐私政策",
                "points": [
                    "只保存在本机：无账户、无同步、无云端",
                    "图片中的文字在本机识别，不经过任何服务器",
                    "跳过、隐藏或自动删除来自密码管理器的密码",
                    "排除任意应用，或一键暂停",
                ],
            },
            "pricing": {
                "title": "一个价格，全部功能。",
                "text": "免费试用 Pastedex 14 天。如果它值得留在你的 Mac 上，只需一次性支付 ${price}（约 ¥49）。无需订阅。",
                "more": "查看价格详情",
            },
            "faq_title": "常见问题",
            "faq_ids": ["trial", "privacy", "macs", "license-macs"],
            "faq_more": "更多问题与解答",
        },

        "features": {
            "title": "功能 — Pastedex Mac 剪贴板管理工具",
            "description": "即时搜索、置顶、图片文字识别、密码保护、自动粘贴、支持“快捷指令”：Pastedex 让你在 Mac 上复制粘贴更快的所有功能。",
            "eyebrow": "功能",
            "h1": "更好用的 Mac 剪贴板",
            "lead": "Pastedex 为你熟悉的复制粘贴加上可搜索的历史记录。以下是它的全部功能。",
            "groups": [
                {
                    "title": "一秒找到任何内容",
                    "lead": "历史记录始终只需一个快捷键，搜索速度跟得上你的输入。",
                    "items": [
                        ("keyboard", "随处打开", "按 <kbd>⇧⌘C</kbd> 或你自己设定的快捷键，在光标旁、菜单栏图标下方或屏幕中央打开 Pastedex。"),
                        ("search", "四种搜索方式", "精确、模糊、正则表达式或混合模式。匹配内容会高亮显示，一眼看出为何找到这一项。"),
                        ("scan", "搜索图片中的文字", "Pastedex 在你的 Mac 上识别所复制图片和截图中的文字，让你按图片内容搜索。"),
                        ("eye", "粘贴前先预览", "按 <kbd>⌃Space</kbd> 查看完整文本或图片、来源应用，以及复制过多少次。"),
                    ],
                },
                {
                    "title": "常用内容触手可及",
                    "lead": "置顶和快捷键让每天都要粘贴的内容变成一次按键。",
                    "items": [
                        ("pin", "带快捷键的置顶项", "把地址、模板和回复固定在顶部或底部。每个置顶项都有类似 <kbd>⌘R</kbd> 的快捷键，并可重命名或编辑内容。"),
                        ("hash", "数字键调用最近项", "Pastedex 打开时，最近 9 项始终对应 <kbd>⌘1</kbd> 到 <kbd>⌘9</kbd>。"),
                        ("sort", "按你的方式排序", "按最近复制、首次复制或复制次数排序，保留多少项由你决定，默认 200 项。"),
                        ("cards", "清晰易读的卡片", "每一项显示来源应用、复制时间和最多 5 行内容，十六进制颜色值还会显示色块。"),
                    ],
                },
                {
                    "title": "私密且由你掌控",
                    "lead": "由你决定 Pastedex 记住什么，任何内容都不会离开你的 Mac。",
                    "items": [
                        ("lock", "只保存在你的 Mac 上", "历史记录只存储在你的电脑上。无账户、无同步。"),
                        ("key", "谨慎处理密码", "1Password、Bitwarden 等标记为隐藏的密码，可以跳过、用圆点遮挡、不出现在搜索中，或在 15 分钟、1 小时、1 天、1 周后自动删除。"),
                        ("filter", "排除应用和规则", "让 Pastedex 忽略特定应用、特定类型的内容，或匹配某个正则表达式的文字。"),
                        ("pause", "一键暂停", "按住 <kbd>⌥</kbd> 点按菜单栏图标即可暂停，按住 <kbd>⌥⇧</kbd> 则只忽略下一次复制。也可以在退出时清空历史记录。"),
                    ],
                },
                {
                    "title": "与 Mac 浑然一体",
                    "lead": "轻巧、流畅，为融入 Mac 而打造。",
                    "items": [
                        ("paste", "直接粘贴到输入处", "选中一项，Pastedex 就把它粘贴到你正在使用的应用中，可保留或去除格式。"),
                        ("layers", "支持“快捷指令”", "在“快捷指令” App 中获取、选择、删除历史项，或清空全部历史记录。"),
                        ("globe", "40 多种语言", "Pastedex 提供 40 多种语言，包括简体中文、英文和越南文，并跟随 Mac 的系统语言。"),
                        ("refresh", "始终保持最新", "Pastedex 会自动检查新版本，一键即可安装。原生支持 Apple 芯片和 Intel 处理器。"),
                    ],
                },
            ],
        },

        "pricing": {
            "title": "价格 — Pastedex for Mac",
            "description": "Pastedex 售价 $6.99（约 ¥49），一次买断。全功能免费试用 14 天，之后购买一个许可证即可在你所有的 Mac 上使用。无需订阅。",
            "eyebrow": "价格",
            "h1": "简单、透明的价格",
            "lead": "全部功能免费试用 14 天。喜欢的话，一次付费，永久使用。",
            "plan": {
                "amount": "",  # empty: the price; the FREE wording puts "Free" here
                "once": "一次买断",
                "local": "约 ¥49",
                "includes": [
                    "全部功能，没有任何限制",
                    "一个许可证对应一台 Mac，更换 Mac 时随时可以转移",
                    "版本 1 免费更新",
                    "免费试用 14 天，无需账户",
                    "开发者直接提供邮件支持",
                ],
                "buy": "立即购买 — 即将推出",
                "note": "价格以美元计，人民币金额仅供参考。可能根据你所在地区加收税费。",
            },
            "compare": {
                "title": "试用版与完整版",
                "cols": ["试用版", "完整版"],
                "rows": [
                    ("全部功能", "有", "有"),
                    ("使用期限", "14 天", "无限期"),
                    ("历史记录和设置", "保留", "保留"),
                    ("更新", "有", "版本 1 免费"),
                    ("需要账户", "不需要", "不需要"),
                ],
            },
            "callout": "一次买断，无需订阅。每个许可证密钥用于一台 Mac。更换 Mac 时，先在旧 Mac 上移除密钥，再在新 Mac 上输入。首次输入密钥需要联网，之后 App 照常使用。",
            "faq_title": "价格相关问题",
            "faq_ids": ["trial", "subscription", "buy", "license-macs", "updates", "lost-key"],
        },

        "download": {
            "title": "下载 Pastedex for Mac — 免费试用 14 天",
            "description": "下载 Mac 剪贴板管理工具 Pastedex。免费试用 14 天，无需账户。在 macOS 14 或更高版本上一分钟内完成安装。",
            "h1": "下载 Pastedex",
            "lead": "免费试用 14 天。无需账户、邮箱或信用卡。",
            "thanks": "谢谢！Pastedex 即将开始下载。",
            "retry": "没有开始下载？点按这里。",
            "button": "下载 Mac 版",
            "version": "版本 {version} · {date} · macOS {min_os} 或更高版本",
            "whats_new": "更新内容",
            "steps_title": "一分钟内完成安装",
            "steps": [
                ("打开文件", "在“下载”文件夹中连按 <b>Pastedex.dmg</b>。"),
                ("拖到“应用程序”", "在打开的窗口中，把 <b>Pastedex</b> 拖到 <b>Applications</b> 文件夹。"),
                ("打开 Pastedex", "从“应用程序”文件夹打开。首次打开时，macOS 会请你确认一次，方法见下文。"),
                ("复制并粘贴", "照常复制，然后按 <kbd>⇧⌘C</kbd> 找回任何内容。"),
            ],
            "first_launch": {
                "title": "首次打开 Pastedex",
                "text": "Pastedex 尚未经过 Apple 公证，因此首次打开时 macOS 会显示警告。只需操作一次：",
                "steps": [
                    "打开 Pastedex。当 macOS 提示无法验证该应用时，点按<b>完成</b>。",
                    "打开<b>系统设置</b>，选择<b>隐私与安全性</b>。",
                    "向下滚动，在关于 Pastedex 的提示旁点按<b>仍要打开</b>，然后输入你的 Mac 密码。",
                    "Pastedex 打开并显示一个简短的欢迎窗口。",
                ],
                "why": "对于所有未经 Apple 公证的应用，macOS 都会显示这一警告。确认一次后，Pastedex 就会像其他应用一样正常打开。",
            },
            "requirements_title": "系统要求",
            "requirements": [
                "macOS {min_os} Sonoma 或更高版本",
                "搭载 Apple 芯片或 Intel 处理器的 Mac",
                "可离线使用，仅在更新和输入许可证密钥时需要联网",
            ],
            "other": "需要旧版本？",
            "all_versions": "在 GitHub 上查看所有版本",
            "guide": "阅读入门指南",
        },

        "faq": {
            "title": "Pastedex 常见问题",
            "description": "关于 Pastedex 的解答：免费试用、许可证、隐私、密码、辅助功能权限、更新和卸载。",
            "eyebrow": "常见问题",
            "h1": "问题与解答",
            "lead": "大家最常问的 Pastedex 问题，都在这里。",
            "contact": "没找到答案？请发送邮件至 {contact}，开发者会亲自回复你。",
            "all": [
                ("what", "Pastedex 是什么？",
                 "Pastedex 是一款 Mac 剪贴板管理工具。它保存你复制过的文本、链接、图片和文件的历史记录，方便你之后查找并重新粘贴。"),
                ("macs", "Pastedex 支持哪些 Mac？",
                 "所有运行 macOS {min_os} 或更高版本的 Mac，无论搭载 Apple 芯片（M1 及更新）还是 Intel 处理器。"),
                ("languages", "Pastedex 支持哪些语言？",
                 "应用提供 40 多种语言，包括简体中文，并跟随 Mac 的系统语言。本网站提供简体中文、英文和越南文。"),
                ("shortcuts", "Pastedex 能和“快捷指令”一起用吗？",
                 "可以。Pastedex 提供获取、选择、删除历史项以及清空历史记录的操作，你可以把它们加入自己的快捷指令。"),
                ("trial", "14 天试用结束后会怎样？",
                 "试用结束后，Pastedex 会要求输入许可证密钥。你的历史记录和设置都会保留，输入密钥后一切照旧。"),
                ("subscription", "Pastedex 需要订阅吗？",
                 "不需要。一次付费，许可证永久归你所有。版本 1 的所有更新均免费。"),
                ("buy", "如何购买 Pastedex？",
                 "在线支付即将推出。在此期间，你可以先免费试用；如果想立即购买许可证，请发送邮件至 {contact}。"),
                ("license-macs", "一个许可证密钥可以在几台 Mac 上使用？",
                 "一台 Mac。更换 Mac 时，先在旧 Mac 上点按<b>移除许可证</b>（偏好设置 → 通用），再在新 Mac 上输入密钥。如果旧 Mac 坏了来不及移除，请发邮件至 {contact}，我们会为你释放密钥。"),
                ("updates", "更新需要付费吗？",
                 "不需要，版本 1 的所有更新均免费。Pastedex 会自动检查新版本，你只需点按安装。"),
                ("lost-key", "许可证密钥丢了怎么办？",
                 "请发送邮件至 {contact}，并附上购买时使用的姓名或邮箱，我们会重新发送密钥给你。"),
                ("privacy", "Pastedex 会把我的剪贴板内容发送出去吗？",
                 "不会。历史记录只保存在你的 Mac 上。Pastedex 只在检查更新、询问当前是否免费、匿名统计正在使用的 Mac 数量（可在偏好设置中关闭），以及确认许可证密钥（如果你有）时联网。任何请求都不包含你复制过的内容。"),
                ("passwords", "我复制的密码怎么处理？",
                 "密码管理器会把你复制的密码标记为隐藏。Pastedex 可以完全跳过它们、用圆点遮挡、不让它们出现在搜索中，或在你选定的时间后自动删除。"),
                ("accessibility", "为什么 Pastedex 需要辅助功能权限？",
                 "macOS 要求所有代你按键的应用都获得这项权限。Pastedex 只用它把你选中的内容粘贴到当前应用中。不授权的话，Pastedex 仍会复制该项，你用 <kbd>⌘V</kbd> 自己粘贴即可。"),
                ("open-anyway", "为什么首次打开时 macOS 要求确认？",
                 "Pastedex 尚未经过 Apple 公证，因此 macOS 要求你在“系统设置 → 隐私与安全性 → 仍要打开”中确认一次。<a href=\"{link_download}#first-launch\">查看操作方法</a>。"),
                ("paste-not-working", "自动粘贴不起作用，该检查什么？",
                 "确认已在“系统设置 → 隐私与安全性 → 辅助功能”中开启 Pastedex。如果已开启但仍无效，用 – 按钮移除后再重新添加。<a href=\"{link_help_auto_paste}\">查看详细步骤</a>。"),
                ("shortcut", "按快捷键没有打开 Pastedex。",
                 "可能有其他应用使用了相同的快捷键。点按菜单栏中的 Pastedex 图标，进入“偏好设置 → 通用”，在“打开”一栏设置其他快捷键。"),
                ("update", "如何更新 Pastedex？",
                 "Pastedex 会自动检查新版本。要立即检查，请进入“偏好设置 → 通用”并点按“检查更新”。"),
                ("uninstall", "如何卸载 Pastedex？",
                 "从菜单栏图标退出 Pastedex，然后把它从“应用程序”文件夹拖到废纸篓。<a href=\"{link_help_troubleshooting}#uninstall\">如何彻底删除</a>。"),
            ],
            "groups": [
                ("一般问题", ["what", "macs", "languages", "shortcuts"]),
                ("购买与许可证", ["trial", "subscription", "buy", "license-macs", "updates", "lost-key"]),
                ("隐私与安全", ["privacy", "passwords", "accessibility", "open-anyway"]),
                ("故障排除", ["paste-not-working", "shortcut", "update", "uninstall"]),
            ],
        },

        "changelog": {
            "title": "Pastedex 更新内容 — 更新日志",
            "description": "Pastedex 的所有版本及每个版本的变化，最新版本在前。",
            "eyebrow": "更新日志",
            "h1": "更新内容",
            "lead": "Pastedex 的所有版本及其变化，最新版本在前。有新版本时，Pastedex 会通知你。",
            "latest": "最新",
            "all": "在 GitHub 上下载旧版本",
            "notes": {
                "1.1.14": [
                    "修复了在只安装了输入法（例如越南语 Telex）的 Mac 上<b>不显示 ⌘1、⌘2…</b> 和置顶项字母的问题。",
                ],
                "1.1.13": [
                    "新增<b>匿名统计正在使用的 Mac 数量</b>，帮助作者了解 App 是否有用。每天最多发送一次，只包含一个随机编号、Pastedex 版本和 macOS 版本。可在<b>偏好设置 → 通用</b>中关闭。",
                    "修复了 39 种语言中部分文字显示错误的问题，例如偏好设置中的声音和许可证部分。",
                ],
                "1.1.12": [
                    "Pastedex 现在<b>免费</b>：无需许可证密钥，也没有使用时间限制。",
                ],
                "1.1.11": [
                    "每个条目的复制时间在第一分钟内更精确：<b>现在</b>，然后是<b>10秒前</b>、<b>20秒前</b>……一分钟之后仍显示“5 分钟前”“2 小时前”“昨天”。",
                ],
                "1.1.10": [
                    "修复每个条目上的复制时间一直显示<b>现在</b>的问题。现在标签会随时间更新（“5 分钟前”“2 小时前”“昨天”），每次打开面板时也会刷新。",
                ],
                "1.1.9": [
                    "许可证密钥现在<b>绑定你的 Mac</b>：每个密钥只能用于允许的 Mac 数量（默认 1 台）。首次输入密钥需要联网，之后 App 仍可离线使用。",
                    "支持<b>带有效期</b>的许可证密钥，用于测试。<b>设置 → 通用</b>会显示剩余天数。更换 Mac：在旧 Mac 上点按<b>移除许可证</b>，再在新 Mac 上输入密钥。",
                ],
                "1.1.8": [
                    "图片条目新增按钮：<b>粘贴图片中的文字</b>。截取带文字的屏幕后，可把文字作为文本粘贴（支持带声调的越南语）。",
                    "当 Pastedex 缺少自动粘贴所需的辅助功能权限时，现在会弹出对话框说明，附带直接打开设置的按钮和修复步骤，而不再无声地不粘贴。",
                ],
                "1.1.7": [
                    "新增声音：可在<b>设置 → 通用 → 声音</b>中分别开启拷贝声和粘贴声，选择音效、试听并调节音量。",
                ],
                "1.1.6": [
                    "带格式的条目（粗体、列表、字号等）新增<b>以纯文本粘贴</b>按钮，只粘贴文字，不带格式。",
                ],
                "1.1.5": [
                    "窗口左上角显示彩色的 Pastedex 标志。",
                    "拷贝条目之间的间距稍稍加大，更容易区分。",
                ],
                "1.1.4": [
                    "Pastedex 现在使用自己的代码签名。如果更新后自动粘贴不再工作，请打开<b>系统设置 → 隐私与安全性 → 辅助功能</b>，用<b>–</b>移除 Pastedex，再用<b>+</b>重新添加（<a href=\"{link_help_auto_paste}\">查看步骤</a>）。",
                    "你的历史记录、设置和许可证密钥保持不变。",
                ],
                "1.1.3": [
                    "在 Pastedex 中直接反馈：点按窗口底部的<b>反馈…</b>，即可报告问题、建议功能或提问。",
                    "窗口底部的按钮排成一行，名称不再被截断。",
                    "“官网”和“购买”链接会以你的语言打开。",
                ],
                "1.1.2": [
                    "全新安装方式：打开 <b>Pastedex.dmg</b>，把 Pastedex 拖到“应用程序”文件夹。",
                    "首次打开时的欢迎窗口，介绍快捷键，并可开启自动粘贴和登录时打开。",
                    "如果直接从下载的文件运行，Pastedex 会提示你将它移到“应用程序”文件夹。",
                ],
                "1.1.1": [
                    "“关于”窗口现在会显示开发者信息，并提供“支持”按钮。",
                ],
                "1.1.0": [
                    "Pastedex 首个版本：剪贴板历史记录，支持即时搜索、置顶、应用图标和 14 天免费试用。",
                ],
            },
        },

        "help": {
            "title": "Pastedex 帮助中心",
            "description": "Pastedex 安装与使用指南：入门、快捷键、自动粘贴、许可证密钥和故障排除。",
            "eyebrow": "帮助中心",
            "h1": "需要什么帮助？",
            "lead": "简明实用的指南，帮你安装、使用 Pastedex 并解决问题。",
            "faq": "常见问题的快速解答。",
            "changelog": "每个版本的变化。",
            "support": "发送邮件给开发者。",
        },

        "guides": {
            "title": "技巧 — 在 Mac 上更聪明地复制粘贴",
            "description": "实用的 Mac 剪贴板技巧：如何查看剪贴板历史、值得掌握的复制粘贴快捷键等。",
            "eyebrow": "技巧",
            "h1": "在 Mac 上更聪明地复制粘贴",
            "lead": "实用的 Mac 剪贴板技巧，无论你是否使用 Pastedex。",
        },
    },
}

# 免费模式（build.py 中的 FREE_MODE）：网站不提价格，也不提发售。以后考虑发售时，把 build.py 里的
# FREE_MODE 改为 False，并重写这些内容。
FREE = {
    "ui": {
        "download_trial": "免费下载",
        "nav": {"pricing": "免费"},
        "footer_links": {"pricing": "免费"},
        "cta_band": {
            "title": "免费使用 Pastedex",
            "text": "无需账户，无需信用卡。下载、像往常一样复制，看着你的历史记录自动充实。",
            "price": "免费，无需账户",
        },
    },
    "pages": {
        "home": {
            "description": "Pastedex 会记住你在 Mac 上复制的一切。一秒内搜索、置顶并重新粘贴文本、链接和图片。私密、快速、轻巧。免费。",
            "price_button": "完全免费",
            "meta": ["macOS {min_os} 或更高版本", "支持 Apple 芯片和 Intel", "无需账户或信用卡"],
            "pricing": {
                "title": "免费，功能齐全",
                "text": "Pastedex 免费且功能齐全，无需账户，也无需许可证密钥。欢迎使用并告诉我们哪里可以改进，让它越来越好。",
                "more": "了解详情",
            },
        },
        "pricing": {
            "title": "免费 — Pastedex for Mac",
            "description": "Pastedex 免费：全部功能，无需账户，没有时间限制。",
            "eyebrow": "免费",
            "h1": "Pastedex 免费",
            "lead": "全部功能，无需账户，没有时间限制。",
            "plan": {
                "amount": "免费",
                "once": "",
                "local": "",
                "includes": [
                    "全部功能，没有阉割",
                    "无需许可证密钥，无需账户",
                    "免费更新",
                    "作者通过邮件直接提供支持",
                ],
                "buy": "",
                "note": "",
            },
            "compare": {"title": "", "cols": ["", ""], "rows": []},
            "callout": "发现问题或有想法？请发邮件至 {contact}。作者会阅读每一封邮件，Pastedex 也因此越来越好。",
            "faq_title": "常见问题",
            "faq_ids": ["trial", "subscription", "buy", "updates"],
        },
        "download": {
            "title": "下载 Pastedex for Mac — 免费",
            "description": "下载 Mac 剪贴板管理工具 Pastedex。免费，无需账户。在 macOS 14 或更高版本上一分钟内完成安装。",
            "lead": "免费。无需账户、邮箱或信用卡。",
        },
        "faq": {
            "groups": [("免费与许可证", g[1]) if i == 1 else g for i, g in enumerate(T["pages"]["faq"]["groups"])],
        },
    },
    "faq": {
        "trial": ("Pastedex 免费吗？",
                  "免费。Pastedex 功能齐全，无需账户、无需许可证密钥，也没有时间限制。"),
        "subscription": ("Pastedex 需要订阅吗？",
                         "不需要。Pastedex 免费，没有订阅。"),
        "buy": ("需要购买 Pastedex 吗？",
                "不需要，Pastedex 免费。下载后即可使用。"),
        "updates": ("更新需要付费吗？",
                    "不需要。Pastedex 会自动检查新版本，你只需点按安装。"),
    },
}
