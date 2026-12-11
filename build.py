#!/usr/bin/env python3
"""Builds the Pastedex website (static HTML for GitHub Pages).

Edit the text in LANGS below, then run:  python3 build.py
To add a language, copy one block in LANGS, translate it and give it a new "dir".
"""
import html
import json
import os

SITE = "https://bankhoahoc66662-web.github.io/pastedex/"  # change to https://pastedex.com/ once the domain points here
DOWNLOAD = "https://github.com/bankhoahoc66662-web/pastedex/releases/latest/download/Pastedex.dmg"
PRICE_USD = "6.99"
YEAR = "2026"
OWNER = "Lâm Dũng"
SUPPORT_EMAIL = "sjeudung@gmail.com"

ICONS = {
    "keyboard": '<rect x="2.5" y="6" width="19" height="12" rx="2.5"/><path d="M6.5 10h.01M10 10h.01M13.5 10h.01M17 10h.01M7.5 14h9"/>',
    "pin": '<path d="M9 3h6l-1 6 3 3H7l3-3-1-6zM12 12v9"/>',
    "cards": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="9" cy="10" r="1.8"/><path d="M21 16l-5-5-9 9"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "paste": '<rect x="6" y="4" width="12" height="17" rx="2.5"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "pinfill": '<path d="M9 3h6l-1 6 3 3H7l3-3-1-6zM12 12v9"/>',
}


def icon(name, cls=""):
    attrs = f' class="{cls}"' if cls else ""
    return (f'<svg{attrs} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


LANGS = [
    {
        "dir": "", "code": "en", "hreflang": "en", "label": "English", "og_locale": "en_US",
        "title": "Pastedex — Clipboard Manager for Mac",
        "description": "Pastedex keeps everything you copy on your Mac. Search, pin and paste any text, link or image in a second. Try it free for 14 days.",
        "nav": {"features": "Features", "pricing": "Pricing", "faq": "FAQ", "download": "Download"},
        "eyebrow": "Clipboard manager for Mac",
        "h1": "Everything you copy, one keystroke away.",
        "lead": "Pastedex remembers the text, links and images you copy on your Mac, so you can find and paste them again in a second.",
        "cta_download": "Download free trial",
        "cta_price": "$6.99 · one-time",
        "meta": "macOS 14 or later · Apple silicon & Intel · 14 days free, no account needed",
        "mock": {
            "search": "Type to search…",
            "items": [
                ("Notes", "⌘1", "2 min ago", "Launch checklist\n• Website copy\n• Screenshots\n• Pricing page", False, False),
                ("Browser", "⌘2", "5 min ago", "https://pastedex.com/download", False, False),
                ("Design", "⌘3", "1 hour ago", "", True, False),
                ("Mail", "", "Pinned", "Thanks for reaching out! I'll get back to you within 24 hours.", False, True),
            ],
        },
        "features_title": "Made for the way you work",
        "features_lead": "Fast, private and out of your way until you need it.",
        "features": [
            ("keyboard", "Opens instantly", "Press <kbd>⇧⌘C</kbd> anywhere to open your history. Type to search, press <kbd>Enter</kbd> to paste."),
            ("pin", "Pin what matters", "Keep addresses, snippets and replies at the top and paste them with <kbd>⌘1</kbd>–<kbd>⌘9</kbd>."),
            ("cards", "Text, links and images", "Each item is a clear card showing the app it came from, when you copied it and up to five lines of content."),
            ("lock", "Private by design", "Your history stays on your Mac. No account, no cloud, no tracking. Passwords from password managers can be masked or skipped."),
            ("paste", "Pastes where you type", "Turn on auto-paste and the item goes straight into the app you are typing in."),
            ("globe", "Speaks your language", "Available in more than 40 languages, including English, Vietnamese and Chinese."),
        ],
        "steps_title": "Up and running in a minute",
        "steps": [
            ("Download", "Download <b>Pastedex.dmg</b> and open it."),
            ("Install", "In the window that opens, drag <b>Pastedex</b> onto the <b>Applications</b> folder."),
            ("Open", "Open Pastedex. The first time, go to <b>System Settings → Privacy &amp; Security</b> and click <b>Open Anyway</b>."),
            ("Copy &amp; paste", "Copy as usual. Press <kbd>⇧⌘C</kbd> to bring anything back."),
        ],
        "pricing_title": "Simple pricing",
        "pricing_lead": "Try everything free for 14 days. Pay once if you love it.",
        "price_name": "Pastedex",
        "price_amount": "$6.99",
        "price_local": "",
        "price_once": "one-time payment",
        "price_points": ["Every feature included", "Use it on all your own Macs", "Free updates for version 1", "14-day free trial, no account needed"],
        "buy": "Buy now — coming soon",
        "try": "Download free trial",
        "price_note": "Prices in US dollars. Local taxes may apply.",
        "faq_title": "Questions & answers",
        "faq": [
            ("What happens after the free trial?", "Pastedex keeps your history, but you need a license key to open it. Enter the key in Settings → General and everything is back."),
            ("Does Pastedex send my clipboard anywhere?", "No. Your history is stored only on your Mac. Pastedex only goes online to check for updates."),
            ("Which Macs are supported?", "Any Mac with macOS 14 Sonoma or later, with Apple silicon or Intel."),
            ("Why does macOS ask me to confirm the first launch?", "Pastedex is not yet notarized by Apple, so macOS asks you to confirm once in System Settings → Privacy & Security → Open Anyway."),
            ("Can I use one license on several Macs?", "Yes, on all the Macs you use yourself."),
        ],
        "footer_rights": "All rights reserved.",
        "made_by": "Pastedex is made by Lâm Dũng, an independent developer in Hanoi, Vietnam.",
        "support": "Support",
        "privacy": "Privacy",
        "privacy_doc": {
            "title": "Privacy Policy",
            "updated": "Last updated: December 11, 2026",
            "sections": [
                ("Your clipboard stays on your Mac", "Pastedex stores your clipboard history only on your Mac. It never uploads, shares or sells what you copy."),
                ("What goes online", "Pastedex connects to the internet only to check for and download updates. That request contains the app version and your macOS version, like any other app update check."),
                ("No account, no tracking", "Pastedex has no account and no analytics. This website does not use cookies or trackers."),
                ("License keys", "If you buy Pastedex, your license key contains the name it was issued to. The key is checked on your Mac and is not sent anywhere."),
                ("Contact", "Questions about privacy? Email us at " + SUPPORT_EMAIL + "."),
            ],
        },
    },
    {
        "dir": "vi", "code": "vi", "hreflang": "vi", "label": "Tiếng Việt", "og_locale": "vi_VN",
        "title": "Pastedex — Trình quản lý bảng nhớ tạm cho Mac",
        "description": "Pastedex lưu lại mọi thứ bạn sao chép trên Mac. Tìm, ghim và dán lại chữ, đường link hay hình ảnh chỉ trong một giây. Dùng thử miễn phí 14 ngày.",
        "nav": {"features": "Tính năng", "pricing": "Giá", "faq": "Hỏi đáp", "download": "Tải về"},
        "eyebrow": "Quản lý bảng nhớ tạm cho Mac",
        "h1": "Mọi thứ bạn đã sao chép, chỉ cách một phím bấm.",
        "lead": "Pastedex ghi nhớ chữ, đường link và hình ảnh bạn sao chép trên Mac, để bạn tìm và dán lại chỉ trong một giây.",
        "cta_download": "Tải bản dùng thử",
        "cta_price": "$6.99 · trả một lần",
        "meta": "macOS 14 trở lên · Chip Apple và Intel · Dùng thử 14 ngày, không cần tài khoản",
        "mock": {
            "search": "Gõ để tìm…",
            "items": [
                ("Ghi chú", "⌘1", "2 phút trước", "Việc cần làm khi ra mắt\n• Nội dung trang web\n• Ảnh chụp màn hình\n• Trang bảng giá", False, False),
                ("Trình duyệt", "⌘2", "5 phút trước", "https://pastedex.com/download", False, False),
                ("Thiết kế", "⌘3", "1 giờ trước", "", True, False),
                ("Thư", "", "Đã ghim", "Cảm ơn anh/chị đã liên hệ! Em sẽ phản hồi trong vòng 24 giờ.", False, True),
            ],
        },
        "features_title": "Làm việc nhanh hơn mỗi ngày",
        "features_lead": "Nhanh, riêng tư và không làm phiền cho tới khi bạn cần.",
        "features": [
            ("keyboard", "Mở ngay lập tức", "Nhấn <kbd>⇧⌘C</kbd> ở bất cứ đâu để mở lịch sử. Gõ để tìm, nhấn <kbd>Enter</kbd> để dán."),
            ("pin", "Ghim những thứ quan trọng", "Giữ địa chỉ, đoạn văn mẫu, câu trả lời hay dùng ở trên cùng và dán nhanh bằng <kbd>⌘1</kbd>–<kbd>⌘9</kbd>."),
            ("cards", "Chữ, link và hình ảnh", "Mỗi mục là một thẻ rõ ràng: biểu tượng ứng dụng nguồn, thời gian sao chép và tối đa 5 dòng nội dung."),
            ("lock", "Riêng tư tuyệt đối", "Lịch sử chỉ nằm trên máy Mac của bạn. Không tài khoản, không đám mây, không theo dõi. Mật khẩu từ trình quản lý mật khẩu có thể được che hoặc bỏ qua."),
            ("paste", "Dán thẳng vào chỗ đang gõ", "Bật tự động dán, nội dung sẽ đi thẳng vào ứng dụng bạn đang gõ."),
            ("globe", "Nói ngôn ngữ của bạn", "Có hơn 40 ngôn ngữ, gồm tiếng Việt, tiếng Anh và tiếng Trung."),
        ],
        "steps_title": "Cài đặt trong một phút",
        "steps": [
            ("Tải về", "Tải file <b>Pastedex.dmg</b> và bấm đúp để mở."),
            ("Cài đặt", "Trong cửa sổ hiện ra, kéo <b>Pastedex</b> thả vào thư mục <b>Applications</b>."),
            ("Mở app", "Mở Pastedex. Lần đầu, vào <b>Cài đặt hệ thống → Quyền riêng tư &amp; Bảo mật</b> và bấm <b>Vẫn mở</b>."),
            ("Sao chép &amp; dán", "Sao chép như bình thường. Nhấn <kbd>⇧⌘C</kbd> để lấy lại bất cứ thứ gì."),
        ],
        "pricing_title": "Giá đơn giản",
        "pricing_lead": "Dùng thử đầy đủ tính năng 14 ngày. Thích thì mua một lần, dùng mãi.",
        "price_name": "Pastedex",
        "price_amount": "$6.99",
        "price_local": "≈ 179.000₫",
        "price_once": "trả một lần",
        "price_points": ["Đầy đủ mọi tính năng", "Dùng trên tất cả máy Mac của bạn", "Cập nhật miễn phí cho phiên bản 1", "Dùng thử 14 ngày, không cần tài khoản"],
        "buy": "Mua ngay — sắp mở bán",
        "try": "Tải bản dùng thử",
        "price_note": "Giá tính bằng đô la Mỹ, số tiền Việt Nam đồng chỉ để tham khảo. Có thể cộng thêm thuế tuỳ nơi.",
        "faq_title": "Hỏi & đáp",
        "faq": [
            ("Hết 14 ngày dùng thử thì sao?", "Pastedex vẫn giữ lịch sử của bạn, nhưng cần mã bản quyền để mở. Nhập mã trong Thiết lập → Cài đặt chung là dùng lại được ngay."),
            ("Pastedex có gửi nội dung clipboard đi đâu không?", "Không. Lịch sử chỉ lưu trên máy Mac của bạn. Pastedex chỉ kết nối mạng để kiểm tra bản cập nhật."),
            ("Máy Mac nào dùng được?", "Mọi máy Mac chạy macOS 14 Sonoma trở lên, chip Apple hoặc Intel."),
            ("Vì sao lần đầu mở macOS bắt xác nhận?", "Pastedex chưa được Apple công chứng, nên macOS yêu cầu bạn xác nhận một lần trong Cài đặt hệ thống → Quyền riêng tư & Bảo mật → Vẫn mở."),
            ("Một mã bản quyền dùng được trên mấy máy?", "Dùng được trên tất cả máy Mac mà chính bạn sử dụng."),
        ],
        "footer_rights": "Bảo lưu mọi quyền.",
        "made_by": "Pastedex được phát triển bởi Lâm Dũng, nhà phát triển độc lập tại Hà Nội, Việt Nam.",
        "support": "Hỗ trợ",
        "privacy": "Quyền riêng tư",
        "privacy_doc": {
            "title": "Chính sách quyền riêng tư",
            "updated": "Cập nhật lần cuối: 11/12/2026",
            "sections": [
                ("Clipboard của bạn chỉ nằm trên máy Mac", "Pastedex chỉ lưu lịch sử bảng nhớ tạm trên máy Mac của bạn. Pastedex không bao giờ tải lên, chia sẻ hay bán những gì bạn sao chép."),
                ("Những gì được gửi qua mạng", "Pastedex chỉ kết nối Internet để kiểm tra và tải bản cập nhật. Yêu cầu đó chứa phiên bản app và phiên bản macOS, như mọi lần kiểm tra cập nhật của các app khác."),
                ("Không tài khoản, không theo dõi", "Pastedex không có tài khoản và không thu thập số liệu sử dụng. Trang web này không dùng cookie hay công cụ theo dõi."),
                ("Mã bản quyền", "Khi bạn mua Pastedex, mã bản quyền chứa tên người được cấp. Mã được kiểm tra ngay trên máy Mac và không gửi đi đâu."),
                ("Liên hệ", "Có câu hỏi về quyền riêng tư? Hãy gửi email tới " + SUPPORT_EMAIL + "."),
            ],
        },
    },
    {
        "dir": "zh", "code": "zh-Hans", "hreflang": "zh-Hans", "label": "简体中文", "og_locale": "zh_CN",
        "title": "Pastedex — Mac 剪贴板管理器",
        "description": "Pastedex 记住你在 Mac 上复制的一切。一秒内搜索、固定并粘贴任何文本、链接或图片。免费试用 14 天。",
        "nav": {"features": "功能", "pricing": "价格", "faq": "常见问题", "download": "下载"},
        "eyebrow": "Mac 剪贴板管理器",
        "h1": "复制过的一切，一键即达。",
        "lead": "Pastedex 记住你在 Mac 上复制的文本、链接和图片，让你一秒内找到并再次粘贴。",
        "cta_download": "下载免费试用版",
        "cta_price": "$6.99 · 一次买断",
        "meta": "macOS 14 或更高版本 · 支持 Apple 芯片和 Intel · 免费试用 14 天，无需注册",
        "mock": {
            "search": "输入以搜索…",
            "items": [
                ("备忘录", "⌘1", "2 分钟前", "发布清单\n• 网站文案\n• 截图\n• 价格页面", False, False),
                ("浏览器", "⌘2", "5 分钟前", "https://pastedex.com/download", False, False),
                ("设计", "⌘3", "1 小时前", "", True, False),
                ("邮件", "", "已固定", "感谢您的来信！我会在 24 小时内回复您。", False, True),
            ],
        },
        "features_title": "为高效工作而生",
        "features_lead": "快速、私密，需要时随叫随到。",
        "features": [
            ("keyboard", "即刻打开", "在任何地方按 <kbd>⇧⌘C</kbd> 打开历史记录。输入即可搜索，按 <kbd>Enter</kbd> 粘贴。"),
            ("pin", "固定常用内容", "把地址、常用片段和回复固定在顶部，用 <kbd>⌘1</kbd>–<kbd>⌘9</kbd> 快速粘贴。"),
            ("cards", "文本、链接和图片", "每一项都是清晰的卡片：显示来源应用、复制时间和最多五行内容。"),
            ("lock", "隐私至上", "历史记录只保存在你的 Mac 上。无需账户，不上云，不跟踪。来自密码管理器的密码可以隐藏或不保存。"),
            ("paste", "直接粘贴到输入处", "开启自动粘贴后，内容会直接粘贴到你正在输入的应用中。"),
            ("globe", "支持你的语言", "支持 40 多种语言，包括简体中文、英语和越南语。"),
        ],
        "steps_title": "一分钟即可上手",
        "steps": [
            ("下载", "下载 <b>Pastedex.dmg</b> 并打开。"),
            ("安装", "在弹出的窗口中，把 <b>Pastedex</b> 拖到 <b>Applications</b> 文件夹。"),
            ("打开", "打开 Pastedex。首次打开时，前往 <b>系统设置 → 隐私与安全性</b>，点击 <b>仍要打开</b>。"),
            ("复制与粘贴", "照常复制。按 <kbd>⇧⌘C</kbd> 即可找回任何内容。"),
        ],
        "pricing_title": "简单的价格",
        "pricing_lead": "免费试用全部功能 14 天。喜欢就一次买断。",
        "price_name": "Pastedex",
        "price_amount": "$6.99",
        "price_local": "约 ¥49",
        "price_once": "一次性付款",
        "price_points": ["包含全部功能", "可在你自己的所有 Mac 上使用", "版本 1 免费更新", "免费试用 14 天，无需注册"],
        "buy": "立即购买 — 即将开放",
        "try": "下载免费试用版",
        "price_note": "价格以美元计，人民币金额仅供参考。可能另需缴纳当地税费。",
        "faq_title": "常见问题",
        "faq": [
            ("免费试用结束后会怎样？", "Pastedex 会保留你的历史记录，但需要许可证密钥才能打开。在 设置 → 通用 中输入密钥即可恢复使用。"),
            ("Pastedex 会把剪贴板内容发送到别处吗？", "不会。历史记录只保存在你的 Mac 上。Pastedex 只在检查更新时联网。"),
            ("支持哪些 Mac？", "所有运行 macOS 14 Sonoma 或更高版本的 Mac，Apple 芯片或 Intel 均可。"),
            ("为什么首次打开时 macOS 要求确认？", "Pastedex 尚未经过 Apple 公证，因此 macOS 会要求你在 系统设置 → 隐私与安全性 → 仍要打开 中确认一次。"),
            ("一个许可证可以在几台 Mac 上使用？", "可以在你自己使用的所有 Mac 上使用。"),
        ],
        "footer_rights": "保留所有权利。",
        "made_by": "Pastedex 由越南河内的独立开发者 Lâm Dũng 开发。",
        "support": "支持",
        "privacy": "隐私",
        "privacy_doc": {
            "title": "隐私政策",
            "updated": "最后更新：2026 年 12 月 11 日",
            "sections": [
                ("剪贴板内容只留在你的 Mac 上", "Pastedex 只在你的 Mac 上保存剪贴板历史记录，绝不会上传、分享或出售你复制的内容。"),
                ("哪些内容会联网", "Pastedex 只在检查和下载更新时连接互联网。该请求包含应用版本和 macOS 版本，与其他应用检查更新相同。"),
                ("无账户，无跟踪", "Pastedex 没有账户，也不收集使用数据。本网站不使用 Cookie 或跟踪工具。"),
                ("许可证密钥", "购买 Pastedex 后，许可证密钥中包含授权对象的名称。密钥在你的 Mac 上验证，不会发送到任何地方。"),
                ("联系我们", "对隐私有疑问？请发送电子邮件至 " + SUPPORT_EMAIL + "。"),
            ],
        },
    },
]

MOCK_COLORS = ["linear-gradient(135deg,#ffd76a,#f5a623)", "linear-gradient(135deg,#5ee1f5,#2f86f0)",
               "linear-gradient(135deg,#ff8fb1,#e0457b)", "linear-gradient(135deg,#7cc3ff,#3d6df2)"]


def esc(text):
    return html.escape(text, quote=True)


def page_url(lang, page="index.html"):
    prefix = f"{lang['dir']}/" if lang["dir"] else ""
    return SITE + prefix + ("" if page == "index.html" else page)


def head(lang, root, title, description, page):
    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{l["hreflang"]}" href="{page_url(l, page)}">' for l in LANGS)
    alternates += f'\n  <link rel="alternate" hreflang="x-default" href="{page_url(LANGS[0], page)}">'
    jsonld = ""
    if page == "index.html":
        jsonld = json.dumps({
            "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Pastedex",
            "operatingSystem": "macOS 14 or later", "applicationCategory": "UtilitiesApplication",
            "description": lang["description"], "url": page_url(lang), "inLanguage": lang["code"],
            "offers": {"@type": "Offer", "price": PRICE_USD, "priceCurrency": "USD"},
            "author": {"@type": "Person", "name": OWNER, "email": SUPPORT_EMAIL},
        }, ensure_ascii=False)
        jsonld = f'\n  <script type="application/ld+json">{jsonld}</script>'
    return f"""<!DOCTYPE html>
<html lang="{lang['code']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="canonical" href="{page_url(lang, page)}">
{alternates}
  <link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{root}assets/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
  <meta name="theme-color" content="#1b2a5c">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Pastedex">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{page_url(lang, page)}">
  <meta property="og:image" content="{SITE}assets/og-image.png">
  <meta property="og:locale" content="{lang['og_locale']}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="{root}assets/style.css">{jsonld}
</head>"""


def header(lang, root, page):
    options = "\n".join(
        f'        <option value="{root}{l["dir"] + "/" if l["dir"] else ""}{"" if page == "index.html" else page}" '
        f'data-lang="{l["dir"] or "en"}"{" selected" if l is lang else ""}>{l["label"]}</option>'
        for l in LANGS)
    home = "./" if page != "index.html" else "#"
    n = lang["nav"]
    links = "" if page != "index.html" else f"""
      <nav class="links">
        <a href="#features" class="hide-sm">{n['features']}</a>
        <a href="#pricing">{n['pricing']}</a>
        <a href="#faq" class="hide-sm">{n['faq']}</a>
        <a href="{DOWNLOAD}" class="keep">{n['download']}</a>
      </nav>"""
    return f"""<header class="top">
    <div class="wrap">
      <a class="brand" href="{home}"><img src="{root}assets/icon.svg" alt="" width="34" height="34"><span>Paste<span class="dex">dex</span></span></a>{links}
      <label class="lang"{' style="margin-left:auto"' if page != "index.html" else ""}>
        <select aria-label="Language" onchange="try{{localStorage.setItem('pdx-lang',this.selectedOptions[0].dataset.lang)}}catch(e){{}};location.href=this.value">
{options}
        </select>
      </label>
    </div>
  </header>"""


def footer(lang, root):
    return f"""<footer>
    <div class="wrap">
      <div>
        <div>{esc(lang['made_by'])}</div>
        <div>© {YEAR} {OWNER}. {lang['footer_rights']}</div>
      </div>
      <span class="sp"><a href="mailto:{SUPPORT_EMAIL}">{lang['support']}</a><a href="{root}{lang['dir'] + '/' if lang['dir'] else ''}privacy.html">{lang['privacy']}</a></span>
    </div>
  </footer>"""


def mock(lang):
    cards = []
    for i, (app, key, when, text, image, pinned) in enumerate(lang["mock"]["items"]):
        right = icon("pinfill", "pin") if pinned else ""
        body = '<div class="img"></div>' if image else f'<div class="c">{esc(text)}</div>'
        cards.append(
            f'<div class="card{" sel" if i == 0 else ""}"><div class="h"><span class="ic" style="background:{MOCK_COLORS[i]}"></span>'
            f'<span>{esc(app)}</span>{f"<span class=k>{key}</span>" if key else ""}<span class="t">{esc(when)}</span>{right}</div>{body}</div>')
    return (f'<div class="mock" aria-hidden="true"><div class="search"><b>Pastedex</b>{esc(lang["mock"]["search"])}</div>'
            + "".join(cards) + "</div>")


REDIRECT = """
  <script>
    (function () {
      var saved; try { saved = localStorage.getItem('pdx-lang'); } catch (e) {}
      if (saved) return;
      var l = (navigator.language || '').toLowerCase();
      if (l.indexOf('vi') === 0) location.replace('vi/');
      else if (l.indexOf('zh') === 0) location.replace('zh/');
    })();
  </script>"""


def index(lang):
    root = "../" if lang["dir"] else ""
    features = "\n".join(
        f'        <div class="feature"><div class="fi">{icon(ic)}</div><h3>{t}</h3><p>{d}</p></div>'
        for ic, t, d in lang["features"])
    steps = "\n".join(f'        <div class="step"><h3>{t}</h3><p>{d}</p></div>' for t, d in lang["steps"])
    points = "".join(f"<li>{esc(p)}</li>" for p in lang["price_points"])
    faq = "\n".join(f"        <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in lang["faq"])
    return f"""{head(lang, root, lang['title'], lang['description'], 'index.html')}
<body>{REDIRECT if not lang['dir'] else ''}
  {header(lang, root, 'index.html')}

  <main>
    <section class="hero">
      <div class="wrap">
        <div>
          <span class="eyebrow">{lang['eyebrow']}</span>
          <h1>{lang['h1']}</h1>
          <p class="lead">{lang['lead']}</p>
          <div class="cta">
            <a class="btn primary" href="{DOWNLOAD}">{icon('download')}{lang['cta_download']}</a>
            <a class="btn ghost" href="#pricing">{lang['cta_price']}</a>
          </div>
          <p class="meta">{lang['meta']}</p>
        </div>
        {mock(lang)}
      </div>
    </section>

    <section id="features">
      <div class="wrap">
        <div class="head"><h2>{lang['features_title']}</h2><p>{lang['features_lead']}</p></div>
        <div class="grid">
{features}
        </div>
      </div>
    </section>

    <section class="soft" id="install">
      <div class="wrap">
        <div class="head"><h2>{lang['steps_title']}</h2></div>
        <div class="steps">
{steps}
        </div>
      </div>
    </section>

    <section id="pricing">
      <div class="wrap">
        <div class="head"><h2>{lang['pricing_title']}</h2><p>{lang['pricing_lead']}</p></div>
        <div class="price-card">
          <div class="name">{lang['price_name']}</div>
          <div class="amount">{lang['price_amount']}</div>
          <div class="local">{lang['price_local']}</div>
          <div class="once">{lang['price_once']}</div>
          <ul>{points}</ul>
          <a class="btn primary" aria-disabled="true" role="link">{lang['buy']}</a>
          <a class="btn ghost" href="{DOWNLOAD}">{icon('download')}{lang['try']}</a>
          <p class="note">{lang['price_note']}</p>
        </div>
      </div>
    </section>

    <section class="soft" id="faq">
      <div class="wrap">
        <div class="head"><h2>{lang['faq_title']}</h2></div>
        <div class="faq">
{faq}
        </div>
      </div>
    </section>
  </main>

  {footer(lang, root)}
</body>
</html>
"""


def privacy(lang):
    root = "../" if lang["dir"] else ""
    doc = lang["privacy_doc"]
    body = "\n".join(f"    <h2>{esc(t)}</h2>\n    <p>{esc(p)}</p>" for t, p in doc["sections"])
    return f"""{head(lang, root, doc['title'] + ' — Pastedex', doc['sections'][0][1], 'privacy.html')}
<body>
  {header(lang, root, 'privacy.html')}
  <main class="doc">
    <h1>{esc(doc['title'])}</h1>
    <p><em>{esc(doc['updated'])}</em></p>
{body}
  </main>
  {footer(lang, root)}
</body>
</html>
"""


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.chdir(here)
    for lang in LANGS:
        base = lang["dir"]
        write(os.path.join(base, "index.html"), index(lang))
        write(os.path.join(base, "privacy.html"), privacy(lang))
    urls = "\n".join(f"  <url><loc>{page_url(l, p)}</loc></url>" for l in LANGS for p in ("index.html", "privacy.html"))
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    print("Built", ", ".join(l["label"] for l in LANGS))


if __name__ == "__main__":
    main()
