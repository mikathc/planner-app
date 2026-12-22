#!/usr/bin/env python3
"""Gera www/index.html (versão com login Firebase) a partir do app do Claude.

Uso: python3 build.py [caminho/do/index.html original]
"""
import os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'src', 'index.html')
SRC_IMG = os.path.join(os.path.dirname(SRC), 'img')
OUT = os.path.join(HERE, 'www')

FBCFG = '''{
  apiKey: "AIzaSyBa4GQuBzkWK2ewnOGiPCsrBxnQ7RZtr0I",
  authDomain: "app-facul-b32e1.firebaseapp.com",
  projectId: "app-facul-b32e1",
  storageBucket: "app-facul-b32e1.firebasestorage.app",
  messagingSenderId: "533258898611",
  appId: "1:533258898611:web:990260bb03abfd78d874c6"
}'''

s = open(SRC, encoding='utf-8').read()


def R(a, b, count=1):
    global s
    n = s.count(a)
    assert n == count, (n, a[:80])
    s = s.replace(a, b)


# ---------- cabeçalho: meta de app, manifest ----------
s = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', s)
R('<link rel="preconnect"',
  '<meta name="theme-color" content="#1c1c1c">\n'
  '<link rel="manifest" href="manifest.webmanifest">\n'
  '<link rel="icon" href="icon-192.png">\n'
  '<link rel="apple-touch-icon" href="icon-192.png">\n'
  '<link rel="preconnect"')

# ---------- CSS da tela de login ----------
LOGIN_CSS = """
/* ---- login (versão instalável) ---- */
#login{--lp:#3b1220;--lm:#6b3a48;--li:#c08a98;--lb:#d7aab6;--lk:#3a0f1a;--lt:#fde6ec;--g1:#fcd2dc;--g2:#fbcbd7;--ga:#fde6ec;--gb:#fcdbe3;--gc:#fde3ea;--lc:rgba(255,246,248,.93);--lx:#fffafb;--lf:#a2566b;--lo:#8a5262;--lph:#9b7480;--ls:rgba(120,40,60,.16);position:fixed;inset:0;z-index:200;overflow:auto;font-family:Inter,system-ui,sans-serif;color:var(--lp);background:radial-gradient(circle at 8% 20%,var(--g1) 0,transparent 40%),radial-gradient(circle at 95% 85%,var(--g2) 0,transparent 42%),linear-gradient(160deg,var(--ga),var(--gb) 55%,var(--gc));transition:background .3s;display:flex;flex-direction:column}
#login[hidden]{display:none}
#login svg{flex:none}
.lgBg{position:absolute;inset:0;overflow:hidden;pointer-events:none}
.lgBg svg{position:absolute;width:var(--s);height:var(--s);transform:translate(-50%,-50%) rotate(var(--r));color:var(--li);fill:none;stroke:currentColor;stroke-width:1.3;stroke-linecap:round;stroke-linejoin:round;opacity:.85}
.lgBg .mb{display:none}
.lgTop{position:relative;z-index:1;display:flex;align-items:center;justify-content:space-between;padding:0 max(24px,5vw);height:56px;border-bottom:1px solid color-mix(in srgb,var(--lb) 60%,transparent);background:color-mix(in srgb,var(--lx) 55%,transparent);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.lgBrand{display:flex;align-items:center;gap:10px;font:600 20px/1 Fraunces,Georgia,serif;color:var(--lp)}
.lgBrand svg{width:26px;height:20px;color:var(--lp)}
.lgNav{display:flex;gap:26px}
.lgNav button{background:none;border:0;padding:8px 0;font:inherit;font-size:15px;color:var(--lp);cursor:pointer}
.lgNav button:hover{text-decoration:underline}
.lgMain{position:relative;z-index:1;flex:1;display:grid;place-items:center;padding:40px 20px}
#lgForm{position:relative;width:100%;max-width:424px;background:var(--lc);border:1px solid var(--lb);border-radius:18px;padding:44px 34px 32px;box-shadow:0 22px 50px var(--ls);display:flex;flex-direction:column;text-align:left}
.lgI{position:absolute;top:16px;right:16px;width:34px;height:34px;border:0;background:none;border-radius:50%;display:grid;place-items:center;color:var(--lp);cursor:pointer}
.lgI svg{width:22px;height:22px}
.lgI:hover{background:color-mix(in srgb,var(--lp) 8%,transparent)}
.lgCap{display:block;width:64px;height:48px;margin:0 auto 14px;color:var(--lp)}
#login h1{font:600 34px/1.1 Fraunces,Georgia,serif;color:var(--lp);margin:0;text-align:center;letter-spacing:-.01em}
#lgLead{margin:10px 0 30px;text-align:center;font-size:15px;color:var(--lm)}
.lgFld{display:flex;flex-direction:column;gap:7px;margin-bottom:18px}
.lgL{font-size:15px;font-weight:500;color:var(--lp)}
.lgBox{display:flex;align-items:center;gap:10px;height:42px;padding:0 13px;border:1.5px solid var(--lb);border-radius:9px;background:var(--lx);transition:border-color .15s,box-shadow .15s}
.lgBox:focus-within{border-color:var(--lf);box-shadow:0 0 0 3px color-mix(in srgb,var(--lf) 18%,transparent)}
.lgBox svg{width:19px;height:19px;color:var(--lo);fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.lgBox input{flex:1;min-width:0;height:100%;border:0;background:none;outline:0;font:inherit;font-size:15px;color:var(--lp)}
.lgBox input::placeholder{color:var(--lph)}
.lgForgot{align-self:flex-end;margin:-6px 0 22px;background:none;border:0;padding:4px 0;font:inherit;font-size:15px;color:var(--lp);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.lgForgot[hidden]{display:none}
.lgErr{margin:-8px 0 12px;font-size:14px;color:#c0304a;min-height:0}
.lgErr:empty{display:none}
.lgErr.lgOk{color:#2f7d5b}
.lgBtn{height:44px;border:0;border-radius:9px;background:var(--lk);color:var(--lt);font:inherit;font-size:16px;font-weight:500;cursor:pointer;transition:filter .15s}
.lgBtn:hover{filter:brightness(1.25)}
.lgBtn[disabled]{opacity:.6;cursor:wait}
.lgSw{margin:22px 0 0;text-align:center;font-size:15px;color:var(--lp)}
.lgSw button{background:none;border:0;padding:0;font:inherit;font-weight:700;color:var(--lp);cursor:pointer}
.lgSw button:hover{text-decoration:underline}
#lgPop{position:fixed;z-index:3;left:50%;top:72px;transform:translateX(-50%);width:min(380px,calc(100% - 32px));background:var(--lx);border:1px solid var(--lb);border-radius:14px;padding:16px 42px 16px 18px;box-shadow:0 14px 34px var(--ls);font-size:14px;line-height:1.5;color:var(--lp)}
#lgPop[hidden]{display:none}
#lgPop b{display:block;font:600 17px Fraunces,Georgia,serif;margin-bottom:4px}
#lgPop p{margin:0}
#lgPop button{position:absolute;top:8px;right:8px;width:30px;height:30px;border:0;background:none;border-radius:50%;font-size:20px;line-height:1;color:var(--lm);cursor:pointer}
#login[data-lt=verde]{--lp:#173c36;--lm:#4a6a63;--li:#8fb8ad;--lb:#b5d6cc;--lk:#1f4f47;--lt:#e6f5f0;--g1:#cfeae3;--g2:#c4e4da;--ga:#e8f5f1;--gb:#dff1ec;--gc:#e6f4ef;--lc:rgba(246,252,250,.93);--lx:#fbfefd;--lf:#2d6a60;--lo:#3f7a6f;--lph:#7f9d96;--ls:rgba(30,80,70,.16)}
#login[data-lt=azul]{--lp:#15304d;--lm:#48607a;--li:#8eb0d3;--lb:#b3cde8;--lk:#1c3a5e;--lt:#e8f2fc;--g1:#d3e6f7;--g2:#c8def4;--ga:#eef5fc;--gb:#e1eefa;--gc:#eaf3fc;--lc:rgba(247,251,255,.93);--lx:#fbfdff;--lf:#3a6ea5;--lo:#4f739a;--lph:#8197ad;--ls:rgba(30,60,100,.16)}
#login[data-lt=lilas]{--lp:#2e1f4d;--lm:#5c4f78;--li:#ad9dd0;--lb:#cfc2e8;--lk:#36255c;--lt:#f1ecfb;--g1:#e5dcf5;--g2:#dcd0f1;--ga:#f4effc;--gb:#ece5f8;--gc:#f2ecfb;--lc:rgba(251,249,255,.93);--lx:#fdfcff;--lf:#6b55a3;--lo:#6f5f94;--lph:#988db0;--ls:rgba(60,40,100,.16)}
#login[data-lt=amarelo]{--lp:#3d3010;--lm:#6e5f37;--li:#d1b86a;--lb:#e8d79c;--lk:#4a3a12;--lt:#fdf6dd;--g1:#faecbd;--g2:#f7e4a8;--ga:#fef9e6;--gb:#fcf3d5;--gc:#fdf7e2;--lc:rgba(255,253,246,.94);--lx:#fffef9;--lf:#a98a2c;--lo:#8a7438;--lph:#a8996e;--ls:rgba(100,80,20,.16)}
#login[data-lt=pb]{--lp:#111111;--lm:#555555;--li:#b5b5b5;--lb:#cfcfcf;--lk:#111111;--lt:#ffffff;--g1:#e6e6e6;--g2:#dcdcdc;--ga:#f7f7f7;--gb:#efefef;--gc:#f4f4f4;--lc:rgba(255,255,255,.95);--lx:#ffffff;--lf:#111111;--lo:#444444;--lph:#8a8a8a;--ls:rgba(0,0,0,.14)}
.lgTm{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}
.lgTm button{position:static!important;width:auto!important;height:auto!important;display:flex;flex-direction:column;align-items:center;gap:7px;padding:10px 4px 9px!important;border:1.5px solid var(--lb)!important;border-radius:12px!important;background:var(--lc)!important;font:inherit!important;font-size:12.5px!important;color:var(--lp)!important;cursor:pointer}
.lgTm button[aria-pressed=true]{border-color:var(--lp)!important;box-shadow:0 0 0 2px color-mix(in srgb,var(--lp) 20%,transparent)}
.lgTm i{display:flex;width:34px;height:34px;border-radius:50%;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(0,0,0,.12)}
.lgTm i span{flex:1}
#lgPop small{display:block;margin-top:10px;color:var(--lm);font-size:12.5px}
@media(max-width:700px){
 #login{background:radial-gradient(circle at 50% 30%,var(--ga) 0,transparent 60%),linear-gradient(180deg,var(--gb),var(--g1))}
 .lgBg .pc{display:none}.lgBg .mb{display:block;opacity:.55}
 .lgTop{display:none}
 .lgMain{padding:0;place-items:stretch}
 #lgForm{max-width:none;min-height:100%;background:none;border:0;box-shadow:none;border-radius:0;padding:max(28px,env(safe-area-inset-top)) 28px max(28px,env(safe-area-inset-bottom));justify-content:center}
 .lgI{top:max(18px,env(safe-area-inset-top));right:18px;width:40px;height:40px}.lgI svg{width:26px;height:26px}
 .lgCap{width:100px;height:75px;margin:auto auto 16px}
 #login h1{font:700 36px/1.1 Poppins,Inter,system-ui,sans-serif;letter-spacing:-.02em}
 #lgLead{font-size:17px;margin:12px 0 38px}
 .lgFld{position:relative;margin-bottom:16px;gap:0}
 .lgL{position:absolute;left:68px;top:12px;font-size:14px;font-weight:600;color:var(--lm);pointer-events:none}
 .lgBox{height:70px;padding:0 20px;border-radius:14px;gap:22px;background:color-mix(in srgb,var(--lx) 75%,transparent)}
 .lgBox svg{width:24px;height:24px}
 .lgBox input{font-size:17px;padding-top:22px}
 .lgBtn{order:5;height:56px;border-radius:12px;font-size:18px;margin-top:12px}
 .lgErr{order:4;margin:0 0 4px}
 .lgForgot{order:6;align-self:center;margin:18px 0 0;text-decoration:none;font-size:16px}
 .lgSw{order:7;margin-top:auto;padding-top:40px;font-size:16px}
 #lgForm::before{content:'';order:8;height:0}
 #lgPop{top:auto;bottom:24px}
}
"""
LOGIN_CSS += '''
aside{overflow-y:auto;overscroll-behavior:contain;scrollbar-width:none}aside::-webkit-scrollbar{display:none}
.lgAcc{margin:14px 0 0;padding-top:12px;border-top:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;font-size:13px;color:var(--mute)}
.lgAcc[hidden]{display:none}
.lgAcc b{color:var(--txt);font-weight:600;word-break:break-all}
.lgAcc.lgVer{border-top:0;margin-top:6px;padding-top:0}.lgAcc.lgVer button{color:var(--acc)!important}
.lgAcc button{border:1px solid var(--line2);background:var(--card);color:var(--red);border-radius:999px;padding:7px 14px;font:inherit;font-size:13px;font-weight:600;cursor:pointer}
'''
R('</style>', LOGIN_CSS + '</style>')
R('<p class="note" id="obNote"></p>', '<p class="note" id="obNote"></p>\n   <p class="lgAcc" id="lgAcc" hidden><span>Conta: <b id="lgAccE"></b></span><button type="button" id="sairBtn2">Sair da conta</button></p>\n   <p class="lgAcc lgVer"><span>Versão do app: <b id="lgVerT"></b></span><button type="button" id="lgUpd">Procurar atualização</button></p>')

# ---------- HTML da tela de login + botão Sair ----------
LOGIN_HTML = '''<div id="login" hidden>
 <div class="lgBg" aria-hidden="true"><svg class="pc" viewBox="0 0 24 24" style="left:6%;top:18%;--s:52px;--r:-8deg"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:19%;top:15%;--s:44px;--r:10deg"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M3 7h3M3 12h3M3 17h3M9 7h6v4H9z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:26.5%;top:21%;--s:44px;--r:35deg"><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L8 18l-4 1 1-4z"/><path d="M14 6l4 4"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:15%;top:30%;--s:52px;--r:-6deg"><path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2z"/><path d="M22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:5%;top:37%;--s:24px;--r:0deg"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:23.5%;top:42%;--s:42px;--r:0deg"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4M7 13h2M11 13h2M15 13h2M7 17h2M11 17h2"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:15%;top:50%;--s:22px;--r:0deg"><path d="M12 3c.6 4.5 2.5 6.4 7 7-4.5.6-6.4 2.5-7 7-.6-4.5-2.5-6.4-7-7 4.5-.6 6.4-2.5 7-7z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:7%;top:53%;--s:44px;--r:-40deg"><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L8 18l-4 1 1-4z"/><path d="M14 6l4 4"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:28%;top:60%;--s:22px;--r:0deg"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:18.5%;top:67%;--s:44px;--r:0deg"><circle cx="12" cy="13" r="7"/><path d="M12 10v3l2 2M5 3 2 6M19 3l3 3"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:6.5%;top:72%;--s:40px;--r:-8deg"><rect x="5" y="4" width="14" height="18" rx="2"/><path d="M9 2h6v4H9zM8 11l1.5 1.5L12 10M14 11h3M8 16l1.5 1.5L12 15M14 16h3"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:15%;top:82%;--s:40px;--r:-4deg"><path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2z"/><path d="M22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:28.5%;top:82%;--s:46px;--r:0deg"><path d="M3 17 17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:6%;top:90%;--s:50px;--r:0deg"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:22%;top:92%;--s:40px;--r:-12deg"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M3 7h3M3 12h3M3 17h3M9 7h6v4H9z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:70%;top:17%;--s:24px;--r:0deg"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:81.5%;top:18%;--s:38px;--r:-6deg"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M3 7h3M3 12h3M3 17h3M9 7h6v4H9z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:93.5%;top:16%;--s:52px;--r:8deg"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:73%;top:29%;--s:44px;--r:35deg"><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L8 18l-4 1 1-4z"/><path d="M14 6l4 4"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:86.5%;top:30%;--s:52px;--r:0deg"><path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2z"/><path d="M22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:95%;top:41%;--s:46px;--r:12deg"><rect x="5" y="4" width="14" height="18" rx="2"/><path d="M9 2h6v4H9zM8 11l1.5 1.5L12 10M14 11h3M8 16l1.5 1.5L12 15M14 16h3"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:81.5%;top:45%;--s:44px;--r:-4deg"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4M7 13h2M11 13h2M15 13h2M7 17h2M11 17h2"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:71.5%;top:50%;--s:24px;--r:0deg"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:89.5%;top:63%;--s:46px;--r:8deg"><circle cx="12" cy="13" r="7"/><path d="M12 10v3l2 2M5 3 2 6M19 3l3 3"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:76.5%;top:69%;--s:50px;--r:-6deg"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:94%;top:74%;--s:24px;--r:0deg"><path d="M12 3c.6 4.5 2.5 6.4 7 7-4.5.6-6.4 2.5-7 7-.6-4.5-2.5-6.4-7-7 4.5-.6 6.4-2.5 7-7z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:86.5%;top:82%;--s:50px;--r:0deg"><path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2z"/><path d="M22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:72.5%;top:89%;--s:46px;--r:0deg"><path d="M3 17 17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:81%;top:94%;--s:22px;--r:0deg"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg><svg class="pc" viewBox="0 0 24 24" style="left:94.5%;top:91%;--s:40px;--r:-10deg"><rect x="5" y="4" width="14" height="18" rx="2"/><path d="M9 2h6v4H9zM8 11l1.5 1.5L12 10M14 11h3M8 16l1.5 1.5L12 15M14 16h3"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:7%;top:5%;--s:30px;--r:-12deg"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:30%;top:4%;--s:24px;--r:-8deg"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M3 7h3M3 12h3M3 17h3M9 7h6v4H9z"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:70%;top:5%;--s:24px;--r:35deg"><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L8 18l-4 1 1-4z"/><path d="M14 6l4 4"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:5%;top:17%;--s:26px;--r:-6deg"><path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2z"/><path d="M22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:95%;top:18%;--s:16px;--r:0deg"><path d="M12 3c.6 4.5 2.5 6.4 7 7-4.5.6-6.4 2.5-7 7-.6-4.5-2.5-6.4-7-7 4.5-.6 6.4-2.5 7-7z"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:4%;top:30%;--s:20px;--r:0deg"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:96%;top:32%;--s:26px;--r:-4deg"><circle cx="12" cy="13" r="7"/><path d="M12 10v3l2 2M5 3 2 6M19 3l3 3"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:5%;top:46%;--s:22px;--r:10deg"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M3 7h3M3 12h3M3 17h3M9 7h6v4H9z"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:96%;top:47%;--s:24px;--r:0deg"><path d="M4 6l1.5 1.5L8 5M11 6h9M4 12l1.5 1.5L8 11M11 12h9M4 18h4M11 18h9"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:4%;top:60%;--s:22px;--r:0deg"><path d="M4 6l1.5 1.5L8 5M11 6h9M4 12l1.5 1.5L8 11M11 12h9M4 18h4M11 18h9"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:96%;top:60%;--s:20px;--r:0deg"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M8 12l3 3 5-6"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:5%;top:73%;--s:14px;--r:0deg"><path d="M12 3c.6 4.5 2.5 6.4 7 7-4.5.6-6.4 2.5-7 7-.6-4.5-2.5-6.4-7-7 4.5-.6 6.4-2.5 7-7z"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:96%;top:74%;--s:24px;--r:40deg"><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L8 18l-4 1 1-4z"/><path d="M14 6l4 4"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:5%;top:86%;--s:26px;--r:-6deg"><circle cx="12" cy="13" r="7"/><path d="M12 10v3l2 2M5 3 2 6M19 3l3 3"/></svg><svg class="mb" viewBox="0 0 24 24" style="left:95%;top:88%;--s:20px;--r:0deg"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg></div>
 <div class="lgTop"><span class="lgBrand"><svg viewBox="0 0 64 48" aria-hidden="true"><path d="M32 3 2 16l30 13 30-13z" fill="currentColor"/><path d="M14 23.5 32 31.5l18-8V34c0 5-8 9-18 9s-18-4-18-9z" fill="currentColor"/><path d="M57 18v14" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><path d="M57 31l-3.2 9h6.4z" fill="currentColor"/></svg>Planner</span><div class="lgNav"><button type="button" data-lgp="ajuda">Ajuda</button><button type="button" data-lgp="sobre">Sobre</button></div></div>
 <div class="lgMain">
 <form id="lgForm" novalidate>
  <button type="button" class="lgI" data-lgp="tema" aria-label="Escolher o tema da tela de login"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/></svg></button>
  <span class="lgCap"><svg viewBox="0 0 64 48" aria-hidden="true"><path d="M32 3 2 16l30 13 30-13z" fill="currentColor"/><path d="M14 23.5 32 31.5l18-8V34c0 5-8 9-18 9s-18-4-18-9z" fill="currentColor"/><path d="M57 18v14" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><path d="M57 31l-3.2 9h6.4z" fill="currentColor"/></svg></span>
  <h1>Planner</h1>
  <p id="lgLead">Organize sua rotina de estudos</p>
  <div class="lgFld"><label class="lgL" for="lgEmail">E-mail</label><div class="lgBox"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg><input id="lgEmail" type="email" autocomplete="email" inputmode="email" placeholder="seu@email.com" required></div></div>
  <div class="lgFld"><label class="lgL" for="lgPass" id="lgPassL">Senha</label><div class="lgBox"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/><path d="M12 15v2"/></svg><input id="lgPass" type="password" autocomplete="current-password" minlength="6" placeholder="Sua senha" required></div></div>
  <button type="button" class="lgForgot" id="lgForgot">Esqueceu a senha?</button>
  <p class="lgErr" id="lgErr" role="alert"></p>
  <button class="lgBtn" id="lgGo" type="submit">Entrar</button>
  <p class="lgSw"><span id="lgSwP">Não tem uma conta?</span> <button type="button" id="lgSwap">Criar conta</button></p>
 </form>
 </div>
 <div id="lgPop" role="dialog" aria-live="polite" hidden><button type="button" aria-label="Fechar">×</button><b id="lgPopT"></b><div id="lgPopX"></div></div>
</div>
'''
R('<div id="ob" class="ob" hidden>', LOGIN_HTML + '<div id="ob" class="ob" hidden>')

SAIR_BTN = ('<button id="sairBtn" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>'
            '<path d="M16 17l5-5-5-5M21 12H9"/></svg>Sair</button>')
R('<button class="modoB" id="modoBtn"></button></nav>', '<button class="modoB" id="modoBtn"></button>' + SAIR_BTN + '</nav>')

# ---------- scripts do Firebase ----------
R('<script>\n', '<script src="vendor/firebase-app-compat.js"></script>\n'
  '<script src="vendor/firebase-auth-compat.js"></script>\n'
  '<script src="vendor/firebase-firestore-compat.js"></script>\n'
  '<script>\nconst FBCFG=' + FBCFG + ';\nwindow.ARQ_CHUNK=true;window.PDFJS_SRC=new URL(\'vendor/pdf.min.mjs\',location.href).href;window.PDFJS_WORKER=new URL(\'vendor/pdf.worker.min.mjs\',location.href).href;\n')

# ---------- boot com Firebase ----------
m = re.search(r'async function boot\(\)\{.*?\n\}\n(?=\n\$\(\'nav\'\))', s, re.S)
assert m, 'boot() não encontrado'
BOOT = r'''async function boot(){
 $('ob').hidden=true;
 firebase.initializeApp(FBCFG);
 const fs=firebase.firestore();
 try{fs.settings({ignoreUndefinedProperties:true,experimentalAutoDetectLongPolling:true,merge:true})}catch{}
 try{await fs.enablePersistence({synchronizeTabs:true})}catch{}
 db=fs;
 const auth=firebase.auth();
 let unsub=[];
 auth.onAuthStateChanged(u=>{
  unsub.forEach(f=>{try{f()}catch{}});unsub=[];
  $('lgAcc').hidden=!u;$('lgAccE').textContent=u?u.email:'';
  if(!u){showLogin(true);return}
  showLogin(false);
  const id=u.uid;mode='db';dataReady=false;
  docRef=db.doc('users/'+id+'/meta/config');
  subPath='users/'+id+'/materias';
  taskPath='users/'+id+'/tarefas';
  faltaPath='users/'+id+'/faltas';
  arqPath='users/'+id+'/arquivos';
  certPath='users/'+id+'/certificados';
  const err=()=>toast('Sem conexão com a sua conta agora. As mudanças sincronizam quando voltar a internet.');
  unsub.push(db.collection(certPath).onSnapshot(snap=>{certs=snap.docs.map(d=>d.data()).filter(c=>c&&c.id&&c.titulo);refreshCerts()},err));
  unsub.push(db.collection(faltaPath).onSnapshot(snap=>{faltas=snap.docs.map(d=>d.data()).filter(f=>f&&f.id&&f.data);refreshTasks()},err));
  unsub.push(db.collection(taskPath).onSnapshot(snap=>{splitTasks(snap.docs.map(d=>d.data()).filter(t=>t&&t.id&&t.titulo&&t.data))},err));
  unsub.push(db.collection(subPath).onSnapshot(snap=>{subs=snap.docs.map(d=>d.data()).filter(m=>m&&m.id&&m.nome);refreshSubs()},err));
  let first=true;
  unsub.push(docRef.onSnapshot(snap=>{
   if(snap.exists){first=false;cfg=snap.data();applyCfg();if(!editing)$('ob').hidden=true}
   else if(first&&!(snap.metadata&&snap.metadata.fromCache)){first=false;openCfg(false)}
  },err));
 });
}
function showLogin(on){
 $('login').hidden=!on;document.body.classList.toggle('lgOn',on);
 if(on){$('ob').hidden=true;setTimeout(()=>{try{$('lgEmail').focus()}catch{}},50)}
}
(()=>{let criar=false;
 const msg={'auth/invalid-email':'Esse email não parece válido.','auth/user-not-found':'Email ou senha incorretos.','auth/wrong-password':'Email ou senha incorretos.','auth/invalid-credential':'Email ou senha incorretos.','auth/invalid-login-credentials':'Email ou senha incorretos.','auth/email-already-in-use':'Já existe uma conta com esse email. Toque em "Já tenho conta".','auth/weak-password':'A senha precisa ter pelo menos 6 caracteres.','auth/too-many-requests':'Muitas tentativas. Espere um pouco e tente de novo.','auth/network-request-failed':'Sem internet. Confira a conexão e tente de novo.','auth/operation-not-allowed':'O login por email ainda não foi ativado no Firebase.'};
 const er=(t,ok)=>{const e=$('lgErr');e.textContent=t||'';e.classList.toggle('lgOk',!!ok)};
 const paint=()=>{$('lgGo').textContent=criar?'Criar conta':'Entrar';$('lgSwap').textContent=criar?'Entrar':'Criar conta';$('lgSwP').textContent=criar?'Já tem uma conta?':'Não tem uma conta?';$('lgForgot').hidden=criar;$('lgPass').autocomplete=criar?'new-password':'current-password';$('lgPass').placeholder=criar?'Mínimo 6 caracteres':'Sua senha';$('lgLead').textContent=criar?'Crie sua conta para começar':'Organize sua rotina de estudos';er('')};
 const POP={ajuda:['Ajuda','Use o mesmo e-mail e senha no celular e no computador: suas tarefas aparecem nos dois. Esqueceu a senha? Toque em "Esqueceu a senha?" e enviamos um link para o seu e-mail.'],sobre:['Sobre','O Planner organiza tarefas, entregas, matérias e faltas da faculdade. Seus dados ficam salvos na sua conta, e só você vê.']};
 const LT=TEMAS.map(t=>[t[0],t[1],t[2]]),LK='planner-login-tema',lgSet=k=>{const L=$('login');if(k&&k!=='rosa')L.dataset.lt=k;else delete L.dataset.lt;try{localStorage.setItem(LK,k)}catch{}};
 try{const k=localStorage.getItem(LK);if(k)lgSet(k)}catch{}
 const tmHtml=()=>{const cur=$('login').dataset.lt||'rosa';return '<div class="lgTm">'+LT.map(([k,n,c])=>`<button type="button" data-lt="${k}" aria-pressed="${k===cur}"><i>${c.map(x=>`<span style="background:${x}"></span>`).join('')}</i>${n}</button>`).join('')+'</div><small>Fica salvo neste aparelho.</small>'};
 document.querySelectorAll('[data-lgp]').forEach(b=>b.onclick=()=>{const k=b.dataset.lgp,p=$('lgPop');if(!p.hidden&&p.dataset.k===k){p.hidden=true;return}p.dataset.k=k;
  if(k==='tema'){$('lgPopT').textContent='Tema da tela de login';$('lgPopX').innerHTML=tmHtml()}else{$('lgPopT').textContent=POP[k][0];$('lgPopX').textContent=POP[k][1]}p.hidden=false});
 $('lgPopX').addEventListener('click',e=>{const b=e.target.closest('[data-lt]');if(!b)return;lgSet(b.dataset.lt);$('lgPopX').innerHTML=tmHtml()});
 $('lgPop').querySelector('button').onclick=()=>{$('lgPop').hidden=true};
 $('lgSwap').onclick=()=>{criar=!criar;paint()};
 $('lgForgot').onclick=async()=>{const em=$('lgEmail').value.trim();if(!em){er('Digite seu e-mail acima e toque de novo em "Esqueceu a senha?".');$('lgEmail').focus();return}
  try{await firebase.auth().sendPasswordResetEmail(em);er('Enviamos um link para redefinir a senha no seu email.',true)}catch(e){er(msg[e.code]||'Não consegui enviar agora. Tente de novo.')}};
 $('lgForm').addEventListener('submit',async e=>{e.preventDefault();const em=$('lgEmail').value.trim(),pw=$('lgPass').value;
  if(!em||!pw){er('Preencha e-mail e senha.');return}
  const b=$('lgGo');b.disabled=true;er('');
  try{if(criar)await firebase.auth().createUserWithEmailAndPassword(em,pw);else await firebase.auth().signInWithEmailAndPassword(em,pw);$('lgPass').value=''}
  catch(x){er(msg[x.code]||'Não deu certo agora. Tente de novo.')}
  finally{b.disabled=false}});
 const sair=async()=>{if(!confirm('Sair da sua conta neste aparelho?'))return;try{await firebase.auth().signOut()}catch{}location.reload()};
 $('sairBtn').onclick=sair;$('sairBtn2').onclick=sair;
 $('lgVerT').textContent=(typeof APPV!=='undefined'?APPV.slice(0,7):'local');$('lgUpd').onclick=()=>{$('lgUpd').textContent='Atualizando…';(window.forcaAtualizar||(()=>location.reload()))()};
})();
'''
s = s[:m.start()] + BOOT + s[m.end():]
import time
BUILD = os.environ.get('GITHUB_SHA', '')[:10] or str(int(time.time()))
AUTO = ("<script>const APPV='" + BUILD + "';\n"
 "if('serviceWorker' in navigator&&location.hostname.endsWith('github.io'))navigator.serviceWorker.register('sw.js').catch(()=>{});\n"
 "(()=>{if(!location.hostname.endsWith('github.io'))return;let busy=false;"
 "const livre=()=>![...document.querySelectorAll('.ob,#sr')].some(e=>!e.hidden&&e.id!=='login')&&!document.activeElement?.matches?.('input,textarea,select');"
 "const chk=async()=>{if(busy||document.hidden)return;busy=true;try{const r=await fetch('version.json?t='+Date.now(),{cache:'no-store'});const j=await r.json();"
 "if(j.v&&j.v!==APPV){if(livre())location.reload();}}catch{}busy=false};"
 "document.addEventListener('visibilitychange',chk);document.addEventListener('resume',chk);addEventListener('focus',chk);addEventListener('online',chk);setInterval(chk,30000);setTimeout(chk,2500)})();"
 "window.forcaAtualizar=async()=>{try{const rs=await navigator.serviceWorker?.getRegistrations?.();for(const r of rs||[])await r.unregister()}catch{}try{for(const k of await caches.keys())await caches.delete(k)}catch{}location.replace(location.pathname+'?v='+Date.now())};"
 "</script>\n</body>")
s = s.replace('</body>', AUTO, 1)

s = s.replace('<title>Painel de estudos</title>', '<title>Planner</title>', 1)

# texto do onboarding
s = s.replace("'Fica salvo só neste navegador.'", "'Fica salvo na sua conta. Só você vê.'")

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(s)
if os.path.isdir(SRC_IMG):
    dst = os.path.join(OUT, 'img')
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(SRC_IMG, dst)
SW = """const C='mp-v2';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
 if(r.method!=='GET'||u.pathname.endsWith('version.json'))return;
 const ok=u.origin===location.origin||/fonts\\.(googleapis|gstatic)\\.com$/.test(u.hostname);if(!ok)return;
 e.respondWith(fetch(r,{cache:'no-cache'}).then(res=>{if(res&&(res.ok||res.type==='opaque')){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match('./index.html'))));
});
"""
open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(SW)
open(os.path.join(OUT, 'version.json'), 'w', encoding='utf-8').write('{"v":"' + BUILD + '"}')
print('ok ->', os.path.join(OUT, 'index.html'))
