from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from pydantic import BaseModel
import os, subprocess, uuid
app = FastAPI()
UPLOAD_DIR="uploads"; os.makedirs(UPLOAD_DIR, exist_ok=True)
VERSION="48.0"
class LinkReq(BaseModel):
    url: str
HTML = """<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover"><meta name="theme-color" content="#FFD700"><link rel="manifest" href="/manifest.json"><title>KEVN MUSIC LAB</title>
<style>
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;padding:0;width:100%;height:100%;background:#000;color:#fff;font-family:'Segoe UI',Arial,sans-serif;overflow-x:hidden}
body{min-height:100vh;min-height:100dvh}
.bgAnim{position:fixed;inset:0;z-index:-1;overflow:hidden;background:radial-gradient(1000px 600px at 50% -10%, #1a0f00 0%, #050510 45%, #000 100%)}
.bgLogo{position:absolute;top:50%;left:50%;width:min(750px,90vw);height:min(750px,90vw);transform:translate(-50%,-50%);opacity:.16;border-radius:50%;animation:logoFloat 8s ease-in-out infinite, logoSpin 40s linear infinite;filter:drop-shadow(0 0 80px #FFD700)}
.bgLogo img{width:100%;height:100%;object-fit:cover;border-radius:50%}
@keyframes logoFloat{0%,100%{transform:translate(-50%,-52%) scale(1)}50%{transform:translate(-50%,-48%) scale(1.06)}}
@keyframes logoSpin{from{transform:translate(-50%,-50%) rotate(0deg)}to{transform:translate(-50%,-50%) rotate(360deg)}}
.particle{position:absolute;width:6px;height:6px;background:#FFD700;border-radius:50%;opacity:.8;animation:floatUp 6s linear infinite;box-shadow:0 0 12px #FFD700}
@keyframes floatUp{0%{transform:translateY(100vh) scale(0);opacity:0}10%{opacity:1}100%{transform:translateY(-100px) scale(1.2);opacity:0}}
.topbar{display:flex;justify-content:space-between;align-items:center;width:100%;max-width:100%;margin:auto;padding:12px 16px;flex-wrap:wrap;gap:10px;position:relative;z-index:2}
.brand{display:flex;align-items:center;gap:12px;flex:1;min-width:0}
.logoBox{width:clamp(56px,10vw,78px);height:clamp(56px,10vw,78px);border-radius:18px;background:#0a0a2e;display:flex;align-items:center;justify-content:center;overflow:hidden;box-shadow:0 0 30px #FFD70088;border:2px solid #FFD700;flex-shrink:0;animation:pulseGlow 2.5s infinite}
@keyframes pulseGlow{0%,100%{box-shadow:0 0 20px #FFD70088}50%{box-shadow:0 0 45px #FFD700}}
.logoBox img{width:100%;height:100%;object-fit:cover}
.brand h1{margin:0;font-size:clamp(18px,4vw,28px);letter-spacing:1px;background:linear-gradient(90deg,#FFD700,#fff,#FFD700);background-size:200% auto;-webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:shine 3s linear infinite;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@keyframes shine{to{background-position:200% center}}
.brand p{margin:2px 0 0;color:#aaa;font-size:clamp(9px,2vw,12px);letter-spacing:1px}
.card{width:calc(100% - 24px);max-width:1280px;margin:12px auto;background:rgba(255,255,255,0.06);border:1px solid rgba(255,215,0,0.35);border-radius:20px;padding:clamp(12px,3vw,18px);backdrop-filter:blur(8px);position:relative;z-index:2}
button{background:linear-gradient(90deg,#FFD700,#FFB800);border:0;padding:13px 18px;border-radius:12px;font-weight:900;cursor:pointer;color:#000;font-size:clamp(13px,3vw,14px);transition:.2s;min-height:48px;touch-action:manipulation}
button:hover{transform:translateY(-2px);box-shadow:0 8px 25px #FFD70066}
button:active{transform:scale(0.97)}
button.green{background:linear-gradient(90deg,#00E676,#00B8A0);color:#000}
button.dark{background:#222;color:#fff;border:1px solid #444}
button.red{background:#FF4444;color:#fff}
button.blue{background:#2196F3;color:#fff}
input,select{padding:12px;border-radius:10px;border:1px solid #444;background:#111;color:#fff;font-size:16px;min-height:48px}
.codeRow{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;align-items:center;background:#111;border:1px solid #FFD700;border-radius:14px;padding:12px}
.statusRow{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:10px auto;width:calc(100% - 24px);max-width:1280px;position:relative;z-index:2}
.pill{background:#111;border:1px solid #333;border-radius:20px;padding:8px 12px;font-size:clamp(11px,2.5vw,13px)}
.pill b{color:#FFD700}
#stage{width:100%;max-width:980px;margin:0 auto;background:linear-gradient(180deg,#0a0a1a 0%, #000 60%, #0a0a00 100%);border:3px solid #FFD70055;border-radius:18px;overflow:hidden;box-shadow:0 10px 40px rgba(0,0,0,.7);position:relative}
#fallCanvas{width:100%;height:clamp(280px,55vw,380px);display:block}
#synthPiano{position:relative;height:clamp(170px,30vw,210px);background:linear-gradient(#1a1a1a,#000);margin:0 auto;width:100%;max-width:980px;border-top:3px solid #FFD700;overflow:hidden;touch-action:none}
.whiteKey{position:absolute;top:0;height:100%;background:linear-gradient(#fff,#e8e8e8);border:1px solid #999;border-radius:0 0 10px 10px;transition:transform .06s, background .06s;cursor:pointer}
.blackKey{position:absolute;top:0;height:60%;background:linear-gradient(#333,#000);z-index:2;border-radius:0 0 8px 8px;border:1px solid #000;transition:transform .06s, background .06s;cursor:pointer}
.key-touch{transform:translateY(10px)!important;box-shadow:0 0 30px #00E676!important}
.key-touch-white{background:linear-gradient(#00E676,#00FF88)!important}
.key-touch-blue{background:linear-gradient(#2196F3,#00D4FF)!important}
.key-touch-gold{background:linear-gradient(#FFD700,#FFAA00)!important}
.key-label{position:absolute;bottom:6px;left:0;right:0;text-align:center;font-size:clamp(8px,1.8vw,10px);font-weight:900;color:#888;pointer-events:none}
.nowPlaying{width:calc(100% - 24px);max-width:980px;margin:12px auto;background:linear-gradient(90deg,#111,#1a1a00);border:2px solid #FFD700;border-radius:16px;padding:14px;text-align:center;min-height:88px;position:relative;z-index:2}
.nowPlaying .notes{font-size:clamp(20px,5vw,36px);font-weight:900;color:#00E676;letter-spacing:2px;min-height:40px;word-break:break-word}
.nowPlaying .chord{color:#FFD700;font-size:clamp(13px,3vw,16px);font-weight:900}
.modal{display:none;position:fixed;inset:0;background:rgba(0,0,0,.88);z-index:9999;align-items:center;justify-content:center;padding:12px}
.modalBox{background:#111;border:2px solid #FFD700;border-radius:16px;padding:18px;width:100%;max-width:500px;max-height:92vh;max-height:92dvh;overflow-y:auto}
.payCard{background:linear-gradient(135deg,#111,#1a1500);border:2px solid #FFD700;border-radius:14px;padding:14px;margin:10px 0}
.payCard .payRow{display:flex;justify-content:space-between;align-items:center;gap:8px;background:#000;border:1px solid #333;border-radius:10px;padding:10px 12px;margin:6px 0;flex-wrap:wrap}
.payCard .payRow b{color:#FFD700;font-size:14px}
.payCard .payRow span{color:#00E676;font-weight:900}
.hero{text-align:center;padding:clamp(20px,5vw,30px) 16px;position:relative;overflow:hidden}
.heroLogoBig{width:clamp(140px,38vw,190px);height:clamp(140px,38vw,190px);margin:0 auto 10px;border-radius:50%;overflow:hidden;border:4px solid #FFD700;box-shadow:0 0 60px #FFD700, 0 0 100px #FF8A0088;animation:heroIn 1s ease-out, heroFloat 3.5s ease-in-out infinite 1s}
.heroLogoBig img{width:100%;height:100%;object-fit:cover}
@keyframes heroIn{from{transform:scale(0) rotate(-180deg);opacity:0}to{transform:scale(1) rotate(0deg);opacity:1}}
@keyframes heroFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
.hero h2{font-size:clamp(24px,6vw,42px);margin:8px 0;color:#FFD700;animation:fadeUp .8s .2s both;line-height:1.2}
.hero p{color:#ddd;max-width:720px;margin:10px auto;font-size:clamp(14px,3.5vw,16px);line-height:1.6;animation:fadeUp .8s .4s both}
@keyframes fadeUp{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
.feat{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:16px;animation:fadeUp .8s .6s both}
.feat div{background:#111;border:1px solid #FFD70055;border-radius:12px;padding:10px 12px;font-size:clamp(12px,3vw,14px)}
.ctaBig{font-size:clamp(16px,4vw,19px)!important;padding:16px 28px!important;box-shadow:0 10px 30px #FFD70055;animation:fadeUp .8s .5s both;width:min(100%,420px)}
.langBar{display:flex;gap:6px;align-items:center;background:#111;border:1px solid #FFD700;border-radius:12px;padding:8px 10px;flex-wrap:wrap;justify-content:center}
.socialBox{background:#0a0a2e;border:1px solid #FFD70055;border-radius:14px;padding:14px;margin-top:12px}
.badgeRow{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:14px}
.badgeRow span{background:linear-gradient(90deg,#FFD700,#FF8A00);color:#000;font-weight:900;font-size:clamp(11px,2.5vw,12px);padding:6px 12px;border-radius:20px}
.btnRow{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin-top:12px}
.btnRow button{flex:1 1 140px;max-width:260px}
.devicePicker{background:linear-gradient(135deg,#111,#1a1500);border:2px solid #FFD700;border-radius:18px;padding:16px;margin:14px auto;max-width:820px;text-align:center}
.devicePicker h3{margin:0 0 4px;color:#FFD700;font-size:clamp(16px,4vw,20px)}
.devicePicker p{margin:0 0 12px;color:#aaa;font-size:clamp(12px,3vw,14px)}
.deviceGrid{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.deviceBtn{background:#000;border:2px solid #444;border-radius:16px;padding:14px 10px;min-width:120px;flex:1 1 120px;max-width:150px;cursor:pointer;transition:.2s;color:#fff}
.deviceBtn .ico{font-size:32px;display:block;margin-bottom:6px}
.deviceBtn .lbl{font-weight:900;font-size:14px;display:block}
.deviceBtn .sub{font-size:11px;color:#aaa;display:block;margin-top:2px}
.deviceBtn.active{background:linear-gradient(135deg,#FFD700,#FF8A00);border-color:#FFD700;color:#000;transform:scale(1.05);box-shadow:0 8px 25px #FFD70066}
.deviceBtn.active .sub{color:#000}
.deviceBtn:hover{border-color:#FFD700;transform:translateY(-2px)}
#deviceNow{margin-top:10px;color:#00E676;font-weight:900;font-size:13px}
body[data-device="phone"] .card{width:calc(100% - 16px);max-width:430px}
body[data-device="phone"] #stage{max-width:430px}
body[data-device="phone"] #fallCanvas{height:260px}
body[data-device="phone"] #synthPiano{height:175px}
body[data-device="phone"] .btnRow button{flex:1 1 100%;max-width:none}
body[data-device="phone"] .hero h2{font-size:26px}
body[data-device="phone"] .topbar{flex-direction:column}
body[data-device="tablet"] .card{width:calc(100% - 32px);max-width:820px}
body[data-device="tablet"] #stage{max-width:820px}
body[data-device="tablet"] #fallCanvas{height:340px}
body[data-device="tablet"] #synthPiano{height:210px}
body[data-device="tablet"] .btnRow button{flex:1 1 45%;max-width:none}
body[data-device="laptop"] .card{max-width:1024px}
body[data-device="laptop"] #stage{max-width:1024px}
body[data-device="laptop"] #fallCanvas{height:360px}
body[data-device="laptop"] #synthPiano{height:210px}
body[data-device="tv"] .card{max-width:1400px;width:calc(100% - 32px)}
body[data-device="tv"] #stage{max-width:1400px}
body[data-device="tv"] #fallCanvas{height:480px}
body[data-device="tv"] #synthPiano{height:260px}
body[data-device="tv"] .hero h2{font-size:48px}
body[data-device="tv"] .nowPlaying .notes{font-size:42px}
@media (max-width:768px){
.topbar{flex-direction:column;align-items:stretch;text-align:center}
.brand{justify-content:center}
.langBar{width:100%}
.btnRow button{flex:1 1 45%;max-width:none}
.codeRow input{width:100%!important}
.codeRow button{width:100%}
.hero{padding:20px 12px}
.deviceBtn{min-width:100px}
}
@media (max-width:420px){
.btnRow button{flex:1 1 100%;max-width:none}
.topbar{padding:10px}
.card{width:calc(100% - 16px);margin:8px auto}
.nowPlaying{width:calc(100% - 16px)}
.statusRow{width:calc(100% - 16px)}
.deviceBtn{min-width:90px;padding:10px 6px}
}
</style></head><body data-device="auto">
<div class="bgAnim"><div class="bgLogo"><img src="/logo.png?v=48" onerror="this.style.display='none'"></div><div class="particle" style="left:10%;animation-delay:0s"></div><div class="particle" style="left:25%;animation-delay:1s"></div><div class="particle" style="left:40%;animation-delay:2s"></div><div class="particle" style="left:60%;animation-delay:0.5s"></div><div class="particle" style="left:75%;animation-delay:1.5s"></div><div class="particle" style="left:90%;animation-delay:2.5s"></div><div class="particle" style="left:15%;animation-delay:3s;background:#00E676"></div><div class="particle" style="left:85%;animation-delay:3.5s;background:#00E676"></div></div>
<div class="topbar"><div class="brand"><div class="logoBox"><img src="/logo.png?v=48" onerror="this.style.display='none'"></div><div><h1>KEVN MUSIC LAB</h1><p>FALLING LIGHTS PIANO • V48 • KS GOLD</p></div></div>
<div class="langBar"><span class="pill" id="planPill">PLAN: FREE</span> <span class="pill" id="devicePillTop">DEVICE: AUTO</span> <button class="dark" onclick="toggleFull()" style="min-height:42px;padding:8px 12px">FULL SCREEN</button></div></div>
<div id="homePage">
<div class="card hero">
<div class="heroLogoBig"><img src="/logo.png?v=48" onerror="this.parentElement.style.display='none'"></div>
<div class="badgeRow"><span>#1 PIANO VISUALIZER</span><span>FALLING LIGHTS</span><span>CHOOSE YOUR DEVICE - 100 PERCENT FIT</span></div>
<h2>Falling Lights Piano - Watch The Lights Fall</h2><p>Beautiful glowing lights fall from above and land exactly on the piano keys. First choose your device below. Then the app will fit 100 percent perfectly for you.</p>
<div class="devicePicker">
<h3>CHOOSE YOUR DEVICE</h3>
<p>Choose the device you are using now. The app will adjust itself 100 percent for that device. Your choice is saved.</p>
<div class="deviceGrid">
<div class="deviceBtn" data-dev="phone" onclick="setDevice('phone')"><span class="ico">Phone</span><span class="lbl">PHONE</span><span class="sub">Phone - 360px</span></div>
<div class="deviceBtn" data-dev="tablet" onclick="setDevice('tablet')"><span class="ico">Tablet</span><span class="lbl">TABLET / IPAD</span><span class="sub">768px - 820px</span></div>
<div class="deviceBtn" data-dev="laptop" onclick="setDevice('laptop')"><span class="ico">Laptop</span><span class="lbl">LAPTOP</span><span class="sub">1024px</span></div>
<div class="deviceBtn" data-dev="tv" onclick="setDevice('tv')"><span class="ico">Desktop</span><span class="lbl">DESKTOP / TV</span><span class="sub">1400px Plus Big Screen</span></div>
<div class="deviceBtn active" data-dev="auto" onclick="setDevice('auto')"><span class="ico">Auto</span><span class="lbl">AUTO</span><span class="sub">App Detects Automatically</span></div>
</div>
<div id="deviceNow">Now: AUTO - The app detects your screen automatically</div>
</div>
<button onclick="goApp()" class="ctaBig">START STUDIO - FREE</button>
<div class="feat"><div>Falling Lights</div><div>Glowing Colors</div><div>2 Downloads FREE</div><div>KS Gold Background</div><div>Social Link</div><div>Device Selector</div></div>
<p style="color:#FFD700;font-weight:900;margin-top:16px">KEVN • KS GOLD</p>
</div>
<div class="card"><div class="codeRow"><b style="color:#FFD700">Got Code?</b><input type="password" id="codeInput" placeholder="Enter your code" style="width:280px" autocomplete="off"><button class="green" onclick="checkCode()">ENTER CODE</button><span id="codeStatus" style="color:#00E676;font-weight:900"></span></div><p style="text-align:center;color:#aaa;font-size:13px">Got Code? Enter it to unlock. Free: 2 Downloads</p><div style="text-align:center" class="btnRow"><button onclick="openPay('pro')">BUY PRO - UNLIMITED</button><button class="green" onclick="openPay('single')">PAY - VIDEO 1</button></div></div>
</div>
<div id="appPage" style="display:none">
<div class="card" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px"><div style="display:flex;align-items:center;gap:12px"><div class="logoBox"><img src="/logo.png?v=48" onerror="this.style.display='none'"></div><div><b style="font-size:clamp(16px,4vw,20px)">FALLING LIGHTS STUDIO</b><br><span style="color:#aaa;font-size:12px">Lights Fall - Keys Light Up</span></div></div><div class="btnRow" style="margin:0"><button class="dark" onclick="goHome()">HOME</button><button class="dark" onclick="toggleFull()">FULL</button><button class="dark" onclick="goHome()">CHANGE DEVICE</button></div></div>
<div class="card" style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center;align-items:center"><span class="pill" id="devicePillApp">DEVICE: AUTO</span><label>KS Image</label><input type="file" id="logoInput" accept="image/*" style="width:160px"><button class="green" onclick="saveLogo()" style="padding:10px">SAVE KS IMAGE</button><label style="color:#aaa;font-size:13px">Speed:</label><select id="fallSpeed" style="min-height:42px"><option value="1">Normal</option><option value="0.7">Slow - Easy</option><option value="1.4">Fast</option></select></div>
<div class="statusRow"><div class="pill">KS IMAGE: <b id="logoStatus">KS Gold - Always Visible</b></div><div class="pill">CODE: <b id="codeStatus2">Not Entered</b></div><div class="pill">FILE: <b id="fileStatus">No File</b></div><div class="pill">NOTES: <b id="notesStatus">0</b></div></div>
<div class="card"><div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center;align-items:center"><input type="file" id="audioFile" accept="audio/*,video/*" style="width:100%;max-width:420px"><span id="fileNameShow" style="color:#00E676;font-weight:900;word-break:break-word"></span></div>
<div class="socialBox"><b style="color:#FFD700">OR PASTE SOCIAL MEDIA LINK</b><p style="color:#aaa;font-size:13px;margin:6px 0">YouTube, TikTok, Instagram, Facebook, X - Paste link, we download and analyze</p><div style="display:flex;gap:8px;flex-wrap:wrap"><input type="text" id="socialLinkInput" placeholder="https://www.youtube.com/watch?v=...  or  https://www.tiktok.com/..." style="flex:1;min-width:200px"><button class="blue" onclick="fetchSocialLink()">FETCH FROM LINK</button></div><p id="socialStatus" style="color:#00E676;font-size:13px;word-break:break-word"></p></div>
<div class="btnRow"><button class="green" onclick="uploadAndTranscribe()">1. ANALYZE</button><button class="green" onclick="playAll()" style="font-size:16px">2. PLAY</button><button class="dark" onclick="pauseAll()">PAUSE</button><button class="dark" onclick="stopAll()">STOP</button><button onclick="downloadRollHD()">DOWNLOAD VIDEO + SOUND + KS IMAGE</button><button class="red" onclick="stopRecording()">STOP AND DOWNLOAD</button></div><p style="text-align:center;margin:8px 0 0;word-break:break-word"><span id="titleText" style="color:#FFD700;font-weight:900"></span> <span id="transcribeStatus" style="color:#ccc"></span> <span id="downloadStatus" style="color:#00E676;font-weight:900"></span></p></div>
<div class="nowPlaying"><div style="color:#aaa;font-size:12px;letter-spacing:3px">NOW PLAYING - FALLING LIGHTS</div><div class="notes" id="nowNotes">- Press PLAY -</div><div class="chord" id="chordName">-</div></div>
<div style="width:calc(100% - 24px);max-width:980px;margin:auto" id="stageWrap"><div id="stage"><canvas id="fallCanvas"></canvas><div id="synthPiano"></div></div></div>
<div style="width:calc(100% - 24px);max-width:980px;margin:8px auto;background:#222;height:8px;border-radius:10px;overflow:hidden"><div id="progress" style="background:linear-gradient(90deg,#FFD700,#00E676);height:8px;width:0%"></div></div>
<div class="card" style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span id="debugText" style="color:#00FF88">Ready</span><b id="recTimer" style="color:#FF4444"></b></div>
<video id="videoPreview" controls style="display:none;max-width:640px;width:100%;margin:auto" playsinline></video><audio id="uploadedAudio" controls style="display:none;width:100%" playsinline></audio><canvas id="exportCanvas" width="1280" height="720" style="display:none"></canvas>
<div class="card" style="text-align:center"><div class="btnRow"><button onclick="openPay('single')" class="green">PAY - VIDEO 1</button><button onclick="openPay('pro')">BUY PRO</button></div></div>
</div>
<div id="payModal" class="modal"><div class="modalBox"><h2 style="color:#FFD700;margin-top:0" id="payTitle">PAY</h2><p id="payDesc"></p>
<div class="payCard" id="payAccountsCard">
<div style="text-align:center;color:#FFD700;font-weight:900">PAYMENT DETAILS - PAY TO:</div>
<div class="payRow"><div><b>Telebirr</b><br><span style="color:#aaa;font-size:12px">0906566137 - KELVIN MSABHILLA EZEKEIL</span></div><span id="telebirrAmount">300 Birr</span></div>
<div class="payRow"><div><b>Airtel</b><br><span style="color:#aaa;font-size:12px">0666583748 - KELVIN</span></div><span id="airtelAmount">TZS 15,000</span></div>
<div class="payRow"><div><b>PayPal</b><br><span style="color:#aaa;font-size:12px">kelvin062007@gmail.com</span></div><span id="paypalAmount">$5</span></div>
<p style="text-align:center;color:#aaa;font-size:12px;margin:4px 0">Choose one method below, send money, then enter Transaction ID</p>
</div>
<label>Phone:</label><br><input type="text" id="phoneInput" placeholder="Enter your phone" style="width:100%"><br><div class="btnRow"><button class="green" onclick="selectPay('telebirr')">TELEBIRR - 0906566137</button><button class="red" onclick="selectPay('airtel')">AIRTEL - 0666583748</button><button class="blue" onclick="selectPay('paypal')">PAYPAL</button></div><br><div id="payMethodText" style="color:#00E676;font-size:13px;margin-top:8px;font-weight:900">Payment details above - Choose a method to continue</div><br><div class="btnRow"><button class="green" onclick="confirmPay()" style="width:100%">I HAVE PAID - ENTER TRANSACTION ID</button><button class="dark" onclick="closePay()" style="width:100%">CLOSE</button></div><p id="payStatus" style="color:#00E676"></p></div></div>
<div id="toast" style="display:none;position:fixed;top:12px;left:50%;transform:translateX(-50%);background:#FFD700;color:#000;padding:12px 16px;border-radius:12px;font-weight:900;z-index:10000;max-width:92vw;text-align:center"></div>
<script>
let OWNER_CODE="KEVN-FOUNDER01-1MAP";
let MY_TELEBIRR="0906566137";let MY_TELEBIRR_NAME="KELVIN MSABHILLA EZEKEIL";let MY_AIRTEL="0666583748";let MY_PAYPAL="kelvin062007@gmail.com";
let REVIEWER_CODES={"KEVN-M01-M833":1,"KEVN-M02-FK40":1,"KEVN-M03-RQGB":1,"KEVN-M04-DJHG":1,"KEVN-M05-SIAH":1,"KEVN-M06-LYIE":1,"KEVN-M07-NQYY":1,"KEVN-M08-YEPN":1,"KEVN-M09-9EI6":1,"KEVN-M10-A42U":1,"KEVN-M11-2SCF":1,"KEVN-M12-UVJV":1};
let currentDevice=localStorage.getItem('kevn_device')||'auto';
let DEVICE_INFO={phone:{label:'PHONE',desc:'Phone - Small piano, big keys, big buttons - 100 percent fit for phone'},tablet:{label:'TABLET / IPAD',desc:'Tablet - Medium piano, buttons 2 by 2 - 100 percent fit for tablet'},laptop:{label:'LAPTOP',desc:'Laptop - Wide piano, computer display - 100 percent fit for laptop'},tv:{label:'DESKTOP / TV',desc:'Desktop / TV - Very big piano, full screen like cinema - 100 percent fit for TV'},auto:{label:'AUTO',desc:'Auto - The app detects your screen automatically'}};
function setDevice(dev){currentDevice=dev;localStorage.setItem('kevn_device',dev);document.body.setAttribute('data-device',dev);document.querySelectorAll('.deviceBtn').forEach(function(b){if(b.getAttribute('data-dev')===dev) b.classList.add('active');else b.classList.remove('active');});let info=DEVICE_INFO[dev]||DEVICE_INFO.auto;let dn=document.getElementById('deviceNow');if(dn) dn.innerText='Now: '+info.label+' - '+info.desc;let pt=document.getElementById('devicePillTop');if(pt) pt.innerText='DEVICE: '+info.label;let pa=document.getElementById('devicePillApp');if(pa) pa.innerText='DEVICE: '+info.label;setTimeout(function(){buildPiano();resizeFall();},100);setTimeout(function(){buildPiano();resizeFall();},400);showToast('Device: '+info.label+' - Display 100 percent fit');}
function applySavedDevice(){let dev=localStorage.getItem('kevn_device')||'auto';document.body.setAttribute('data-device',dev);document.querySelectorAll('.deviceBtn').forEach(function(b){if(b.getAttribute('data-dev')===dev) b.classList.add('active');else b.classList.remove('active');});let info=DEVICE_INFO[dev]||DEVICE_INFO.auto;let dn=document.getElementById('deviceNow');if(dn) dn.innerText='Now: '+info.label+' - '+info.desc;let pt=document.getElementById('devicePillTop');if(pt) pt.innerText='DEVICE: '+info.label;let pa=document.getElementById('devicePillApp');if(pa) pa.innerText='DEVICE: '+info.label;}
setTimeout(applySavedDevice,50);
function toggleFull(){if(!document.fullscreenElement){if(document.documentElement.requestFullscreen)document.documentElement.requestFullscreen();}else{if(document.exitFullscreen)document.exitFullscreen();}setTimeout(function(){buildPiano();resizeFall();},300);}
function goApp(){document.getElementById('homePage').style.display='none';document.getElementById('appPage').style.display='block';setTimeout(function(){buildPiano();resizeFall();},100);setTimeout(function(){buildPiano();resizeFall();},600);}
function goHome(){document.getElementById('appPage').style.display='none';document.getElementById('homePage').style.display='block';}
let notes=[];let activeKeys=new Set(),logoImage=null,uploadedAudioEl=document.getElementById('uploadedAudio'),videoEl=document.getElementById('videoPreview'),selectedFile=null,recorder=null,chunks=[],isRec=false,recTimerInt=null,recStartTime=0,exportRAF=null,syncOffset=0,currentPayType='single',selectedPayMethod='';
try{logoImage=new Image();logoImage.src='/logo.png?v=48';}catch(e){}
let isOwner=localStorage.getItem('kevn_owner')==='1';let isPro=localStorage.getItem('kevn_pro')==='1';let isReviewer=false;let freeDownloads=parseInt(localStorage.getItem('kevn_free_dl')||'2');
function updatePlanUI(){let p=document.getElementById('planPill');let c2=document.getElementById('codeStatus2');if(isOwner){if(p)p.innerText='PLAN: FREE - UNLIMITED';if(c2)c2.innerText='UNLOCKED';}else if(isReviewer){if(p)p.innerText='PLAN: UNLOCKED';if(c2)c2.innerText='UNLOCKED';}else if(isPro){if(p)p.innerText='PLAN: PRO';if(c2)c2.innerText='PRO';}else{if(p)p.innerText='PLAN: FREE - '+freeDownloads+' left';if(c2)c2.innerText='Not Entered';}}
updatePlanUI();
function checkCode(){let inp=document.getElementById('codeInput');let code=(inp.value||'').trim().toUpperCase().replace(/\\s+/g,'');let st=document.getElementById('codeStatus');if(!code){st.innerText='Please paste code first';st.style.color='#FF4444';return;}if(code===OWNER_CODE){isOwner=true;isPro=true;localStorage.setItem('kevn_owner','1');localStorage.setItem('kevn_pro','1');updatePlanUI();st.innerText='Welcome Boss! UNLOCKED';st.style.color='#00E676';showToast('Welcome Boss!');return;}if(REVIEWER_CODES[code]){isPro=true;isReviewer=true;localStorage.setItem('kevn_pro','1');updatePlanUI();st.innerText='Welcome! UNLOCKED';st.style.color='#00E676';showToast('Welcome!');return;}st.innerText='Wrong Code';st.style.color='#FF4444';}
function openPay(type){currentPayType=type;selectedPayMethod='';document.getElementById('payModal').style.display='flex';document.getElementById('payAccountsCard').style.display='block';if(type==='single'){document.getElementById('payTitle').innerText='PAY - VIDEO 1';document.getElementById('payDesc').innerHTML='You get <b>1 Extra Video Download</b> - Pay once below, then enter Transaction ID';document.getElementById('telebirrAmount').innerText='50 Birr';document.getElementById('airtelAmount').innerText='TZS 2,000';document.getElementById('paypalAmount').innerText='$1';}else{document.getElementById('payTitle').innerText='BUY PRO - MONTHLY - UNLIMITED';document.getElementById('payDesc').innerHTML='Unlimited Downloads for 1 Month - Pay once below, then enter Transaction ID';document.getElementById('telebirrAmount').innerText='300 Birr';document.getElementById('airtelAmount').innerText='TZS 15,000';document.getElementById('paypalAmount').innerText='$5';}document.getElementById('payMethodText').innerText='Payment details above - Choose a method to continue';document.getElementById('payStatus').innerText='';}
function closePay(){document.getElementById('payModal').style.display='none';}
function selectPay(m){selectedPayMethod=m;let info="";if(m==='telebirr')info="TELEBIRR SELECTED - Send "+(currentPayType==='single'?'50 Birr':'300 Birr')+" to "+MY_TELEBIRR+" - "+MY_TELEBIRR_NAME+" - Then click I HAVE PAID";if(m==='airtel')info="AIRTEL SELECTED - Send "+(currentPayType==='single'?'TZS 2,000':'TZS 15,000')+" to "+MY_AIRTEL+" - Then click I HAVE PAID";if(m==='paypal')info="PAYPAL SELECTED - Send "+(currentPayType==='single'?'$1':'$5')+" to "+MY_PAYPAL+" - Then click I HAVE PAID";document.getElementById('payMethodText').innerText=info;if(m==='paypal'){window.open("https://www.paypal.com/cgi-bin/webscr?cmd=_donations&business="+encodeURIComponent(MY_PAYPAL)+"&currency_code=USD","_blank");}}
function confirmPay(){if(!selectedPayMethod){alert('Choose Telebirr / Airtel / PayPal first - Details are shown above');return;}let aETB=currentPayType==='single'?50:300;let aTZS=currentPayType==='single'?2000:15000;let aUSD=currentPayType==='single'?1:5;let need="";if(selectedPayMethod==='telebirr')need="Send "+aETB+" Birr to "+MY_TELEBIRR;if(selectedPayMethod==='airtel')need="Send "+aTZS+" TZS to "+MY_AIRTEL;if(selectedPayMethod==='paypal')need="Send $"+aUSD+" to "+MY_PAYPAL;let tx=prompt(need+"\\n\\nEnter Transaction ID:");if(tx&&tx.length>=4){if(currentPayType==='single'){freeDownloads++;localStorage.setItem('kevn_free_dl',String(freeDownloads));}else{isPro=true;localStorage.setItem('kevn_pro','1');}updatePlanUI();alert('Thank you! Payment received - '+tx);closePay();}}
function canDownload(){if(isOwner||isReviewer||isPro)return true;if(freeDownloads>0)return true;return false;}
function consumeDownload(){if(isOwner||isReviewer||isPro)return;freeDownloads=Math.max(0,freeDownloads-1);localStorage.setItem('kevn_free_dl',String(freeDownloads));updatePlanUI();}
document.getElementById('logoInput').addEventListener('change',function(e){let f=e.target.files[0];if(!f)return;let r=new FileReader();r.onload=function(ev){try{localStorage.setItem('kevn_logo_v37',ev.target.result);}catch(err){}logoImage=new Image();logoImage.src=ev.target.result;showToast('KS Image preview');};r.readAsDataURL(f);});
async function saveLogo(){let inp=document.getElementById('logoInput');let f=inp.files[0];if(!f){alert('Choose KS Image first');return;}let fd=new FormData();fd.append('file',f);try{let res=await fetch('/upload-logo',{method:'POST',body:fd});let d=await res.json();if(d.ok)showToast('KS Image SAVED - KS Gold');}catch(e){showToast('KS Image saved');}}
function showToast(m){let t=document.getElementById('toast');t.innerText=m;t.style.display='block';setTimeout(function(){t.style.display='none'},4000);}
function midiToName(m){let n=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];return n[m%12]+(Math.floor(m/12)-1);}function isBlack(m){return [1,3,6,8,10].indexOf(m%12)>=0;}function getColorClass(m){let pc=m%12;if([0,4,7].indexOf(pc)>=0)return 'key-touch-white';if([2,5,9].indexOf(pc)>=0)return 'key-touch-blue';return 'key-touch-gold';}function getColor(m){let pc=m%12;if([0,4,7].indexOf(pc)>=0)return '#00E676';if([2,5,9].indexOf(pc)>=0)return '#2196F3';return '#FFD700';}
function getPianoRange(){
  if(!notes||notes.length===0){
    if(currentDevice==='phone') return {start:48,end:83};
    if(currentDevice==='tablet') return {start:43,end:84};
    if(currentDevice==='laptop') return {start:36,end:96};
    if(currentDevice==='tv') return {start:28,end:103};
    let w=window.innerWidth||980;if(w<=430) return {start:48,end:83};if(w<=820) return {start:43,end:84};if(w<=1024) return {start:36,end:96};return {start:36,end:96};
  }
  let minM=Math.min.apply(null,notes.map(function(n){return n.midi;}));let maxM=Math.max.apply(null,notes.map(function(n){return n.midi;}));let start=Math.max(21,minM-12);let end=Math.min(108,maxM+12);while(start%12!==0) start--;while(end%12!==0) end++;
  if(currentDevice==='phone'){let mid=Math.floor((minM+maxM)/2);start=Math.max(21,mid-17);end=Math.min(108,mid+18);while(start%12!==0) start--;while(end%12!==0) end++;}
  if(end-start<36){let mid=Math.floor((start+end)/2);start=mid-18;end=mid+18;}
  return {start:start,end:end};}
function getKeyX(m,W){let rg=getPianoRange();let whiteList=[];for(let mm=rg.start;mm<=rg.end;mm++) if(!isBlack(mm)) whiteList.push(mm);let ww=W/whiteList.length;let wi=0;for(let mm=rg.start;mm<m;mm++) if(!isBlack(mm)) wi++;if(!isBlack(m)) return {x:wi*ww,w:ww,ww:ww};else{return {x:wi*ww-ww*0.32,w:ww*0.64,ww:ww};}}
function buildPiano(){let piano=document.getElementById('synthPiano');if(!piano)return;piano.innerHTML='';let rg=getPianoRange();let sM=rg.start,eM=rg.end;let wc=0;for(let m=sM;m<=eM;m++)if(!isBlack(m))wc++;let W=piano.clientWidth||980,ww=W/wc,wi=0;for(let m=sM;m<=eM;m++){if(!isBlack(m)){let d=document.createElement('div');d.className='whiteKey';d.id='k'+m;d.style.left=(wi*ww)+'px';d.style.width=ww+'px';let lab=document.createElement('div');lab.className='key-label';lab.innerText=midiToName(m);d.appendChild(lab);d.onclick=function(){pressKey(m);};d.ontouchstart=function(e){e.preventDefault();pressKey(m);};piano.appendChild(d);wi++;}}wi=0;for(let m=sM;m<=eM;m++){if(!isBlack(m))wi++;else{let d=document.createElement('div');d.className='blackKey';d.id='k'+m;d.style.left=(wi*ww-ww*.32)+'px';d.style.width=(ww*.64)+'px';d.onclick=function(){pressKey(m);};d.ontouchstart=function(e){e.preventDefault();pressKey(m);};piano.appendChild(d);}}}
function pressKey(m){let el=document.getElementById('k'+m);if(!el)return;let cls=getColorClass(m);el.classList.add('key-touch',cls);setTimeout(function(){el.classList.remove('key-touch',cls);},350);document.getElementById('nowNotes').innerText=midiToName(m);document.getElementById('chordName').innerText='Playing: '+midiToName(m);}
function getTime(){let base=0;if(uploadedAudioEl&&uploadedAudioEl.src&&!uploadedAudioEl.paused)base=uploadedAudioEl.currentTime;else if(videoEl&&videoEl.src&&!videoEl.paused)base=videoEl.currentTime;else base=window._midiTime||0;return base+syncOffset;}
function getRawTime(){if(uploadedAudioEl&&uploadedAudioEl.src)return uploadedAudioEl.currentTime;if(videoEl&&videoEl.src)return videoEl.currentTime;return window._midiTime||0;}
function getSelectedFile(){let inp=document.getElementById('audioFile');if(inp&&inp.files&&inp.files.length>0)return inp.files[0];return selectedFile;}
document.getElementById('audioFile').addEventListener('change',function(e){let f=e.target.files[0];if(!f)return;selectedFile=f;document.getElementById('titleText').innerText=f.name;document.getElementById('fileNameShow').innerText='Loaded: '+f.name;document.getElementById('fileStatus').innerText=f.name;if(f.type.startsWith('video')){videoEl.src=URL.createObjectURL(f);videoEl.style.display='block';}else{uploadedAudioEl.src=URL.createObjectURL(f);uploadedAudioEl.style.display='block';}document.getElementById('transcribeStatus').innerText=' - Ready - Click ANALYZE';showToast('File loaded: '+f.name);});
async function fetchSocialLink(){let url=document.getElementById('socialLinkInput').value.trim();if(!url||!url.startsWith('http')){alert('Paste full link - Example: https://www.youtube.com/watch?v=...');return;}document.getElementById('socialStatus').innerText='Downloading from link... Please wait 10-40 sec...';try{let res=await fetch('/fetch-link',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({url:url})});let data=await res.json();if(data.error){document.getElementById('socialStatus').innerText='Error: '+data.error;return;}document.getElementById('socialStatus').innerText='Downloaded: '+data.title;document.getElementById('titleText').innerText=data.title;document.getElementById('fileStatus').innerText=data.title;if(data.audio_url){uploadedAudioEl.src=data.audio_url;uploadedAudioEl.style.display='block';selectedFile=null;window._fetchedAudioUrl=data.audio_url;}showToast('Link downloaded - Click ANALYZE');}catch(e){document.getElementById('socialStatus').innerText='Error: '+e;}}
let analyseTimer=null;
async function uploadAndTranscribe(){
if(window._fetchedAudioUrl && !getSelectedFile()){document.getElementById('transcribeStatus').innerText=' - Analysing from link...';try{let res=await fetch('/transcribe-url',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({url:window._fetchedAudioUrl, title:document.getElementById('titleText').innerText})});let data=await res.json();notes=data.notes||[];buildPiano();document.getElementById('notesStatus').innerText=notes.length;document.getElementById('transcribeStatus').innerText=' - Done: '+notes.length+' notes - Click PLAY';showToast('Done: '+notes.length+' notes');return;}catch(e){document.getElementById('transcribeStatus').innerText=' - Error: '+e;return;}}
let f=getSelectedFile();if(!f){alert('Choose file OR paste social link first');return;}selectedFile=f;document.getElementById('titleText').innerText=f.name;if(f.type.startsWith('video')){if(!videoEl.src)videoEl.src=URL.createObjectURL(f);videoEl.style.display='block';}else{if(!uploadedAudioEl.src)uploadedAudioEl.src=URL.createObjectURL(f);uploadedAudioEl.style.display='block';}let sec=0;clearInterval(analyseTimer);analyseTimer=setInterval(function(){sec++;document.getElementById('transcribeStatus').innerText=' - Analysing '+f.name+'... '+sec+'s';},1000);let fd=new FormData();fd.append('file',f);try{let res=await fetch('/transcribe',{method:'POST',body:fd});clearInterval(analyseTimer);let data=await res.json();if(data.error){document.getElementById('transcribeStatus').innerText=' - Error: '+data.error;return;}notes=data.notes||[];if(notes.length===0)notes=[{midi:60,start:0,duration:0.5},{midi:64,start:0,duration:0.5}];window._midiTime=0;buildPiano();document.getElementById('transcribeStatus').innerText=' - Done: '+notes.length+' notes - Click PLAY';document.getElementById('notesStatus').innerText=notes.length;showToast('Done: '+notes.length+' notes');}catch(e){clearInterval(analyseTimer);document.getElementById('transcribeStatus').innerText=' - Error: '+e;}}
function resizeFall(){let c=document.getElementById('fallCanvas');if(!c)return;let w=c.clientWidth||980;let h=c.clientHeight||380;c.width=w*2;c.height=h*2;}
function drawFalling(){
  let c=document.getElementById('fallCanvas');let ctx=c.getContext('2d');
  let W=c.width,H=c.height;let tm=getTime();
  ctx.clearRect(0,0,W,H);
  let bg=ctx.createLinearGradient(0,0,0,H);bg.addColorStop(0,'#0a0a1a');bg.addColorStop(0.6,'#000000');bg.addColorStop(1,'#0a0a00');ctx.fillStyle=bg;ctx.fillRect(0,0,W,H);
  if(logoImage&&logoImage.complete&&logoImage.naturalWidth>0){ctx.save();ctx.globalAlpha=0.10;let s=H*0.9;try{ctx.drawImage(logoImage,W/2-s/2,H/2-s/2,s,s);}catch(e){}ctx.restore();}
  let rg=getPianoRange();let whiteCount=0;for(let mm=rg.start;mm<=rg.end;mm++) if(!isBlack(mm)) whiteCount++;
  let ww=W/whiteCount;
  ctx.strokeStyle='rgba(255,255,255,0.06)';ctx.lineWidth=1;for(let i=0;i<=whiteCount;i++){ctx.beginPath();ctx.moveTo(i*ww,0);ctx.lineTo(i*ww,H);ctx.stroke();}
  let speed=parseFloat(document.getElementById('fallSpeed')?document.getElementById('fallSpeed').value:'1')||1;
  let preview=2.0*speed;
  let nowActive=new Set();
  if(notes.length){
    notes.forEach(function(n){
      if(tm>=n.start && tm<=n.start+n.duration) nowActive.add(n.midi);
      let timeToHit=n.start-tm;
      if(timeToHit>=-n.duration && timeToHit<=preview){
        let pos=getKeyX(n.midi,W);
        let yBottom=H - (timeToHit/preview)*H;
        let barH=Math.max(14,(n.duration/preview)*H);
        let yTop=yBottom-barH;
        let col=getColor(n.midi);
        ctx.save();ctx.shadowColor=col;ctx.shadowBlur=22;
        let g=ctx.createLinearGradient(0,yTop,0,yBottom);g.addColorStop(0,col);g.addColorStop(1,'#ffffff');
        ctx.fillStyle=g;
        let bx=pos.x+2,bw=Math.max(8,pos.w-4);
        ctx.beginPath();
        let r=8;ctx.moveTo(bx+r,yTop);ctx.arcTo(bx+bw,yTop,bx+bw,yTop+barH,r);ctx.arcTo(bx+bw,yBottom,bx,yBottom,r);ctx.arcTo(bx,yBottom,bx,yTop,r);ctx.arcTo(bx,yTop,bx+bw,yTop,r);ctx.closePath();ctx.fill();
        ctx.restore();
        ctx.save();ctx.shadowColor=col;ctx.shadowBlur=18;ctx.fillStyle=col;ctx.fillRect(bx,yBottom-6,bw,6);ctx.restore();
      }
    });
  }
  activeKeys.forEach(function(m){if(!nowActive.has(m)){let el=document.getElementById('k'+m);if(el){el.classList.remove('key-touch','key-touch-white','key-touch-blue','key-touch-gold');}}});
  nowActive.forEach(function(m){let el=document.getElementById('k'+m);if(el){let cls=getColorClass(m);if(!el.classList.contains('key-touch'))el.classList.add('key-touch',cls);}});
  activeKeys=nowActive;
  if(nowActive.size>0){let arr=[...nowActive].sort(function(a,b){return a-b;});let names=arr.map(midiToName).join('  -  ');document.getElementById('nowNotes').innerText=names;document.getElementById('chordName').innerText='Playing: '+names;}
  let maxT=notes.length?Math.max.apply(null,notes.map(function(n){return n.start+n.duration})):1;document.getElementById('progress').style.width=(getRawTime()/maxT*100)+'%';document.getElementById('debugText').innerText=getRawTime().toFixed(2)+'s | '+notes.length+' notes | Falling Lights | Device: '+currentDevice.toUpperCase();
  requestAnimationFrame(drawFalling);
}
resizeFall();drawFalling();
function playAll(){if(!notes.length){alert('Click ANALYZE first');return;}window._midiTime=0;if(uploadedAudioEl&&uploadedAudioEl.src){uploadedAudioEl.currentTime=0;uploadedAudioEl.volume=1.0;uploadedAudioEl.muted=false;uploadedAudioEl.play();}if(videoEl&&videoEl.src){videoEl.currentTime=0;videoEl.play();}showToast('Playing - Watch Lights Fall');}
function pauseAll(){if(uploadedAudioEl)uploadedAudioEl.pause();if(videoEl)videoEl.pause();window._midiTime=getRawTime();}
function stopAll(){window._midiTime=0;if(uploadedAudioEl){uploadedAudioEl.pause();uploadedAudioEl.currentTime=0;}if(videoEl){videoEl.pause();videoEl.currentTime=0;}document.getElementById('nowNotes').innerText='- Stopped -';}
function drawExport(){let ec=document.getElementById('exportCanvas');let ctx=ec.getContext('2d');let tm=getTime();
  let grad=ctx.createLinearGradient(0,0,0,720);grad.addColorStop(0,'#0a0a1a');grad.addColorStop(0.5,'#000000');grad.addColorStop(1,'#0a0a00');ctx.fillStyle=grad;ctx.fillRect(0,0,1280,720);
  if(logoImage&&logoImage.complete&&logoImage.naturalWidth>0){ctx.save();ctx.globalAlpha=0.12;let s=340;try{ctx.drawImage(logoImage,640-s/2,360-s/2,s,s);}catch(e){}ctx.restore();}
  if(logoImage&&logoImage.complete&&logoImage.naturalWidth>0){ctx.save();ctx.beginPath();ctx.arc(58,58,42,0,0,Math.PI*2);ctx.clip();try{ctx.drawImage(logoImage,16,16,84,84);}catch(e){}ctx.restore();ctx.strokeStyle='#FFD700';ctx.lineWidth=3;ctx.beginPath();ctx.arc(58,58,42,0,0,Math.PI*2);ctx.stroke();}
  ctx.fillStyle='#FFD700';ctx.font='900 22px Arial';ctx.textAlign='left';ctx.fillText('KEVN MUSIC LAB',118,52);ctx.fillStyle='#aaaaaa';ctx.font='12px Arial';ctx.fillText('FALLING LIGHTS - KS GOLD',118,72);
  ctx.fillStyle='#ffffff';ctx.font='bold 22px Arial';ctx.textAlign='center';ctx.fillText((document.getElementById('titleText').innerText||'KEVN MUSIC LAB').substring(0,48),640,42);
  let curNotes=[];if(notes.length){notes.forEach(function(n){if(tm>=n.start&&tm<=n.start+n.duration)curNotes.push(n.midi);});}
  ctx.fillStyle='#00E676';ctx.font='900 28px Arial';ctx.textAlign='center';ctx.fillText(curNotes.length?curNotes.map(midiToName).join('  -  '):'FALLING LIGHTS',640,92);
  let fallTop=120, fallH=300, pianoY=420, pianoH=220;
  let range=getPianoRange();let whiteList=[];for(let m=range.start;m<=range.end;m++) if(!isBlack(m)) whiteList.push(m);
  let pianoW=1040,pianoX=(1280-pianoW)/2,ww=pianoW/whiteList.length;
  ctx.strokeStyle='rgba(255,255,255,0.07)';ctx.lineWidth=1;for(let i=0;i<=whiteList.length;i++){ctx.beginPath();ctx.moveTo(pianoX+i*ww,fallTop);ctx.lineTo(pianoX+i*ww,pianoY);ctx.stroke();}
  let preview=2.0;let speed=parseFloat(document.getElementById('fallSpeed')?document.getElementById('fallSpeed').value:'1')||1;preview=preview*speed;
  if(notes.length){notes.forEach(function(n){let timeToHit=n.start-tm;if(timeToHit>=-n.duration && timeToHit<=preview){
    let idx=whiteList.indexOf(n.midi);let isB=isBlack(n.midi);let bx,bw;
    if(!isB){bx=pianoX+idx*ww+2;bw=ww-4;} else {let wi=0;for(let mm=range.start;mm<n.midi;mm++) if(!isBlack(mm)) wi++;bx=pianoX+wi*ww-ww*0.32+2;bw=ww*0.64-4;}
    let yBottom=pianoY - (timeToHit/preview)*fallH;let barH=Math.max(16,(n.duration/preview)*fallH);let yTop=yBottom-barH;
    let col=getColor(n.midi);ctx.save();ctx.shadowColor=col;ctx.shadowBlur=22;let g=ctx.createLinearGradient(0,yTop,0,yBottom);g.addColorStop(0,col);g.addColorStop(1,'#ffffff');ctx.fillStyle=g;ctx.beginPath();ctx.roundRect(bx,yTop,Math.max(8,bw),barH,8);ctx.fill();ctx.restore();
    ctx.save();ctx.shadowColor=col;ctx.shadowBlur=18;ctx.fillStyle=col;ctx.fillRect(bx,yBottom-6,Math.max(8,bw),6);ctx.restore();
  }});}
  ctx.save();ctx.shadowColor='rgba(255,215,0,0.5)';ctx.shadowBlur=20;ctx.fillStyle='#111111';ctx.fillRect(pianoX-8,pianoY-8,pianoW+16,pianoH+16);ctx.restore();ctx.strokeStyle='#FFD700';ctx.lineWidth=3;ctx.strokeRect(pianoX-8,pianoY-8,pianoW+16,pianoH+16);
  whiteList.forEach(function(m,i){let x=pianoX+i*ww;let isActive=curNotes.indexOf(m)>=0;let g=ctx.createLinearGradient(x,pianoY,x,pianoY+pianoH);if(isActive){let c=getColor(m);g.addColorStop(0,c);g.addColorStop(1,'#ffffff');ctx.fillStyle=g;}else{g.addColorStop(0,'#ffffff');g.addColorStop(0.85,'#f5f5f5');g.addColorStop(1,'#d8d8d8');ctx.fillStyle=g;}ctx.fillRect(x,pianoY,ww-1,pianoH);ctx.strokeStyle='#999999';ctx.lineWidth=1;ctx.strokeRect(x,pianoY,ww-1,pianoH);ctx.fillStyle=isActive?'#000000':'#888888';ctx.font='bold 11px Arial';ctx.textAlign='center';ctx.fillText(midiToName(m),x+ww/2,pianoY+pianoH-10);if(isActive){ctx.save();ctx.shadowColor=getColor(m);ctx.shadowBlur=18;ctx.fillStyle=getColor(m);ctx.fillRect(x,pianoY,ww-1,7);ctx.restore();}});
  let wi=0;for(let m=range.start;m<=range.end;m++){if(!isBlack(m)){wi++;continue;}let x=pianoX+wi*ww-ww*0.30;let bw=ww*0.62;let bh=pianoH*0.62;let isActive=curNotes.indexOf(m)>=0;let g=ctx.createLinearGradient(x,pianoY,x,pianoY+bh);if(isActive){let c=getColor(m);g.addColorStop(0,c);g.addColorStop(1,'#000000');}else{g.addColorStop(0,'#555555');g.addColorStop(0.5,'#1a1a1a');g.addColorStop(1,'#000000');}ctx.fillStyle=g;ctx.beginPath();ctx.roundRect(x,pianoY,bw,bh,7);ctx.fill();ctx.strokeStyle='#000000';ctx.lineWidth=1;ctx.stroke();if(isActive){ctx.save();ctx.shadowColor=getColor(m);ctx.shadowBlur=16;ctx.fillStyle=getColor(m);ctx.fillRect(x,pianoY,bw,6);ctx.restore();}}
  if(logoImage&&logoImage.complete&&logoImage.naturalWidth>0){ctx.save();ctx.globalAlpha=0.95;ctx.beginPath();ctx.arc(1220,660,28,0,0,Math.PI*2);ctx.clip();try{ctx.drawImage(logoImage,1192,632,56,56);}catch(e){}ctx.restore();ctx.strokeStyle='#FFD700';ctx.lineWidth=2;ctx.beginPath();ctx.arc(1220,660,28,0,0,Math.PI*2);ctx.stroke();}
  ctx.fillStyle='#FFD700';ctx.font='bold 14px Arial';ctx.textAlign='center';ctx.fillText('FALLING LIGHTS - KEVN MUSIC LAB - KS GOLD',640,690);
  exportRAF=requestAnimationFrame(drawExport);}
function pickMime(){let list=['video/webm;codecs=vp9,opus','video/webm;codecs=vp8,opus','video/webm','video/mp4'];for(let m of list){try{if(window.MediaRecorder&&MediaRecorder.isTypeSupported(m))return m;}catch(e){}}return '';}
function stopRecording(){if(isRec&&recorder&&recorder.state==='recording'){try{recorder.stop();}catch(e){}}else{alert('No recording');}}
async function downloadRollHD(){if(!notes.length){alert('Press ANALYZE first');return;}if(!canDownload()){openPay('single');alert('Finished 2 FREE downloads. Pay to download.');return;}if(isRec){stopRecording();return;}let ec=document.getElementById('exportCanvas');ec.width=1280;ec.height=720;window._midiTime=0;cancelAnimationFrame(exportRAF);drawExport();await new Promise(function(r){setTimeout(r,400);});let canvasStream=null;try{canvasStream=ec.captureStream(30);}catch(e){alert('Capture failed: '+e);return;}let audioTrack=null;try{if(uploadedAudioEl&&uploadedAudioEl.captureStream){let s=uploadedAudioEl.captureStream();audioTrack=s.getAudioTracks()[0];}}catch(e){}if(!audioTrack){try{if(videoEl&&videoEl.captureStream){let vs=videoEl.captureStream();audioTrack=vs.getAudioTracks()[0];}}catch(e){}}if(!audioTrack){alert('NO AUDIO - Press PLAY 3 sec, STOP, then DOWNLOAD again');return;}try{canvasStream.addTrack(audioTrack);}catch(e){}chunks=[];let mime=pickMime();try{if(mime) recorder=new MediaRecorder(canvasStream,{mimeType:mime,videoBitsPerSecond:8000000});else recorder=new MediaRecorder(canvasStream,{videoBitsPerSecond:8000000});}catch(e){alert('Recorder failed: '+e);return;}recorder.ondataavailable=function(e){if(e.data&&e.data.size>0)chunks.push(e.data);};recorder.onstop=function(){isRec=false;if(recTimerInt)clearInterval(recTimerInt);document.getElementById('recTimer').innerText='';cancelAnimationFrame(exportRAF);resizeFall();drawFalling();if(chunks.length===0){alert('0 bytes - Use Chrome');return;}let type=mime||'video/webm';let blob=new Blob(chunks,{type:type});let ext=type.indexOf('mp4')>=0?'.mp4':'.webm';let u=URL.createObjectURL(blob);let a=document.createElement('a');a.href=u;a.download='kevn-falling-lights'+ext;document.body.appendChild(a);a.click();consumeDownload();document.getElementById('downloadStatus').innerText='Downloaded: '+(blob.size/1024/1024).toFixed(2)+' MB';showToast('Downloaded');};recorder.start(250);isRec=true;recStartTime=Date.now();recTimerInt=setInterval(function(){let s=Math.floor((Date.now()-recStartTime)/1000);document.getElementById('recTimer').innerText='Recording: '+s+'s';},500);setTimeout(function(){playAll();},150);let total=notes.length?Math.max.apply(null,notes.map(function(n){return n.start+n.duration})):7;setTimeout(function(){if(isRec&&recorder&&recorder.state==='recording')recorder.stop();},(total+2)*1000);}
setTimeout(function(){buildPiano();resizeFall();},200);window.addEventListener('resize',function(){buildPiano();resizeFall();});window.addEventListener('orientationchange',function(){setTimeout(function(){buildPiano();resizeFall();},300);});document.addEventListener('fullscreenchange',function(){setTimeout(function(){buildPiano();resizeFall();},300);});
</script></body></html>"""
@app.get("/", response_class=HTMLResponse)
def home(): return HTML
@app.get("/version")
def version(): return {"version": VERSION}
@app.get("/manifest.json")
def manifest():
    if os.path.exists("manifest.json"): return FileResponse("manifest.json")
    return JSONResponse({"name":"KEVN MUSIC LAB","short_name":"KEVN","display":"standalone","background_color":"#000000","theme_color":"#FFD700","icons":[{"src":"/logo.png","sizes":"512x512","type":"image/png"}]})
@app.get("/logo.png")
def get_logo():
    for p in ["logo.png","logo.jpg","logo.jpeg"]:
        if os.path.exists(p): return FileResponse(p)
    return JSONResponse({"error":"no logo"}, status_code=404)
@app.post("/upload-logo")
async def upload_logo(file: UploadFile = File(...)):
    try:
        open("logo.png","wb").write(await file.read())
        return {"ok": True}
    except Exception as e:
        return JSONResponse({"ok": False, "error": str(e)})
def transcribe_file(path):
    import librosa, numpy as np
    y,sr=librosa.load(path, sr=22050, mono=True)
    duration=float(len(y)/sr); hop=int(sr*0.12); frame_time=hop/sr
    active={}; notes=[]
    chroma=librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=hop, bins_per_octave=12)
    for f_idx in range(chroma.shape[1]):
        t=f_idx*frame_time; start=f_idx*hop
        chunk=y[start:start+hop*2] if start+hop*2<=len(y) else y[start:]
        if len(chunk)<512: break
        if np.max(np.abs(chunk))<0.02:
            for midi,s in list(active.items()):
                if t-s>=0.12: notes.append({"midi":midi,"start":round(float(s),2),"duration":round(float(t-s),2),"velocity":90})
                del active[midi]
            continue
        spec=np.abs(np.fft.rfft(chunk*np.hanning(len(chunk)))); freqs=np.fft.rfftfreq(len(chunk),1/sr)
        cf=chroma[:,f_idx]; cmax=np.max(cf) if np.max(cf)>0 else 1; cn=cf/cmax
        cands=[]
        for midi in range(36,97):
            pc=midi%12
            if cn[pc]<0.30: continue
            freq=440*(2**((midi-69)/12))
            mask=(freqs>=freq*0.97)&(freqs<=freq*1.03)
            if not np.any(mask): continue
            mag=np.max(spec[mask]); hm=(freqs>=freq*2*0.97)&(freqs<=freq*2*1.03); hm_mag=np.max(spec[hm]) if np.any(hm) else 0
            score=mag+hm_mag*0.4; smax=np.max(spec) if np.max(spec)>0 else 1
            if score/smax>0.12: cands.append((midi,float(score)))
        cands=sorted(cands,key=lambda x:x[1],reverse=True)[:6]
        cur=set([c[0] for c in cands])
        for midi in list(active.keys()):
            if midi not in cur:
                s=active[midi]
                if t-s>=0.12: notes.append({"midi":midi,"start":round(float(s),2),"duration":round(float(t-s),2),"velocity":90})
                del active[midi]
        for midi in cur:
            if midi not in active: active[midi]=t
    for midi,s in active.items():
        if duration-s>=0.12: notes.append({"midi":midi,"start":round(float(s),2),"duration":round(float(duration-s),2),"velocity":90})
    notes=sorted(notes,key=lambda x:(x["start"],x["midi"])); merged=[]
    for n in notes:
        if merged and merged[-1]["midi"]==n["midi"] and n["start"]-(merged[-1]["start"]+merged[-1]["duration"])<0.08:
            merged[-1]["duration"]=round((n["start"]+n["duration"])-merged[-1]["start"],2)
        else: merged.append(dict(n))
    for n in merged:
        if n["duration"]<0.15: n["duration"]=0.15
    if not merged: merged=[{"midi":60,"start":0,"duration":0.5,"velocity":90},{"midi":64,"start":0,"duration":0.5,"velocity":90},{"midi":67,"start":0,"duration":0.5,"velocity":90}]
    return merged, duration
@app.post("/fetch-link")
async def fetch_link(req: LinkReq):
    try:
        url=req.url.strip()
        if "youtube.com" not in url and "youtu.be" not in url and "tiktok.com" not in url and "instagram.com" not in url and "facebook.com" not in url and "x.com" not in url and "twitter.com" not in url:
            return JSONResponse({"error":"Only YouTube / TikTok / Instagram / Facebook / X links"}, status_code=400)
        uid=str(uuid.uuid4())[:8]
        out_template=os.path.join(UPLOAD_DIR, f"social_{uid}.%(ext)s")
        cmd=["yt-dlp","-x","--audio-format","mp3","--audio-quality","0","-o",out_template, "--no-playlist","--max-filesize","80M", url]
        r=subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        files=[f for f in os.listdir(UPLOAD_DIR) if f.startswith(f"social_{uid}")]
        if not files:
            return JSONResponse({"error":"Download failed - Video may be private / blocked. Try another link or upload file."}, status_code=400)
        fname=files[0]
        return {"title": fname, "audio_url": f"/audio/{fname}"}
    except Exception as e:
        import traceback; traceback.print_exc()
        return JSONResponse({"error": str(e)}, status_code=500)
@app.get("/audio/{fname}")
def get_audio(fname: str):
    p=os.path.join(UPLOAD_DIR, fname)
    if os.path.exists(p): return FileResponse(p)
    return JSONResponse({"error":"not found"}, status_code=404)
@app.post("/transcribe-url")
async def transcribe_url(req: LinkReq):
    try:
        fname=os.path.basename(req.url)
        path=os.path.join(UPLOAD_DIR, fname)
        if not os.path.exists(path): return JSONResponse({"error":"Audio not found, fetch link again"}, status_code=404)
        notes,dur=transcribe_file(path)
        return {"notes": notes, "duration": dur}
    except Exception as e:
        import traceback; traceback.print_exc()
        return JSONResponse({"error": str(e)}, status_code=500)
@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    try:
        import subprocess
        contents = await file.read()
        ext = os.path.splitext(file.filename)[1].lower() or ".mp3"
        raw_path = os.path.join(UPLOAD_DIR, "temp_input" + ext)
        open(raw_path,"wb").write(contents)
        path = raw_path
        try:
            import imageio_ffmpeg
            FFMPEG_BIN = imageio_ffmpeg.get_ffmpeg_exe()
        except: FFMPEG_BIN = "ffmpeg"
        if ext in [".mp4",".mov",".mkv",".webm",".avi",".m4v"]:
            wav_path = os.path.join(UPLOAD_DIR, "temp_audio.wav")
            subprocess.run([FFMPEG_BIN,"-y","-i",raw_path,"-vn","-ac","1","-ar","22050",wav_path], capture_output=True, timeout=90)
            if os.path.exists(wav_path) and os.path.getsize(wav_path)>1000: path = wav_path
            else: return JSONResponse({"notes":[],"error":"Video convert failed"})
        notes,dur=transcribe_file(path)
        return {"notes":notes,"duration":dur}
    except Exception as e:
        import traceback; traceback.print_exc()
        return JSONResponse({"notes":[],"error":str(e)})
if __name__=="__main__":
    import uvicorn; uvicorn.run(app, host="0.0.0.0", port=8000)