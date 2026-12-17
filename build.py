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
LOGIN_CSS = '''
/* ---- login (versão instalável) ---- */
#login{position:fixed;inset:0;z-index:200;display:grid;place-items:center;padding:24px;background:radial-gradient(circle at 20% 10%,var(--ban2),transparent 55%),radial-gradient(circle at 90% 90%,var(--mint),transparent 50%),var(--bg);overflow:auto}
#login[hidden]{display:none}
#login form{width:100%;max-width:380px;background:var(--sf);border:1px solid var(--line);border-radius:22px;padding:30px 26px 24px;box-shadow:0 18px 50px rgba(0,0,0,.12);display:grid;gap:12px}
#login .lgLogo{width:54px;height:54px;border-radius:16px;background:var(--acc);color:var(--onacc,#fff);display:grid;place-items:center;margin-bottom:4px}
#login .lgLogo svg{width:28px;height:28px}
#login h1{font-family:var(--ft);font-size:28px;line-height:1.15;color:var(--ink);margin:0}
#login p.lead{margin:0 0 6px;color:var(--mute);font-size:15px}
#login label{font-size:13px;font-weight:600;color:var(--soft);margin-top:4px}
#login input{font:inherit;font-size:16px;width:100%;min-height:48px;border:1px solid var(--line2);border-radius:12px;padding:0 14px;background:var(--card);color:var(--txt);box-sizing:border-box}
#login input:focus{outline:2px solid color-mix(in srgb,var(--acc) 40%,transparent);border-color:var(--acc)}
#login .lgBtn{min-height:50px;border:0;border-radius:12px;background:var(--acc);color:var(--onacc,#fff);font:inherit;font-size:16px;font-weight:700;cursor:pointer;margin-top:8px}
#login .lgBtn[disabled]{opacity:.6;cursor:wait}
#login .lgAlt{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-top:4px}
#login .lgAlt button{background:none;border:0;padding:6px 0;font:inherit;font-size:14px;font-weight:600;color:var(--acc);cursor:pointer}
#login .lgErr{min-height:18px;margin:0;color:var(--red);font-size:14px}
#login .lgOk{color:var(--acc)}
#login .lgNote{margin:6px 0 0;font-size:12.5px;color:var(--mute);text-align:center}
'''
R('</style>', LOGIN_CSS + '</style>')

# ---------- HTML da tela de login + botão Sair ----------
LOGIN_HTML = '''<div id="login" hidden>
 <form id="lgForm" novalidate>
  <span class="lgLogo"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 15l2.5 2.5L16 13"/></svg></span>
  <h1 id="lgTit">Entrar</h1>
  <p class="lead" id="lgLead">Use seu email para acessar seu planner em qualquer aparelho.</p>
  <label for="lgEmail">Email</label>
  <input id="lgEmail" type="email" autocomplete="email" inputmode="email" required>
  <label for="lgPass" id="lgPassL">Senha</label>
  <input id="lgPass" type="password" autocomplete="current-password" minlength="6" required>
  <p class="lgErr" id="lgErr" role="alert"></p>
  <button class="lgBtn" id="lgGo" type="submit">Entrar</button>
  <div class="lgAlt"><button type="button" id="lgSwap">Criar conta</button><button type="button" id="lgForgot">Esqueci a senha</button></div>
  <p class="lgNote">Seus dados ficam salvos na sua conta. Só você vê.</p>
 </form>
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
  '<script>\nconst FBCFG=' + FBCFG + ';\n')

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
  if(!u){showLogin(true);return}
  showLogin(false);
  const id=u.uid;mode='db';
  docRef=db.doc('users/'+id+'/meta/config');
  subPath='users/'+id+'/materias';
  taskPath='users/'+id+'/tarefas';
  faltaPath='users/'+id+'/faltas';
  const err=()=>toast('Sem conexão com a sua conta agora. As mudanças sincronizam quando voltar a internet.');
  unsub.push(db.collection(faltaPath).onSnapshot(snap=>{faltas=snap.docs.map(d=>d.data()).filter(f=>f&&f.id&&f.data);refreshTasks()},err));
  unsub.push(db.collection(taskPath).onSnapshot(snap=>{tasks=snap.docs.map(d=>d.data()).filter(t=>t&&t.id&&t.titulo&&t.data);refreshTasks()},err));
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
 const paint=()=>{$('lgTit').textContent=criar?'Criar conta':'Entrar';$('lgGo').textContent=criar?'Criar conta':'Entrar';$('lgSwap').textContent=criar?'Já tenho conta':'Criar conta';$('lgForgot').hidden=criar;$('lgPass').autocomplete=criar?'new-password':'current-password';$('lgPassL').textContent=criar?'Senha (mínimo 6 caracteres)':'Senha';$('lgLead').textContent=criar?'Crie sua conta para salvar seu planner na nuvem.':'Use seu email para acessar seu planner em qualquer aparelho.';er('')};
 $('lgSwap').onclick=()=>{criar=!criar;paint()};
 $('lgForgot').onclick=async()=>{const em=$('lgEmail').value.trim();if(!em){er('Digite seu email acima e toque de novo em "Esqueci a senha".');$('lgEmail').focus();return}
  try{await firebase.auth().sendPasswordResetEmail(em);er('Enviamos um link para redefinir a senha no seu email.',true)}catch(e){er(msg[e.code]||'Não consegui enviar agora. Tente de novo.')}};
 $('lgForm').addEventListener('submit',async e=>{e.preventDefault();const em=$('lgEmail').value.trim(),pw=$('lgPass').value;
  if(!em||!pw){er('Preencha email e senha.');return}
  const b=$('lgGo');b.disabled=true;er('');
  try{if(criar)await firebase.auth().createUserWithEmailAndPassword(em,pw);else await firebase.auth().signInWithEmailAndPassword(em,pw);$('lgPass').value=''}
  catch(x){er(msg[x.code]||'Não deu certo agora. Tente de novo.')}
  finally{b.disabled=false}});
 $('sairBtn').onclick=async()=>{if(!confirm('Sair da sua conta neste aparelho?'))return;try{await firebase.auth().signOut()}catch{}location.reload()};
})();
'''
s = s[:m.start()] + BOOT + s[m.end():]

# texto do onboarding
s = s.replace("'Fica salvo só neste navegador.'", "'Fica salvo na sua conta. Só você vê.'")

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(s)
if os.path.isdir(SRC_IMG):
    dst = os.path.join(OUT, 'img')
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(SRC_IMG, dst)
print('ok ->', os.path.join(OUT, 'index.html'))
