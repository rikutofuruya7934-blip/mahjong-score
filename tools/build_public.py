"""スコア帳の index.html から、点数表示だけの公開用ページ（public/index.html）を作る。
Firebaseの読み込み・設定・共用アカウントの情報・メンバー名は一切入れない。"""
import re,sys,pathlib
root=pathlib.Path(__file__).resolve().parent.parent
s=(root/'index.html').read_text(encoding='utf-8')
s=re.sub(r"import \{[^}]*\} from 'https://www\.gstatic\.com[^']*';\n",'',s)
s=re.sub(r"const FIREBASE_CONFIG=\{.*?\};",r"const FIREBASE_CONFIG={apiKey:'__none__'};",s,flags=re.S)
s=re.sub(r"const GROUP_EMAIL='[^']*';[^\n]*","const GROUP_EMAIL='';",s)
s=re.sub(r"const GROUP_UID='[^']*';","const GROUP_UID='__none__';",s)
s=s.replace("const GUEST_ONLY=/[?&]tsumi(\\b|=|$)/.test(location.search)||location.hash==='#tsumi';","const GUEST_ONLY=true;")
assert "const GUEST_ONLY=true;" in s
s=s.replace("<title>麻雀スコア帳</title>","<title>手積み点数表示</title>")
s=s.replace('<link rel="manifest" href="manifest.webmanifest">','<link rel="manifest" href="manifest.webmanifest">')
s=s.replace("</style>","#app{display:none!important}\n</style>",1)
for bad in ['icchoatsumaranke','mahjong-score-dff03','AIzaSy','rikutofuruya','GnzYUokE']:
    assert bad not in s,bad
out=root/'public';out.mkdir(exist_ok=True)
(out/'index.html').write_text(s,encoding='utf-8')
(out/'manifest.webmanifest').write_text('{"name":"手積み点数表示","short_name":"点数表示","start_url":"./","display":"standalone","background_color":"#1d3b1f","theme_color":"#1d3b1f","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"}]}',encoding='utf-8')
import shutil
for f in ['icon-180.png','icon-192.png','icon-512.png']:shutil.copy(root/f,out/f)
shutil.copytree(root/'voice',out/'voice',dirs_exist_ok=True)
(out/'.nojekyll').write_text('')
print('built',out)
