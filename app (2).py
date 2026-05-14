from flask import Flask
app = Flask(__name__)

PAGE = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>АВТОСУШИ — Гастро Бистро</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<!-- Non-blocking font load: page renders immediately, fonts swap in -->
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Oswald:wght@200;300;400;500;600;700&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400;1,600&family=Zen+Kaku+Gothic+New:wght@300;400;700&display=swap">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@200;300;400;500;600;700&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400;1,600&family=Zen+Kaku+Gothic+New:wght@300;400;700&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<noscript><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@200;300;400;500;600;700&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400;1,600&family=Zen+Kaku+Gothic+New:wght@300;400;700&display=swap" rel="stylesheet"></noscript>
<!-- System font fallbacks until webfonts load -->
<style>
body { font-family: 'Cormorant Garamond', Georgia, 'Times New Roman', serif; }
.n-logo,.n-links a,.n-cart,.h-row,.h-sub,.mq,.tab,.mc-cat,.mc-nm,.mc-pr,.sn,.sl,.slbl,.stit,.ft-logo,.ft-ht,.ft-ul a,.o-hed,.o-ph,.o-btn,.del-btn,.ds-t,.h-btn,.h-scroll p,.tabs,.ld-word { font-family: 'Oswald', Arial, sans-serif; }
</style>
<style>
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
:root{
  --c:  #EAE4DA;
  --c2: #DED8CE;
  --i:  #181818;
  --r:  #C8102E;
  --g:  #A08B6E;
  --w:  #F5F0EA;
}
html{scroll-behavior:smooth}
body{background:var(--c);color:var(--i);font-family:'Cormorant Garamond',serif;overflow-x:hidden;cursor:none}

/* CURSOR */
#cur{position:fixed;top:0;left:0;z-index:9999;pointer-events:none}
#cd{width:8px;height:8px;border-radius:50%;background:var(--i);position:absolute;transform:translate(-50%,-50%)}
#cr{width:38px;height:38px;border-radius:50%;border:1.5px solid var(--i);position:absolute;transform:translate(-50%,-50%);opacity:.5;transition:width .35s,height .35s,border-color .3s,opacity .3s}
body.hov #cr{width:56px;height:56px;border-color:var(--r);opacity:.8}
body.hov-light #cd{background:var(--c)}
body.hov-light #cr{border-color:var(--c)}

/* LOADER */
#ldr{position:fixed;inset:0;z-index:9000;background:var(--i);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2rem;transition:opacity .8s ease,visibility .8s ease}
#ldr.out{opacity:0;visibility:hidden;pointer-events:none}
.ld-word{font-family:'Oswald',sans-serif;font-weight:700;font-size:clamp(2rem,5vw,3.5rem);letter-spacing:.08em;color:var(--c);overflow:hidden}
.ld-word span{display:inline-block;animation:ldup .55s cubic-bezier(.22,1,.36,1) both}
.ld-line{width:200px;height:1px;background:rgba(255,255,255,.12)}
.ld-prog{height:100%;background:var(--r);animation:ldprog 1.8s ease forwards}
@keyframes ldup{from{transform:translateY(110%);opacity:0}to{transform:translateY(0);opacity:1}}
@keyframes ldprog{from{width:0}to{width:100%}}

/* NAV */
nav{position:fixed;top:0;left:0;right:0;z-index:200;display:flex;justify-content:space-between;align-items:center;padding:2rem 3rem;transition:background .4s,padding .4s,box-shadow .4s}
nav.scr{background:rgba(234,228,218,.96);backdrop-filter:blur(20px);padding:1.2rem 3rem;box-shadow:0 1px 0 rgba(0,0,0,.07)}
.n-logo{font-family:'Oswald',sans-serif;font-weight:700;font-size:1.15rem;letter-spacing:.04em;text-decoration:none;color:var(--c);transition:color .3s}
nav.scr .n-logo{color:var(--i)}
.n-logo sup{color:var(--r)}
.n-links{display:flex;gap:2.5rem}
.n-links a{font-family:'Oswald',sans-serif;font-weight:300;font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;text-decoration:none;color:var(--c);position:relative;transition:color .3s}
nav.scr .n-links a{color:var(--i)}
.n-links a::after{content:'';position:absolute;bottom:-3px;left:0;right:0;height:1px;background:var(--r);transform:scaleX(0);transform-origin:right;transition:transform .3s}
.n-links a:hover::after{transform:scaleX(1);transform-origin:left}
.n-cart{font-family:'Oswald',sans-serif;font-weight:300;font-size:.68rem;letter-spacing:.16em;text-decoration:none;color:var(--c);border:1px solid rgba(234,228,218,.5);padding:.55rem 1.1rem;transition:all .25s}
nav.scr .n-cart{color:var(--i);border-color:var(--i)}
.n-cart:hover{background:var(--r);border-color:var(--r);color:#fff}

/* ════════ HERO ════════ */
.hero{position:relative;min-height:100vh;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;padding:0 3.5rem 5rem}

/* CSS cinematic background – always shows */
.hero-bg{position:absolute;inset:0;z-index:0;background:#0d0b08}
.hero-bg-img{position:absolute;inset:0;z-index:1;
  background-image:url(https://images.unsplash.com/photo-1552566626-52f8b828add9?w=1600&q=85&fit=crop&auto=format);
  background-size:cover;background-position:center;
  opacity:.45;animation:kbur 22s ease-in-out infinite alternate}
.hero-bg-img::after{content:'';position:absolute;inset:0;
  background:radial-gradient(ellipse 90% 70% at 65% 45%,rgba(160,100,40,.18) 0%,transparent 65%),
             radial-gradient(ellipse 60% 80% at 20% 60%,rgba(200,16,46,.08) 0%,transparent 60%);
  animation:ambl 9s ease-in-out infinite alternate}
@keyframes kbur{from{transform:scale(1.12) translate(-1.5%,-1%)}to{transform:scale(1.0) translate(1%,1%)}}
@keyframes ambl{from{opacity:.8}to{opacity:1.2}}

/* HTML5 video – loads over CSS bg when available */
.hero-vid{position:absolute;inset:0;z-index:2;pointer-events:none;overflow:hidden}
.hero-vid video{width:100%;height:100%;object-fit:cover;opacity:.55;transition:opacity 1.2s ease}
.hero-vid video.loaded{opacity:.6}

/* overlays */
.hero-ov1{position:absolute;inset:0;z-index:3;
  background:linear-gradient(to right,rgba(8,6,4,.88) 0%,rgba(8,6,4,.55) 45%,rgba(8,6,4,.15) 100%)}
.hero-ov2{position:absolute;inset:0;z-index:4;pointer-events:none;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.035'/%3E%3C/svg%3E");
  background-size:200px}

/* content */
.hero-inner{position:relative;z-index:5}
.hero-sidebar{position:absolute;left:.8rem;top:50%;z-index:5;transform:translateY(-50%) rotate(-90deg);font-family:'Oswald',sans-serif;font-weight:200;font-size:.58rem;letter-spacing:.38em;color:rgba(234,228,218,.35);white-space:nowrap;text-transform:uppercase}

.h-head{line-height:.84;margin-bottom:2.5rem}
.h-row{display:flex;overflow:hidden;font-family:'Oswald',sans-serif;font-weight:700;font-size:clamp(5.5rem,14vw,17rem);text-transform:uppercase}
.h-row.fill .L{color:var(--c)}
.h-row.outl .L{color:transparent;-webkit-text-stroke:2.5px rgba(234,228,218,.75)}
.L{display:inline-block;transform:translateY(108%);animation:ltr .75s cubic-bezier(.22,1,.36,1) forwards}
@keyframes ltr{to{transform:translateY(0)}}

.h-foot{display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:2rem;animation:fin 1s ease 1.5s both}
.h-tag{font-size:clamp(1.2rem,2.2vw,1.9rem);font-style:italic;font-weight:300;color:rgba(234,228,218,.88);line-height:1.4}
.h-sub{display:block;margin-top:.45rem;font-family:'Oswald',sans-serif;font-weight:200;font-size:.65rem;letter-spacing:.45em;color:rgba(160,139,110,.8);text-transform:uppercase}
.h-right{display:flex;flex-direction:column;align-items:flex-end;gap:1.5rem}
.h-jp{font-family:'Zen Kaku Gothic New',sans-serif;font-size:1rem;color:var(--r);letter-spacing:.25em;writing-mode:vertical-rl}
.h-btn{font-family:'Oswald',sans-serif;font-weight:600;font-size:.72rem;letter-spacing:.3em;text-transform:uppercase;background:transparent;color:var(--c);border:1px solid rgba(234,228,218,.45);padding:1rem 2.5rem;text-decoration:none;position:relative;overflow:hidden;transition:border-color .3s}
.h-btn::before{content:'';position:absolute;inset:0;background:var(--r);transform:scaleX(0);transform-origin:left;transition:transform .4s cubic-bezier(.22,1,.36,1);z-index:0}
.h-btn:hover::before{transform:scaleX(1)}
.h-btn:hover{border-color:var(--r)}
.h-btn span{position:relative;z-index:1}

.h-scroll{position:absolute;bottom:2.5rem;left:50%;transform:translateX(-50%);z-index:5;display:flex;flex-direction:column;align-items:center;gap:.5rem;animation:fin 1s ease 2.2s both}
.h-scroll p{font-family:'Oswald',sans-serif;font-size:.56rem;letter-spacing:.35em;color:rgba(234,228,218,.35);text-transform:uppercase}
.h-sline{width:1px;height:44px;background:linear-gradient(transparent,rgba(234,228,218,.4));animation:sc 2s ease infinite}
@keyframes sc{0%,100%{transform:scaleY(1) translateY(0);opacity:1}50%{transform:scaleY(.3) translateY(8px);opacity:.3}}
@keyframes fin{from{opacity:0}to{opacity:1}}

/* ════════ MARQUEE ════════ */
.mq{background:var(--i);overflow:hidden;padding:1rem 0;border-top:1px solid #252525;border-bottom:1px solid #252525}
.mq-t{display:flex;white-space:nowrap;animation:mqa 30s linear infinite}
.mq-t:hover{animation-play-state:paused}
.mi{flex-shrink:0;padding:0 2.5rem;font-family:'Oswald',sans-serif;font-weight:200;font-size:.7rem;letter-spacing:.32em;color:rgba(234,228,218,.45);text-transform:uppercase}
.mi-d{color:var(--r)}
@keyframes mqa{from{transform:translateX(0)}to{transform:translateX(-50%)}}

/* ════════ ABOUT ════════ */
.about{display:grid;grid-template-columns:1fr 1fr;min-height:90vh}
.ab-txt{padding:7rem 5rem;background:var(--w);display:flex;flex-direction:column;justify-content:center}
.slbl{font-family:'Oswald',sans-serif;font-weight:300;font-size:.63rem;letter-spacing:.44em;color:var(--g);text-transform:uppercase;margin-bottom:1.8rem}
.slbl::before{content:'—';margin-right:.7em;color:var(--r)}
.stit{font-family:'Oswald',sans-serif;font-weight:700;font-size:clamp(3rem,5vw,6rem);text-transform:uppercase;line-height:.88;margin-bottom:2.5rem}
.stit em{display:block;font-style:normal;color:transparent;-webkit-text-stroke:1.5px var(--i)}
.stit.lght{color:var(--c)}
.stit.lght em{-webkit-text-stroke:1.5px var(--c)}
.ab-txt p{font-size:1.1rem;line-height:1.95;font-weight:300;color:#555;max-width:44ch;margin-bottom:2.5rem}
.ab-txt p strong{color:var(--i);font-weight:600;font-style:italic}
.ab-q{font-size:1.3rem;font-style:italic;border-left:2px solid var(--r);padding-left:1.5rem;line-height:1.65}
.ab-img{position:relative;overflow:hidden;min-height:500px}
.ab-img img{width:100%;height:100%;object-fit:cover;filter:grayscale(100%) contrast(1.05);transform:scale(1.07);transition:transform 8s ease,filter .6s}
.ab-img:hover img{transform:scale(1.0);filter:grayscale(60%)}
.ab-img-ov{position:absolute;inset:0;background:linear-gradient(180deg,rgba(24,24,24,.08) 0%,rgba(24,24,24,.5) 100%)}
.ab-yr{position:absolute;bottom:2.5rem;right:2rem;font-family:'Oswald',sans-serif;font-weight:700;font-size:6rem;line-height:1;color:transparent;-webkit-text-stroke:1px rgba(255,255,255,.18);pointer-events:none}

/* ════════ MENU ════════ */
.menu{padding:8rem 3rem;background:var(--c)}
.menu-hd{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:3.5rem;flex-wrap:wrap;gap:1.5rem}
.tabs{display:flex;border:1px solid var(--i)}
.tab{padding:.65rem 1.5rem;font-family:'Oswald',sans-serif;font-weight:300;font-size:.7rem;letter-spacing:.18em;text-transform:uppercase;background:transparent;color:var(--i);border:none;border-right:1px solid var(--i);cursor:none;transition:background .22s,color .22s}
.tab:last-child{border-right:none}
.tab.on,.tab:hover{background:var(--i);color:var(--c)}
.menu-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:1.2rem}

/* card */
.mc{background:var(--w);overflow:hidden;cursor:none;transition:transform .4s cubic-bezier(.22,1,.36,1),box-shadow .4s}
.mc:hover{transform:translateY(-7px) rotate(-.4deg);box-shadow:8px 18px 40px rgba(0,0,0,.1)}
.mc-img{aspect-ratio:4/3;overflow:hidden;background:var(--c2);position:relative}
.mc-img img{width:100%;height:100%;object-fit:cover;filter:grayscale(50%);transition:filter .5s,transform .7s ease;display:block}
.mc:hover .mc-img img{filter:grayscale(0%);transform:scale(1.07)}
.mc-img .mc-img-fb{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:'Zen Kaku Gothic New',sans-serif;font-size:2.2rem;color:var(--g);opacity:.35;pointer-events:none}
.mc-bd{padding:1.35rem}
.mc-cat{font-family:'Oswald',sans-serif;font-weight:300;font-size:.6rem;letter-spacing:.38em;color:var(--r);text-transform:uppercase;margin-bottom:.35rem}
.mc-nm{font-family:'Oswald',sans-serif;font-weight:700;font-size:1.35rem;text-transform:uppercase;line-height:1.05;margin-bottom:.55rem}
.mc-ds{font-size:.9rem;font-style:italic;color:#888;line-height:1.6;margin-bottom:1rem}
.mc-ft{display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--c2);padding-top:.9rem}
.mc-pr{font-family:'Oswald',sans-serif;font-weight:700;font-size:1.25rem}
.mc-add{width:36px;height:36px;border:1px solid var(--i);background:transparent;font-size:1.4rem;display:flex;align-items:center;justify-content:center;cursor:none;transition:background .22s,color .22s,border-color .22s}
.mc-add:hover{background:var(--i);color:var(--c)}
.mc-add.ok{background:var(--r);border-color:var(--r);color:#fff}

/* ════════ STATS ════════ */
.stats{background:var(--i);padding:5.5rem 3rem;display:grid;grid-template-columns:repeat(4,1fr);gap:2rem;text-align:center}
.sn{font-family:'Oswald',sans-serif;font-weight:700;font-size:clamp(3.5rem,6vw,7rem);line-height:1;color:transparent;-webkit-text-stroke:1.5px var(--c);margin-bottom:.4rem}
.sl{font-family:'Oswald',sans-serif;font-weight:200;font-size:.66rem;letter-spacing:.32em;color:var(--g);text-transform:uppercase}

/* ════════ GALLERY ════════ */
.gal{padding:8rem 3rem;background:var(--w)}
.gal-hd{margin-bottom:3rem}
.gal-grid{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:280px 280px;gap:.9rem}
.gi{overflow:hidden;position:relative;background:var(--c2);cursor:none;filter:grayscale(100%);transition:filter .55s ease}
.gi:hover{filter:grayscale(0%) contrast(1.05)}
.gi img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .7s ease}
.gi:hover img{transform:scale(1.07)}
.gi.tall{grid-row:span 2}
.gi-cap{position:absolute;bottom:0;left:0;right:0;padding:1.2rem;background:linear-gradient(transparent,rgba(0,0,0,.72));font-family:'Oswald',sans-serif;font-size:.65rem;letter-spacing:.25em;color:#fff;text-transform:uppercase;transform:translateY(100%);transition:transform .3s ease}
.gi:hover .gi-cap{transform:translateY(0)}

/* ════════ DELIVERY ════════ */
.delivery{background:var(--i);padding:8rem 3rem;color:var(--c)}
.del-g{display:grid;grid-template-columns:1fr 1fr;gap:6rem;align-items:start}
.del-body{font-size:1.1rem;line-height:1.9;color:rgba(234,228,218,.65);margin-bottom:3rem}
.del-btn{display:inline-block;font-family:'Oswald',sans-serif;font-weight:600;font-size:.75rem;letter-spacing:.3em;text-transform:uppercase;padding:1.2rem 3.5rem;text-decoration:none;color:var(--i);background:var(--c);position:relative;overflow:hidden;transition:color .4s;cursor:none}
.del-btn::before{content:'';position:absolute;inset:0;background:var(--r);transform:scaleX(0);transform-origin:left;transition:transform .4s cubic-bezier(.22,1,.36,1);z-index:0}
.del-btn:hover::before{transform:scaleX(1)}
.del-btn:hover{color:var(--c)}
.del-btn span{position:relative;z-index:1}
.del-steps{display:flex;flex-direction:column;gap:0}
.ds{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.07);border-bottom:none;padding:2rem 2.5rem;transition:background .3s}
.ds:last-child{border-bottom:1px solid rgba(255,255,255,.07)}
.ds:hover{background:rgba(255,255,255,.07)}
.ds-n{font-family:'Oswald',sans-serif;font-weight:700;font-size:3rem;line-height:1;color:transparent;-webkit-text-stroke:1px rgba(200,16,46,.55);margin-bottom:.45rem}
.ds-t{font-family:'Oswald',sans-serif;font-weight:600;font-size:1rem;text-transform:uppercase;letter-spacing:.06em;margin-bottom:.35rem}
.ds-d{font-size:.92rem;font-style:italic;color:rgba(234,228,218,.45)}

/* ════════ ORDER CTA ════════ */
.order{background:var(--c2);padding:9rem 3rem;text-align:center;position:relative;overflow:hidden}
.order::before{content:'ЗАКАЗАТЬ';position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);font-family:'Oswald',sans-serif;font-weight:700;font-size:clamp(5rem,18vw,20rem);color:transparent;-webkit-text-stroke:1px rgba(0,0,0,.055);white-space:nowrap;pointer-events:none;line-height:1}
.order-in{position:relative;z-index:1}
.o-hed{font-family:'Oswald',sans-serif;font-weight:700;font-size:clamp(3rem,7vw,8rem);text-transform:uppercase;line-height:.88;margin-bottom:1.5rem}
.o-hed em{display:block;font-style:normal;color:transparent;-webkit-text-stroke:2px var(--i)}
.o-sub{font-size:1.15rem;font-style:italic;color:#777;max-width:52ch;margin:0 auto 3rem;line-height:1.75}
.o-phones{display:flex;justify-content:center;gap:3rem;margin-bottom:3rem;flex-wrap:wrap}
.o-ph{font-family:'Oswald',sans-serif;font-weight:600;font-size:1.5rem;text-decoration:none;color:var(--i);border-bottom:1.5px solid var(--i);padding-bottom:.15rem;transition:color .25s,border-color .25s}
.o-ph:hover{color:var(--r);border-color:var(--r)}
.o-btn{display:inline-block;font-family:'Oswald',sans-serif;font-weight:600;font-size:.8rem;letter-spacing:.3em;text-transform:uppercase;background:var(--i);color:var(--c);padding:1.35rem 4rem;text-decoration:none;cursor:none;position:relative;overflow:hidden;transition:color .4s;margin-bottom:4rem}
.o-btn::before{content:'';position:absolute;inset:0;background:var(--r);transform:scaleX(0);transform-origin:left;transition:transform .4s cubic-bezier(.22,1,.36,1);z-index:0}
.o-btn:hover::before{transform:scaleX(1)}
.o-btn span{position:relative;z-index:1}
.o-feats{display:flex;justify-content:center;gap:4rem;flex-wrap:wrap}
.of-ic{font-size:2rem;margin-bottom:.5rem}
.of-t{font-family:'Oswald',sans-serif;font-weight:600;font-size:.82rem;letter-spacing:.1em;text-transform:uppercase;margin-bottom:.25rem}
.of-d{font-size:.88rem;font-style:italic;color:#888}

/* ════════ FOOTER ════════ */
footer{background:var(--i);color:var(--c);padding:5rem 3rem 3rem}
.ft-g{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:4rem;margin-bottom:4rem}
.ft-logo{font-family:'Oswald',sans-serif;font-weight:700;font-size:1.4rem;margin-bottom:1rem}
.ft-logo sup{color:var(--r)}
.ft-tag{font-size:.92rem;font-style:italic;color:rgba(234,228,218,.4);line-height:1.75;max-width:28ch}
.ft-ht{font-family:'Oswald',sans-serif;font-weight:300;font-size:.62rem;letter-spacing:.4em;color:var(--g);text-transform:uppercase;margin-bottom:1.4rem}
.ft-ul{list-style:none;display:flex;flex-direction:column;gap:.6rem}
.ft-ul a{font-family:'Oswald',sans-serif;font-weight:300;font-size:.88rem;color:rgba(234,228,218,.45);text-decoration:none;letter-spacing:.04em;transition:color .2s}
.ft-ul a:hover{color:var(--c)}
.ft-bot{border-top:1px solid rgba(255,255,255,.08);padding-top:2rem;display:flex;justify-content:space-between;align-items:center}
.ft-cp{font-family:'Oswald',sans-serif;font-weight:200;font-size:.62rem;letter-spacing:.2em;color:rgba(234,228,218,.28)}
.ft-jp{font-family:'Zen Kaku Gothic New',sans-serif;font-size:.85rem;color:var(--r);letter-spacing:.3em}

/* REVEAL */
.rv{opacity:0;transform:translateY(34px);transition:opacity .8s ease,transform .8s cubic-bezier(.22,1,.36,1)}
.rv.vis{opacity:1;transform:translateY(0)}

/* RESPONSIVE */
@media(max-width:960px){
  nav{padding:1.4rem 1.5rem}
  nav.scr{padding:1rem 1.5rem}
  .n-links{display:none}
  .hero{padding:0 1.5rem 4rem}
  .about{grid-template-columns:1fr}
  .ab-img{min-height:55vw}
  .stats{grid-template-columns:1fr 1fr}
  .gal-grid{grid-template-columns:1fr 1fr;grid-template-rows:auto}
  .gi.tall{grid-row:span 1;aspect-ratio:4/3}
  .del-g{grid-template-columns:1fr;gap:3rem}
  .ft-g{grid-template-columns:1fr 1fr;gap:2.5rem}
}
@media(max-width:600px){
  .stats{grid-template-columns:1fr 1fr}
  .gal-grid{grid-template-columns:1fr}
  .ft-g{grid-template-columns:1fr}
  .o-phones{flex-direction:column;align-items:center;gap:1.2rem}
  .o-feats{gap:2rem}
}
</style>
</head>
<body>

<!-- LOADER -->
<div id="ldr">
  <div class="ld-word">
    <span style="animation-delay:.05s">А</span><span style="animation-delay:.10s">В</span><span style="animation-delay:.15s">Т</span><span style="animation-delay:.20s">О</span><span style="animation-delay:.26s">С</span><span style="animation-delay:.32s">У</span><span style="animation-delay:.38s">Ш</span><span style="animation-delay:.44s">И</span>
  </div>
  <div class="ld-line"><div class="ld-prog"></div></div>
</div>

<!-- CURSOR -->
<div id="cur"><div id="cd"></div><div id="cr"></div></div>

<!-- NAV -->
<nav id="nav">
  <a href="#" class="n-logo">АС<sup>•</sup></a>
  <div class="n-links">
    <a href="#menu">Меню</a>
    <a href="#about">О нас</a>
    <a href="#gallery">Галерея</a>
    <a href="#delivery">Доставка</a>
  </div>
  <a href="#" class="n-cart" id="cart">КОРЗИНА&nbsp;[0]</a>
</nav>

<!-- HERO -->
<section class="hero">
  <!-- CSS animated bg (always works) -->
  <div class="hero-bg">
    <div class="hero-bg-img"></div>
  </div>

  <!-- HTML5 video (loads if sources available, overlays CSS bg) -->
  <div class="hero-vid">
    <video autoplay muted loop playsinline preload="none" id="hvid"
      poster="https://images.unsplash.com/photo-1552566626-52f8b828add9?w=1600&q=85&fit=crop&auto=format">
      <!-- sources injected by JS after page load -->
    </video>
  </div>

  <!-- gradient overlay -->
  <div class="hero-ov1"></div>
  <div class="hero-ov2"></div>

  <!-- sidebar label -->
  <div class="hero-sidebar">ВКУС · ТРАДИЦИИ · 2026 · АВТОСУШИ · ГАСТРО БИСТРО</div>

  <!-- content -->
  <div class="hero-inner">
    <div class="h-head">
      <div class="h-row fill" id="hr1"></div>
      <div class="h-row outl" id="hr2"></div>
    </div>
    <div class="h-foot">
      <div>
        <p class="h-tag">«Эстетика простоты.»</p>
        <span class="h-sub">AUTHENTIC TASTE &nbsp;·&nbsp; PREMIUM DELIVERY</span>
      </div>
      <div class="h-right">
        <span class="h-jp">プレミアム</span>
        <a href="#menu" class="h-btn"><span>СМОТРЕТЬ МЕНЮ</span></a>
      </div>
    </div>
  </div>

  <div class="h-scroll"><p>SCROLL</p><div class="h-sline"></div></div>
</section>

<!-- MARQUEE -->
<div class="mq"><div class="mq-t" id="mqt"></div></div>

<!-- ABOUT -->
<section class="about" id="about">
  <div class="ab-txt">
    <p class="slbl rv">Философия</p>
    <h2 class="stit rv">НАША<br><em>ИСТОРИЯ</em></h2>
    <p class="rv">Мы верим, что <strong>великая кухня</strong> начинается с уважения к каждому ингредиенту. Каждый ролл — это маленькое произведение искусства, вдохновлённое традициями Японии и воплощённое с европейской точностью.</p>
    <blockquote class="ab-q rv">«Вдохновение в каждом ингредиенте,<br>эстетика в каждой подаче.»</blockquote>
  </div>
  <div class="ab-img">
    <img src="https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=1000&q=85&fit=crop&auto=format"
         alt="Суши-бар" loading="lazy"
         onerror="this.src='https://images.unsplash.com/photo-1559410545-0bdcd187e0a6?w=1000&q=85&fit=crop&auto=format'">
    <div class="ab-img-ov"></div>
    <div class="ab-yr">2026</div>
  </div>
</section>

<!-- MENU -->
<section class="menu" id="menu">
  <div class="menu-hd rv">
    <div>
      <p class="slbl">Позиции</p>
      <h2 class="stit" style="margin-bottom:0">НАШЕ<br><em>МЕНЮ</em></h2>
    </div>
    <div class="tabs">
      <button class="tab on" onclick="fmenu('all',this)">Всё</button>
      <button class="tab" onclick="fmenu('rolls',this)">Роллы</button>
      <button class="tab" onclick="fmenu('nigiri',this)">Нигири</button>
      <button class="tab" onclick="fmenu('sets',this)">Сеты</button>
    </div>
  </div>
  <div class="menu-grid" id="mgrid"></div>
</section>

<!-- STATS -->
<div class="stats">
  <div class="rv"><div class="sn" data-target="12">0</div><div class="sl">Лет опыта</div></div>
  <div class="rv"><div class="sn" data-target="240">0</div><div class="sl">Позиций в меню</div></div>
  <div class="rv"><div class="sn" data-target="98">0</div><div class="sl">% довольных гостей</div></div>
  <div class="rv"><div class="sn" data-target="45">0</div><div class="sl">Мин. — доставка</div></div>
</div>

<!-- GALLERY -->
<section class="gal" id="gallery">
  <div class="gal-hd rv">
    <p class="slbl">Атмосфера</p>
    <h2 class="stit">НАША<br><em>ГАЛЕРЕЯ</em></h2>
  </div>
  <div class="gal-grid">
    <div class="gi tall">
      <img src="https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=1000&q=85&fit=crop&auto=format"
           alt="Суши ассорти" loading="lazy"
           onerror="this.src='https://images.unsplash.com/photo-1562802378-063ec186a863?w=1000&q=85&fit=crop&auto=format'">
      <div class="gi-cap">Мастерство подачи</div>
    </div>
    <div class="gi">
      <img src="https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=800&q=80&fit=crop&auto=format"
           alt="Кухня" loading="lazy"
           onerror="this.src='https://images.unsplash.com/photo-1559410545-0bdcd187e0a6?w=800&q=80&fit=crop&auto=format'">
      <div class="gi-cap">Наши мастера</div>
    </div>
    <div class="gi">
      <img src="https://images.unsplash.com/photo-1476224203421-9ac39bcb3327?w=800&q=80&fit=crop&auto=format"
           alt="Цветные суши" loading="lazy"
           onerror="this.src='https://images.unsplash.com/photo-1553621042-f6e147245754?w=800&q=80&fit=crop&auto=format'">
      <div class="gi-cap">Традиционные роллы</div>
    </div>
    <div class="gi">
      <img src="https://images.unsplash.com/photo-1559410545-0bdcd187e0a6?w=800&q=80&fit=crop&auto=format"
           alt="Нигири" loading="lazy"
           onerror="this.src='https://images.unsplash.com/photo-1562802378-063ec186a863?w=800&q=80&fit=crop&auto=format'">
      <div class="gi-cap">Нигири премиум</div>
    </div>
    <div class="gi">
      <img src="https://images.unsplash.com/photo-1562802378-063ec186a863?w=800&q=80&fit=crop&auto=format"
           alt="Суши" loading="lazy"
           onerror="this.src='https://images.unsplash.com/photo-1535140728325-a4d3707eee61?w=800&q=80&fit=crop&auto=format'">
      <div class="gi-cap">Сеты и наборы</div>
    </div>
  </div>
</section>

<!-- DELIVERY -->
<section class="delivery" id="delivery">
  <div class="del-g">
    <div>
      <p class="slbl rv" style="color:var(--g)">Доставка</p>
      <h2 class="stit lght rv">БЫСТРО<br><em>И СВЕЖО</em></h2>
      <p class="del-body rv">Доставляем суши и роллы по всему городу за 45 минут. Минимальная сумма — 1 500₽. Специальные термосумки сохраняют идеальную температуру.</p>
      <a href="#order" class="del-btn rv"><span>ОФОРМИТЬ ЗАКАЗ</span></a>
    </div>
    <div class="del-steps">
      <div class="ds rv">
        <div class="ds-n">01</div>
        <div class="ds-t">Выберите блюда</div>
        <div class="ds-d">Более 240 позиций на любой вкус</div>
      </div>
      <div class="ds rv">
        <div class="ds-n">02</div>
        <div class="ds-t">Оформите заказ</div>
        <div class="ds-d">По телефону или через корзину на сайте</div>
      </div>
      <div class="ds rv">
        <div class="ds-n">03</div>
        <div class="ds-t">Получите заказ</div>
        <div class="ds-d">Курьер привезёт горячим через 45 минут</div>
      </div>
    </div>
  </div>
</section>

<!-- ORDER CTA -->
<section class="order" id="order">
  <div class="order-in">
    <p class="slbl rv">Сделать заказ</p>
    <h2 class="o-hed rv">ЗАКАЗАТЬ<br><em>СЕЙЧАС</em></h2>
    <p class="o-sub rv">Доставляем свежайшие роллы за 45 минут.<br>Работаем ежедневно с 10:00 до 23:00.</p>
    <div class="o-phones rv">
      <a href="tel:+78001234567" class="o-ph">+7 800 123-45-67</a>
      <a href="tel:+74951234567" class="o-ph">+7 495 123-45-67</a>
    </div>
    <a href="#" class="o-btn rv"><span>ОФОРМИТЬ ДОСТАВКУ</span></a>
    <div class="o-feats">
      <div class="rv"><div class="of-ic">🍱</div><div class="of-t">240+ позиций</div><div class="of-d">Огромный выбор</div></div>
      <div class="rv"><div class="of-ic">⚡</div><div class="of-t">45 минут</div><div class="of-d">Среднее время доставки</div></div>
      <div class="rv"><div class="of-ic">🌡</div><div class="of-t">Термосумки</div><div class="of-d">Всегда нужная температура</div></div>
      <div class="rv"><div class="of-ic">📍</div><div class="of-t">Весь город</div><div class="of-d">Все районы</div></div>
    </div>
  </div>
</section>

<!-- FOOTER -->
<footer>
  <div class="ft-g">
    <div>
      <div class="ft-logo">АВТОСУШИ<sup>•</sup></div>
      <p class="ft-tag">Японская кухня с европейской точностью. Ежедневно с 10:00 до 23:00.</p>
    </div>
    <div>
      <p class="ft-ht">Навигация</p>
      <ul class="ft-ul">
        <li><a href="#menu">Меню</a></li>
        <li><a href="#about">О нас</a></li>
        <li><a href="#gallery">Галерея</a></li>
        <li><a href="#delivery">Доставка</a></li>
      </ul>
    </div>
    <div>
      <p class="ft-ht">Контакты</p>
      <ul class="ft-ul">
        <li><a href="tel:+78001234567">+7 800 123-45-67</a></li>
        <li><a href="mailto:info@avtosushi.ru">info@avtosushi.ru</a></li>
        <li><a href="#">Instagram</a></li>
        <li><a href="#">Telegram</a></li>
      </ul>
    </div>
    <div>
      <p class="ft-ht">Режим работы</p>
      <ul class="ft-ul">
        <li><a href="#">Пн–Пт: 10:00 – 23:00</a></li>
        <li><a href="#">Сб–Вс: 11:00 – 00:00</a></li>
        <li><a href="#">Мин. заказ: 1 500₽</a></li>
        <li><a href="#">Доставка: 30–60 мин</a></li>
      </ul>
    </div>
  </div>
  <div class="ft-bot">
    <p class="ft-cp">© 2026 АВТОСУШИ · Все права защищены</p>
    <p class="ft-jp">美食の哲学</p>
  </div>
</footer>

<script>
// ── CURSOR ────────────────────────────────────────────────
const cd=document.getElementById('cd'),cr=document.getElementById('cr');
let mx=0,my=0,rx=0,ry=0;
document.addEventListener('mousemove',e=>{mx=e.clientX;my=e.clientY});
document.querySelectorAll('a,button').forEach(el=>{
  el.addEventListener('mouseenter',()=>document.body.classList.add('hov'));
  el.addEventListener('mouseleave',()=>document.body.classList.remove('hov'));
});
// white cursor on dark sections
document.querySelectorAll('.hero,.stats,.delivery,footer').forEach(el=>{
  const io=new IntersectionObserver(es=>es.forEach(e=>{
    document.body.classList.toggle('hov-light',e.isIntersecting);
  }),{threshold:.5});
  io.observe(el);
});
(function tick(){
  rx+=(mx-rx)*.13;ry+=(my-ry)*.13;
  cd.style.left=mx+'px';cd.style.top=my+'px';
  cr.style.left=rx+'px';cr.style.top=ry+'px';
  requestAnimationFrame(tick);
})();

// ── LOADER ────────────────────────────────────────────────
const _hideLdr=()=>{const l=document.getElementById('ldr');if(l&&!l.classList.contains('out'))l.classList.add('out');};
// Hide loader as soon as possible
document.addEventListener('DOMContentLoaded',()=>setTimeout(_hideLdr,800));
window.addEventListener('load',()=>setTimeout(_hideLdr,200));

// ── HERO LETTERS ──────────────────────────────────────────
function mkL(id,word){
  const el=document.getElementById(id);
  if(!el) return;
  [...word].forEach((c,i)=>{
    const s=document.createElement('span');
    s.className='L';
    s.textContent=c===' '?'\u00A0':c;
    s.style.animationDelay=(.7+i*.07)+'s';
    el.appendChild(s);
  });
}
mkL('hr1','GASTRO');
mkL('hr2','BISTRO');

// ── VIDEO: fade in when playing ───────────────────────────
// Inject video sources AFTER loader is gone (never blocks page load)
setTimeout(()=>{
  const hv=document.getElementById('hvid');
  if(!hv) return;
  hv.addEventListener('playing',()=>hv.classList.add('loaded'),{once:true});
  // Try sources one by one
  const srcs=[
    'https://assets.mixkit.co/videos/preview/mixkit-chef-preparing-a-meal-49-large.mp4',
    'https://assets.mixkit.co/videos/preview/mixkit-hands-of-a-chef-in-a-restaurant-kitchen-42816-large.mp4',
    'https://assets.mixkit.co/videos/preview/mixkit-asian-food-preparation-close-up-21994-large.mp4',
    'https://assets.mixkit.co/videos/preview/mixkit-cooking-in-a-wok-3989-large.mp4'
  ];
  let si=0;
  const tryNext=()=>{
    if(si>=srcs.length){hv.closest('.hero-vid').style.display='none';return;}
    hv.src=srcs[si++];
    hv.load();
    hv.play().catch(tryNext);
  };
  hv.addEventListener('error',tryNext,{once:true});
  tryNext();
},2600);

// ── MARQUEE ───────────────────────────────────────────────
const words=['АВТОСУШИ','ГАСТРО БИСТРО','ПРЕМИУМ ДОСТАВКА','СВЕЖИЕ РОЛЛЫ','日本料理','AUTHENTIC TASTE','С 2014 ГОДА','ЯПОНСКАЯ КУХНЯ'];
const mq=document.getElementById('mqt');
if(mq){
  for(let i=0;i<4;i++) words.forEach(w=>{
    const s=document.createElement('span');s.className='mi';
    s.innerHTML=w+' <span class="mi-d">✦</span> ';
    mq.appendChild(s);
  });
}

// ── MENU DATA ─────────────────────────────────────────────
// Confirmed-working Unsplash food photo IDs
const MENU=[
  {cat:'rolls',nm:'ФИЛАДЕЛЬФИЯ',ds:'Лосось, сливочный сыр, авокадо, красная икра',pr:'850 ₽',
   img:'https://images.unsplash.com/photo-1553621042-f6e147245754?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1559410545-0bdcd187e0a6?w=800&q=80&fit=crop&auto=format'},
  {cat:'rolls',nm:'ДРАКОН РОЛЛ',ds:'Угорь, авокадо, огурец, соус унаги, кунжут',pr:'920 ₽',
   img:'https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1562802378-063ec186a863?w=800&q=80&fit=crop&auto=format'},
  {cat:'rolls',nm:'САКУРА',ds:'Тунец, манго, кунжут, рисовый уксус, авокадо',pr:'890 ₽',
   img:'https://images.unsplash.com/photo-1562802378-063ec186a863?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1559410545-0bdcd187e0a6?w=800&q=80&fit=crop&auto=format'},
  {cat:'rolls',nm:'РАДУГА',ds:'Микс рыбы, авокадо, тобико, соус спайси',pr:'980 ₽',
   img:'https://images.unsplash.com/photo-1476224203421-9ac39bcb3327?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1553621042-f6e147245754?w=800&q=80&fit=crop&auto=format'},
  {cat:'nigiri',nm:'СЯКЕ НИГИРИ',ds:'Классическое нигири со свежим лососем',pr:'250 ₽',
   img:'https://images.unsplash.com/photo-1559410545-0bdcd187e0a6?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1562802378-063ec186a863?w=800&q=80&fit=crop&auto=format'},
  {cat:'nigiri',nm:'МАГУРО НИГИРИ',ds:'Нигири с отборным тунцом, васаби',pr:'280 ₽',
   img:'https://images.unsplash.com/photo-1535140728325-a4d3707eee61?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1559410545-0bdcd187e0a6?w=800&q=80&fit=crop&auto=format'},
  {cat:'nigiri',nm:'УНАГИ НИГИРИ',ds:'Жареный угорь, соус унаги, кунжут',pr:'320 ₽',
   img:'https://images.unsplash.com/photo-1582450871972-ab5ca641643d?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1562802378-063ec186a863?w=800&q=80&fit=crop&auto=format'},
  {cat:'sets',nm:'СЕТ ТОКИО',ds:'14 роллов · 8 нигири · мисо-суп · эдамаме',pr:'2 890 ₽',
   img:'https://images.unsplash.com/photo-1580822184713-fc5400e7fe10?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1476224203421-9ac39bcb3327?w=800&q=80&fit=crop&auto=format'},
  {cat:'sets',nm:'СЕТ ОСАКА',ds:'18 роллов · 10 нигири · мисо-суп · гуакамоле',pr:'3 490 ₽',
   img:'https://images.unsplash.com/photo-1553621042-f6e147245754?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=800&q=80&fit=crop&auto=format'},
  {cat:'sets',nm:'СЕТ КИОТО',ds:'24 ролла · 12 нигири · суп · темпура · роллы',pr:'4 290 ₽',
   img:'https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=800&q=80&fit=crop&auto=format',fb:'https://images.unsplash.com/photo-1580822184713-fc5400e7fe10?w=800&q=80&fit=crop&auto=format'},
];
const CLBL={rolls:'Роллы',nigiri:'Нигири',sets:'Сеты'};
let cart=0;

function fmenu(f,btn){
  document.querySelectorAll('.tab').forEach(t=>t.classList.remove('on'));
  btn.classList.add('on');
  const list=f==='all'?MENU:MENU.filter(x=>x.cat===f);
  const g=document.getElementById('mgrid');
  if(!g) return;
  g.innerHTML=list.map(d=>`
    <div class="mc">
      <div class="mc-img">
        <img src="${d.img}" alt="${d.nm}" loading="lazy"
             onerror="this.src='${d.fb}'">
        <div class="mc-img-fb">${CLBL[d.cat][0]}</div>
      </div>
      <div class="mc-bd">
        <p class="mc-cat">${CLBL[d.cat]}</p>
        <h3 class="mc-nm">${d.nm}</h3>
        <p class="mc-ds">${d.ds}</p>
        <div class="mc-ft">
          <span class="mc-pr">${d.pr}</span>
          <button class="mc-add" onclick="addC(this)">+</button>
        </div>
      </div>
    </div>`).join('');
  list.forEach((_,i)=>{
    const c=g.children[i];
    if(c){
      c.style.opacity='0';c.style.transform='translateY(26px)';
      setTimeout(()=>{
        c.style.transition='opacity .5s ease, transform .5s cubic-bezier(.22,1,.36,1)';
        c.style.opacity='1';c.style.transform='';
      },i*55+50);
    }
  });
}
function addC(btn){
  btn.classList.add('ok');btn.textContent='✓';
  setTimeout(()=>{btn.classList.remove('ok');btn.textContent='+';},1400);
  cart++;
  document.getElementById('cart').textContent=`КОРЗИНА\u00A0[${cart}]`;
}
fmenu('all',document.querySelector('.tab.on'));

// ── STATS COUNTER (fixed for non-numeric suffixes) ─────────────────────────
function animCount(el, targetNum, suffix){
  let n=0,step=Math.ceil(targetNum/40);
  const id=setInterval(()=>{
    n=Math.min(n+step,targetNum);
    el.textContent = n + (suffix || '');
    if(n>=targetNum) clearInterval(id);
  },30);
}
const statIO=new IntersectionObserver(es=>es.forEach(e=>{
  if(e.isIntersecting){
    const el=e.target;
    let raw = el.dataset.target;
    let suffix = '';
    let targetNum = parseInt(raw,10);
    if(isNaN(targetNum)) targetNum=0;
    if(raw.includes('%')) suffix='%';
    else if(raw.includes('+')) suffix='+';
    animCount(el, targetNum, suffix);
    statIO.unobserve(el);
  }
}),{threshold:.5});
document.querySelectorAll('.sn[data-target]').forEach(el=>statIO.observe(el));

// ── INTERSECTION OBSERVER (reveal) ───────────────────────
const revIO=new IntersectionObserver(es=>es.forEach(e=>{
  if(e.isIntersecting) e.target.classList.add('vis');
}),{threshold:.1});
document.querySelectorAll('.rv').forEach(el=>revIO.observe(el));

// ── NAV SCROLL ────────────────────────────────────────────
window.addEventListener('scroll',()=>{
  const nav = document.getElementById('nav');
  if(nav) nav.classList.toggle('scr',window.scrollY>80);
});
</script>
</body>
</html>"""

@app.route("/")
def home():
    return PAGE

if __name__ == "__main__":
    app.run(debug=True, port=8080)
