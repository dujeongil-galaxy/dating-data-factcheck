#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查「阅读警告」弹窗底部的二级弹窗超链接。

站长 2026-12-09 指令：一级弹窗底部放一个「超链接」（不是按钮），点击弹出
二级弹窗，居中显示重庆欢乐谷表演那篇文章全文；不做独立 HTML 页面。

规则三层：脚本断言 + 故障注入自检 + CI。只用标准库。
用法：python .github/scripts/check_notice_appendix.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JS_PATH = os.path.join(ROOT, "notice-modal.js")
INDEX_PATH = os.path.join(ROOT, "index.html")

SCRIPT_TAG = '<script defer src="./notice-modal.js?v=3"></script>'
LINK_TEXT = '附：一场普通的娱乐表演，也能让某些人如此敏感？'
TITLE = '一场普通的娱乐表演，也能让某些人如此敏感？'
VIDEO_URL = 'https://v.douyin.com/7QK7hQ_WcqU/'
# 按站长原文照贴，结尾这句含「傻逼」原话，不得改写 / 缓和。
RAW_LINE = '说得难听一点：这不是独立思考，这是傻逼式的条件反射。'
# 正文里必须出现的原文关键锚点（防止整段被换成摘要 / 改写）。
ANCHORS = [
    '最近看到一条重庆欢乐谷的视频。过山车启动前，几名穿着类似 JK 制服的女性在游客面前跳舞。',
    '点赞最高的一条评论是：「……重庆欢乐谷你没事吧……」',
    '你为什么不让男的去跳？',
    '难道只要画面里出现了女性，就必须先完成一次男女代表人数核算，才能被允许正常展示？',
    # 站长 2026-12-09 追加：恶心 / 未成年人保护那段，四段原文都要在。
    '更有意思的是，评论区里还有人表示：「这种感觉很恶心呀，去游乐园的一般都是小孩子，这种东西真的合适吗？」旁边还配上了一个手绘表情包。',
    '我倒是想问问，究竟是什么让一场正常的女性舞蹈表演变成了你口中的「恶心」？是舞蹈动作有问题，还是服装有什么不妥？如果有，请具体指出来。',
    '游乐园有未成年人，不代表所有面向游客的娱乐表演都必须按照某些人的个人审美标准进行筛选。更不能因为自己看着不顺眼，就直接把一场正常表演包装成不适合未成年人观看的东西。',
    '未成年人保护当然值得重视，但它不是万能的道德大棒。拿不出具体问题，只会用「恶心」「不合适」这样的情绪化评价给别人定性，这不是认真讨论未成年人保护，而是在给自己的个人厌恶寻找一块道德遮羞布。',
    '男女平等不是要求所有活动都必须男女对半，更不是要求每一种娱乐形式都必须按照某些人的性别立场重新设计。',
    '我不反对女性表达观点，也不反对女性批评男性。问题在于，表达观点不代表可以不讲逻辑，拥有立场也不代表立场天然正确。',
    RAW_LINE,
    '如果连一场普通的女性舞蹈表演，都能让某些人迫不及待地开始阴阳怪气、寻找性别问题，那么问题恐怕不在这场表演，而在于某些人看待世界的方式。',
    '欢迎反驳，也欢迎拿出论据。但请先分清楚什么是正常的审美评价，什么是有事实依据的性别议题，什么又只是披着平等外衣的条件反射。',
]


def strip_comments(js):
    code = re.sub(r"/\*[\s\S]*?\*/", "", js)
    return re.sub(r"(?m)^\s*//.*$", "", code)


def validate(js, html):
    errors = []
    if not js.strip():
        return ["notice-modal.js 为空或不存在"]
    if not html.strip():
        return ["index.html 为空或不存在"]
    code = strip_comments(js)

    # 一级弹窗：超链接而不是按钮。
    if "appendixLink:" not in code:
        errors.append("缺少 appendixLink 配置（一级弹窗底部的超链接文字）")
    if LINK_TEXT not in js:
        errors.append("超链接文字不是站长指定的「%s」" % LINK_TEXT)
    if not re.search(r"appendixLink\.className\s*=\s*['\"]nm__appendix-link['\"]", code):
        errors.append("一级弹窗没有创建 nm__appendix-link 元素")
    if not re.search(r"document\.createElement\(['\"]a['\"]\)", code):
        errors.append("超链接不是用 <a> 创建的 —— 站长要的是超链接，不是按钮")
    if not re.search(r"appendixLink\.onclick\s*=\s*function", code):
        errors.append("超链接没有绑定 onclick —— 点了不会弹二级弹窗")
    link_handler = re.search(r"appendixLink\.onclick\s*=\s*function[\s\S]{0,200}?\n    \};", code)
    if not (link_handler and "openAppendix()" in link_handler.group(0)):
        errors.append("超链接的 onclick 里没有调用 openAppendix() —— 点了不会弹二级弹窗")

    # 二级弹窗：独立容器、z-index 更高、居中。
    if "APPENDIX_ID = 'notice-appendix'" not in code:
        errors.append("缺少二级弹窗 ID 常量 notice-appendix")
    if not re.search(r"function\s+buildAppendix\(\)", code):
        errors.append("缺少 buildAppendix() —— 二级弹窗没有构建函数")
    if not re.search(r"function\s+openAppendix\(\)", code):
        errors.append("缺少 openAppendix() —— 超链接点了打不开二级弹窗")
    if not re.search(r"function\s+closeAppendix\(\)", code):
        errors.append("缺少 closeAppendix() —— 二级弹窗关不掉")
    if not re.search(r"\.na\{[^}]*z-index:1200", code):
        errors.append("二级弹窗 z-index 不是 1200（必须高于一级 1100）")
    if not re.search(r"\.na\{[^}]*align-items:center;[^}]*justify-content:center", code):
        errors.append("二级弹窗没有居中显示")
    if not re.search(r"appendix\.classList\.add\(['\"]is-open['\"]\)", code):
        errors.append("openAppendix() 没有把二级弹窗设为 is-open")
    if not re.search(r"appendix\.classList\.remove\(['\"]is-open['\"]\)", code):
        errors.append("closeAppendix() 没有关闭二级弹窗")

    # 关闭入口：× / 关闭按钮 / 点遮罩 / Esc；Esc 只关最上层。
    if not re.search(r"x\.onclick\s*=\s*closeAppendix", code):
        errors.append("二级弹窗的 × 没有绑定 closeAppendix")
    if not re.search(r"ack\.onclick\s*=\s*closeAppendix", code):
        errors.append("二级弹窗的「关闭」按钮没有绑定 closeAppendix")
    if not re.search(r"mask\.onclick\s*=\s*closeAppendix", code):
        errors.append("二级弹窗点遮罩关不掉")
    if not re.search(r"appendix\.classList\.contains\(['\"]is-open['\"]\)\)\s*\{\s*closeAppendix\(\);\s*return;", code):
        errors.append("Esc 没有优先关闭二级弹窗（会连带关掉一级）")

    # 全文按站长原文照贴。
    if TITLE not in js:
        errors.append("二级弹窗标题缺失或不等于站长原文")
    for anchor in ANCHORS:
        if anchor not in js:
            errors.append("二级弹窗正文缺原文锚点：%s" % anchor[:32])
    if VIDEO_URL not in js:
        errors.append("二级弹窗缺原视频链接 %s" % VIDEO_URL)
    if not re.search(r"vLink\.target\s*=\s*['\"]_blank['\"]", code):
        errors.append("原视频链接没有 target=_blank")
    if not re.search(r"vLink\.rel\s*=\s*['\"]noopener noreferrer['\"]", code):
        errors.append("原视频链接缺 rel=noopener noreferrer")

    # 不做独立 HTML 页面。
    if os.path.exists(os.path.join(ROOT, "appendix.html")):
        errors.append("出现了独立 appendix.html —— 站长要求不做独立页面")

    # 脚本挂载缓存号（四语由 build 同步，中文源页必须 ?v=3）。
    if SCRIPT_TAG not in html:
        errors.append("index.html 没有挂载 notice-modal.js?v=3")

    return errors


def self_test(js, html):
    """故意造错，确认每条断言真的能判红。"""
    faults = [
        ("超链接文字被改", lambda s, h: (s.replace(LINK_TEXT, "附：别的东西"), h)),
        ("超链接按钮化", lambda s, h: (s.replace("appendixLink.className = 'nm__appendix-link';",
                                          "appendixLink.className = 'nm__ack';"), h)),
        ("超链接点击不弹窗", lambda s, h: (s.replace("      openAppendix();\n", ""), h)),
        ("二级弹窗构建函数被删", lambda s, h: (s.replace("  function buildAppendix() {", "  function buildAppendixGone() {"), h)),
        ("二级弹窗 z-index 降级", lambda s, h: (s.replace("z-index:1200", "z-index:1000"), h)),
        ("二级弹窗取消居中", lambda s, h: (s.replace(".na{position:fixed;inset:0;z-index:1200;display:none;align-items:center;",
                                          ".na{position:fixed;inset:0;z-index:1200;display:none;align-items:flex-start;"), h)),
        ("二级弹窗 × 关不掉", lambda s, h: (s.replace("x.onclick = closeAppendix;", "x.onclick = null;"), h)),
        ("遮罩不再关闭二级弹窗", lambda s, h: (s.replace("mask.onclick = closeAppendix;", "mask.onclick = null;"), h)),
        ("Esc 连带关掉一级", lambda s, h: (s.replace("if (appendix && appendix.classList.contains('is-open')) { closeAppendix(); return; }", ""), h)),
        ("原文那句脏话被缓和", lambda s, h: (s.replace(RAW_LINE, "说得难听一点：这不是独立思考，这是机械的条件反射。"), h)),
        ("原视频链接被删", lambda s, h: (s.replace(VIDEO_URL, "https://example.com/wrong"), h)),
        ("缓存号回退到 v2", lambda s, h: (s, h.replace("notice-modal.js?v=3", "notice-modal.js?v=2"))),
        ("新增的恶心/未成年人段被删", lambda s, h: (s.replace("        '未成年人保护当然值得重视，但它不是万能的道德大棒。拿不出具体问题，只会用「恶心」「不合适」这样的情绪化评价给别人定性，这不是认真讨论未成年人保护，而是在给自己的个人厌恶寻找一块道德遮羞布。',\n", ""), h)),
        ("新增段落的原文被缓和", lambda s, h: (s.replace("道德遮羞布", "个人情绪表达"), h)),
    ]
    caught = 0
    for name, mutate in faults:
        bad_js, bad_html = mutate(js, html)
        if (bad_js, bad_html) == (js, html):
            print("  ! 故障注入无效（no-op）: %s" % name)
            continue
        errs = validate(bad_js, bad_html)
        ok = bool(errs)
        print("  %s %s" % ("✓" if ok else "✗", name))
        caught += 1 if ok else 0
    print("SELF-TEST %d/%d injected faults rejected" % (caught, len(faults)))
    return caught == len(faults)


def main():
    js = ""
    html = ""
    if os.path.exists(JS_PATH):
        with open(JS_PATH, "r", encoding="utf-8") as f:
            js = f.read()
    if os.path.exists(INDEX_PATH):
        with open(INDEX_PATH, "r", encoding="utf-8") as f:
            html = f.read()

    errors = validate(js, html)
    for e in errors:
        print("✗ %s" % e)
    if not errors:
        print("✓ 二级弹窗规格：<a> 超链接（非按钮）/ 点击弹出居中二级弹窗 / 四个关闭入口 / Esc 只关最上层 / 全文按原文照贴（含新增段落）/ 原视频链接 / 无独立 HTML / ?v=3 已挂")

    print("\n--- 故障注入自检 ---")
    selftest_ok = self_test(js, html)
    print("\n结论: %s" % ("通过 ✓" if not errors and selftest_ok else "失败 ✗"))
    return 0 if (not errors and selftest_ok) else 1


if __name__ == "__main__":
    sys.exit(main())
