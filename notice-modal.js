/* ==========================================================================
   首页「阅读警告 · 不欢迎情绪化审判」公告弹窗
   --------------------------------------------------------------------------
   站长 2026-12-08 指令：在网站首页加个弹窗，推这个公告；公告按原文照贴，
   保留男性自我保护立场，不重新包装成温和措辞。
   2026-12-08 站长追加：第一处结尾的辱骂句改为「那你可以滚了。」；
   第二处结尾的辱骂句按原文保留。

   与旧弹窗 promo-modal.js（新站公告，2026-12-07 已永久禁用）彻底独立：
   不共享源码、不共享校验器、不改它的 ?v=5 挂载。

   交互：进首页即弹，无锁定、无冷却、无 localStorage 记忆（要的就是强制曝光）；
   × 与「我已阅读，继续浏览」按钮均可关闭，Esc / 点遮罩也可关（阅读警告不做强锁）。
   零依赖：样式与 DOM 全部由本文件注入，不改页面原有 CSS / 结构。
   ========================================================================== */
(function () {
  'use strict';

  // 按页面语言决定展示范围：lang 不以 zh 开头时整段静默跳过，不注入样式、不出弹窗。
  var lang = (document.documentElement.lang || '').toLowerCase();
  if (lang.indexOf('zh') !== 0) return;

  var CONFIG = {
    title: '阅读警告：不欢迎情绪化审判',
    lead: '在继续阅读之前，请先确认自己是否具备最基本的冷静阅读、独立思考和逻辑判断能力。',
    paragraphs: [
      '本站涉及男性婚恋处境、经济风险防范、女性择偶行为、两性关系及个人价值观。部分内容具有鲜明的男性自我保护立场，不保证符合所有女性读者的价值观，也没有义务迎合任何人的情绪。',
      '如果你是一名女性，看到男性强调经济独立、拒绝单方面物质索取、维护个人边界，就条件反射地将其认定为精神操控；如果你无法区分个人择偶标准与对女性群体的恶意攻击，甚至习惯通过否定作者的恋爱资格、要求作者退出两性关系来表达不满，那你可以滚了。',
      '我没有兴趣迎合你的玻璃心，也不需要通过获得你的认可来证明自己的观点具有合理性。'
    ],
    listTitle: '以下几种行为尤其令人厌烦：',
    list: [
      '情绪化定性：不分析文章内容，仅凭个人立场和主观感受，就给作者贴上各种负面标签。',
      '人格贬损：无法反驳具体观点，便转而攻击作者的个人生活、婚恋前景和人格价值。',
      '性别立场绑架：将男性正常的自我保护意识和择偶要求解释为对女性的伤害，仿佛男性只有放弃自己的利益，才算尊重女性。',
      '道德审判：把自己的价值观当成普遍标准，试图通过群体压力迫使不同意见者闭嘴。'
    ],
    paragraphsAfter: [
      '如果你属于上述人群，却仍然打算通过情绪宣泄、道德绑架和人身攻击来参与讨论，那么我只能说：请停止这种毫无意义的表演。',
      '本文不禁止反对意见，也不要求所有女性接受我的婚恋观。但我不会因为某些女性读者感到不舒服，就放弃表达个人观点的权利。',
      '你可以质疑我的数据、反驳我的逻辑、批评我的风险判断，甚至认为我的某些原则过于保守。这些都可以讨论。',
      '但如果你连完整阅读和基本论证都做不到，只会在评论区输出情绪，那么傻逼，滚。这里没有义务接待你。'
    ],
    finalTitle: '最后：',
    finalParagraphs: [
      '我不需要所有女性喜欢我，也不需要所有女性认同我的择偶标准。',
      '我有权选择自己想要的伴侣，也有权拒绝自己不想接受的关系模式。女性拥有同样的权利。',
      '你不喜欢我的观点，可以离开；你想反驳，就拿出论据。',
      '不要一边拒绝理性讨论，一边要求别人尊重你的情绪。'
    ],
    ackLabel: '我已阅读，继续浏览'
  };

  var STYLE_ID = 'notice-modal-style';
  var MODAL_ID = 'notice-modal';
  var box = null;
  var lastFocus = null;

  function injectStyle() {
    if (document.getElementById(STYLE_ID)) return;
    var css =
      '.nm{position:fixed;inset:0;z-index:1100;display:none;align-items:center;' +
      'justify-content:center;font-family:var(--sans);}' +
      '.nm.is-open{display:flex;}' +
      '.nm__mask{position:absolute;inset:0;background:rgba(28,24,21,.56);' +
      'animation:nm-fade .2s ease;}' +
      '@keyframes nm-fade{from{opacity:0}to{opacity:1}}' +
      '.nm__panel{position:relative;width:min(94vw,660px);max-height:88vh;' +
      'display:flex;flex-direction:column;padding:30px 28px 24px;' +
      'border-radius:16px;background:var(--card);color:var(--ink);' +
      'border:1px solid var(--danger-line);' +
      'box-shadow:0 24px 70px rgba(28,24,21,.30);' +
      'animation:nm-pop .26s cubic-bezier(.2,.9,.3,1.1);}' +
      '@keyframes nm-pop{from{opacity:0;transform:translateY(14px) scale(.98)}' +
      'to{opacity:1;transform:none}}' +
      '.nm__x{position:absolute;top:12px;right:12px;width:34px;height:34px;' +
      'padding:0;border:0;border-radius:999px;background:rgba(28,24,21,.06);' +
      'color:var(--muted);font-size:21px;line-height:1;cursor:pointer;' +
      'transition:background .15s ease,color .15s ease;}' +
      '.nm__x:hover{background:rgba(28,24,21,.12);color:var(--ink);}' +
      '.nm__x:focus-visible{outline:2px solid var(--accent);outline-offset:2px;}' +
      '.nm__body{flex:1 1 auto;overflow-y:auto;min-height:0;padding-right:6px;}' +
      '.nm__tag{display:inline-block;margin-bottom:12px;padding:3px 10px;' +
      'border-radius:999px;background:var(--danger-bg);color:var(--danger);' +
      'border:1px solid var(--danger-line);font-size:12px;letter-spacing:.08em;}' +
      '.nm__title{margin:0 0 12px;font-family:var(--serif);font-size:25px;' +
      'line-height:1.35;font-weight:700;color:var(--danger);}' +
      '.nm__lead{margin:0 0 16px;font-size:15px;line-height:1.85;' +
      'font-weight:600;color:var(--ink);}' +
      '.nm__p{margin:0 0 13px;font-size:14.5px;line-height:1.9;color:#3d3730;}' +
      '.nm__listtitle{margin:16px 0 8px;font-size:14.5px;line-height:1.8;' +
      'font-weight:700;color:var(--ink);}' +
      '.nm__list{margin:0 0 16px;padding-left:20px;font-size:14px;' +
      'line-height:1.9;color:#3d3730;}' +
      '.nm__list li{margin:0 0 7px;}' +
      '.nm__final{margin:18px 0 10px;font-size:14.5px;font-weight:700;color:var(--ink);}' +
      '.nm__foot{display:flex;justify-content:flex-end;flex:0 0 auto;' +
      'border-top:1px solid var(--line);padding-top:16px;margin-top:6px;}' +
      '.nm__ack{padding:10px 22px;border:0;border-radius:999px;' +
      'background:var(--accent);color:#fff;font-size:14px;font-weight:700;' +
      'cursor:pointer;font-family:var(--sans);}' +
      '.nm__ack:hover{background:var(--danger);}' +
      '.nm__ack:focus-visible{outline:2px solid var(--accent);outline-offset:3px;}' +
      '@media (max-width:480px){' +
      '.nm__panel{padding:26px 18px 18px;}.nm__title{font-size:21px;}' +
      '.nm__p,.nm__lead,.nm__listtitle{font-size:13.5px;}' +
      '.nm__list{font-size:13px;}}' +
      '@media (prefers-reduced-motion:reduce){' +
      '.nm__mask,.nm__panel{animation:none;}}';
    var st = document.createElement('style');
    st.id = STYLE_ID;
    st.textContent = css;
    document.head.appendChild(st);
  }

  function para(text) {
    var p = document.createElement('p');
    p.className = 'nm__p';
    p.textContent = text;
    return p;
  }

  function build() {
    injectStyle();
    box = document.createElement('div');
    box.className = 'nm';
    box.id = MODAL_ID;
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.setAttribute('aria-labelledby', 'nm-title');

    var mask = document.createElement('div');
    mask.className = 'nm__mask';
    var panel = document.createElement('div');
    panel.className = 'nm__panel';

    var x = document.createElement('button');
    x.className = 'nm__x';
    x.type = 'button';
    x.setAttribute('aria-label', '关闭公告');
    x.textContent = '\u00d7';
    x.onclick = close;

    var body = document.createElement('div');
    body.className = 'nm__body';

    var tag = document.createElement('div');
    tag.className = 'nm__tag';
    tag.textContent = '阅读警告';

    var h2 = document.createElement('h2');
    h2.className = 'nm__title';
    h2.id = 'nm-title';
    h2.textContent = CONFIG.title;

    body.appendChild(tag);
    body.appendChild(h2);
    body.appendChild(para(CONFIG.lead));
    CONFIG.paragraphs.forEach(function (t) { body.appendChild(para(t)); });

    var listTitle = document.createElement('p');
    listTitle.className = 'nm__listtitle';
    listTitle.textContent = CONFIG.listTitle;
    body.appendChild(listTitle);

    var ul = document.createElement('ul');
    ul.className = 'nm__list';
    CONFIG.list.forEach(function (t) {
      var li = document.createElement('li');
      li.textContent = t;
      ul.appendChild(li);
    });
    body.appendChild(ul);

    CONFIG.paragraphsAfter.forEach(function (t) { body.appendChild(para(t)); });

    var finalTitle = document.createElement('p');
    finalTitle.className = 'nm__final';
    finalTitle.textContent = CONFIG.finalTitle;
    body.appendChild(finalTitle);

    CONFIG.finalParagraphs.forEach(function (t) { body.appendChild(para(t)); });

    var foot = document.createElement('div');
    foot.className = 'nm__foot';
    var ack = document.createElement('button');
    ack.className = 'nm__ack';
    ack.type = 'button';
    ack.textContent = CONFIG.ackLabel;
    ack.onclick = close;
    foot.appendChild(ack);

    panel.appendChild(x);
    panel.appendChild(body);
    panel.appendChild(foot);
    box.appendChild(mask);
    box.appendChild(panel);

    mask.onclick = close;
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && box && box.classList.contains('is-open')) close();
    });

    document.body.appendChild(box);
    ack.focus();
  }

  function close() {
    if (!box) return;
    box.classList.remove('is-open');
    box.setAttribute('aria-hidden', 'true');
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  function open() {
    if (!box) build();
    lastFocus = document.activeElement;
    box.removeAttribute('aria-hidden');
    box.classList.add('is-open');
  }

  function init() {
    // 进首页即弹：延迟给首屏渲染留时间。无锁定 / 无冷却 / 无记忆。
    setTimeout(function () { open(); }, 600);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
