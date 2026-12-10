#!/usr/bin/env python3
"""Builds the Concept B prototype pages from shared header, menu, and footer."""
import pathlib, re

OUT = pathlib.Path(__file__).parent

CSS = r'''
  :root{
    --night:#0E2229; --night-2:#163440; --teal:#185568; --teal-light:#5C9DA5; --teal-pale:#A9CBD1;
    --sun:#E3A538; --sun-deep:#C98A1E; --ink:#15262C; --ink-2:#4A5C62; --line:#D7E2E5; --paper:#FFFFFF; --mist:#F1F6F7;
    --sans:"Public Sans","Helvetica Neue",Arial,sans-serif; --serif:"Merriweather",Georgia,serif;
    --max:1280px; --gutter:clamp(20px,4vw,56px); --radius:8px;
    --focus:0 0 0 3px #fff,0 0 0 6px var(--sun);
  }
  *,*::before,*::after{box-sizing:border-box}
  @media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
  body{margin:0;font-family:var(--sans);font-size:1.0625rem;line-height:1.6;color:var(--ink);background:var(--paper)}
  .body p,.cards3 p,.card p,.subs p,.t p,.way p,.mbody p,.tile p,.pcard p,.doc p,figcaption{line-height:1.45}
  img{max-width:100%;height:auto;display:block}
  a{color:var(--teal);text-decoration:underline;text-underline-offset:.3em;text-decoration-thickness:1px}
  :focus-visible{outline:none;box-shadow:var(--focus);border-radius:4px}
  h1,h2,h3{margin:0;line-height:1.1;letter-spacing:-.015em;text-wrap:balance}
  h1{font-family:var(--serif);font-size:clamp(2.4rem,5.6vw,4.6rem);font-weight:900;color:#fff;letter-spacing:-.01em}
  h2{font-family:var(--serif);font-size:clamp(1.6rem,2.8vw,2.3rem);font-weight:900;color:var(--night);letter-spacing:-.005em}
  h3{font-size:1.2rem;font-weight:700;line-height:1.25;text-wrap:pretty}
  p{margin:0 0 1em}
  .wrap{max-width:none;margin:0 auto;padding:0 clamp(20px,5vw,96px)}
  .wide{max-width:none;padding:0 clamp(20px,5vw,96px)}
  .prose,.art-body,.art-head,.two-col,.layout,.dri-grid,.feed,.day,.reqform,.form,.ok{max-width:none}
  .two-col{grid-template-columns:minmax(0,1fr) 380px}
  .art-body p,.prose p,.prose li,.content p,.content li{max-width:72ch}
  .skip{position:absolute;left:var(--gutter);top:-100px;background:var(--sun);color:var(--ink);padding:.75rem 1rem;z-index:200;font-weight:700;text-decoration:none}
  .skip:focus{top:12px}
  .btn{display:inline-flex;align-items:center;gap:.5rem;min-height:48px;padding:.65rem 1.3rem;font:700 1rem/1.2 var(--sans);text-decoration:none;border-radius:999px;border:2px solid transparent;cursor:pointer}
  .btn svg{width:16px;height:16px;flex:none}
  .btn-sun{background:var(--sun);color:var(--ink)}
  .btn-sun:hover{background:#F0B651;color:var(--ink)}
  .btn-ghost{color:#fff;border-color:rgba(255,255,255,.7);background:transparent}
  .btn-ghost:hover{background:rgba(255,255,255,.12);border-color:#fff;color:#fff}
  .btn-dark{background:var(--night);color:#fff}
  .btn-dark:hover{background:var(--teal);color:#fff}
  .btn-outline{color:var(--night);border-color:var(--night);background:transparent}
  .btn-outline:hover{background:var(--night);color:#fff}
  .visually-hidden{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
  section.band{padding-top:clamp(3rem,6vw,5.5rem);padding-bottom:clamp(3rem,6vw,5.5rem)}
  main{padding-bottom:clamp(2.5rem,5vw,4.5rem)}
  main>.band:last-child,main>.dark-band:last-child,main>.req:last-child,main>.annual:last-child,main>.media-cta:last-child,main>.form-band:last-child,main>.join-band:last-child,main>.appointees:last-child,main>.types:last-child{margin-bottom:calc(-1*clamp(2.5rem,5vw,4.5rem))}
  .sec-head{display:flex;align-items:flex-end;justify-content:space-between;gap:1rem;flex-wrap:wrap;margin-bottom:1.75rem}.sec-head:has(>h2+p){display:block}
  .sec-head p{margin:.5rem 0 0;color:var(--ink-2);max-width:40em}
  .concept-note{background:#FBEFD3;color:#5A4414;font-size:.9rem}
  .concept-note .wrap{padding:.5rem var(--gutter)}

  /* ---------- Header ---------- */
  header.site{background:var(--teal);color:#fff;position:sticky;top:0;z-index:50}
  .bar{display:flex;align-items:center;gap:1.25rem;min-height:84px}
  .bar-left{display:flex;align-items:center;gap:.75rem;margin-left:1.5rem}
  .bar-right{display:flex;align-items:center;justify-content:flex-end;gap:.25rem;margin-left:auto}
  .logo{display:flex;align-items:center;flex:none}
  .logo img{width:min(250px,44vw)}
  .explore{display:inline-flex;align-items:center;gap:.6rem;min-height:48px;padding:0 1.1rem;background:transparent;border:2px solid rgba(255,255,255,.55);border-radius:999px;color:#fff;font:700 1rem/1 var(--sans);cursor:pointer}
  .explore:hover,.explore[aria-expanded="true"]{background:#fff;color:#084051;border-color:var(--sun);outline:none;box-shadow:0 0 0 .75px var(--sun)}
  .explore .plus{width:11px;height:11px;position:relative}
  .explore .plus::before,.explore .plus::after{content:"";position:absolute;background:currentColor;border-radius:1px;inset:4.75px 0;transition:transform .2s}
  .explore .plus::after{inset:0 4.75px}
  .explore[aria-expanded="true"] .plus::after{transform:rotate(90deg)}
  .search{display:flex;align-items:center;background:transparent;border-radius:999px;padding:0 .25rem 0 1rem;min-height:48px;border:2px solid rgba(255,255,255,.55)}
  .search input{background:transparent;border:0;color:#fff;font:700 1rem var(--sans);width:180px;min-width:0}
  .search input::placeholder{color:#fff;opacity:1;font-weight:700}
  .search input:focus,.search input:focus-visible{outline:none;box-shadow:none}
  .search button:focus-visible{box-shadow:none}
  .search:focus-within{outline:none;background:#fff;border-color:var(--sun);box-shadow:0 0 0 .75px var(--sun)}
  .search:focus-within input,.search:focus-within button{color:#084051}
  .search:focus-within input::placeholder{color:#084051;opacity:1}
  .search button{width:40px;height:40px;border:0;background:transparent;color:#fff;border-radius:50%;display:grid;place-items:center;cursor:pointer}
  .search button:hover{background:none}
  .search button svg{transition:transform .18s ease}
  .search button:hover svg,.search button:focus-visible svg{transform:translateY(-1px) scale(1.06)}
  .search button:active svg{transform:scale(.95)}
  @media (prefers-reduced-motion:reduce){.search button svg{transition:none}}
  .search svg{width:20px;height:20px}
  .top-links{display:flex;gap:.25rem;position:relative}
  .top-links a,.top-links button{color:#fff;text-decoration:none;font:600 1rem var(--sans);padding:.75rem .85rem;border-radius:999px;background:none;border:0;cursor:pointer;display:inline-flex;align-items:center;gap:.4rem;white-space:nowrap}
  .top-links a:hover,.top-links button:hover,.top-links button[aria-expanded="true"]{background:none;text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:7px;text-decoration-thickness:1.6px}
  .top-links a[aria-current="page"]{text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:7px;text-decoration-thickness:1.6px}
  .top-links svg{width:12px;height:12px}
  .drop{position:absolute;right:0;top:calc(100% + 20px);background:#084052;color:#fff;border-radius:0 0 16px 16px;min-width:320px;width:max-content;max-width:min(440px,92vw);padding:1.5rem 1.75rem 1.5rem;display:none;box-shadow:0 18px 30px -8px rgba(0,0,0,.45);border:0;clip-path:inset(0 -40px -60px -40px)}
  .drop[data-open="true"]{display:block}
  .drop.wide{width:min(920px,calc(100vw - 2*clamp(20px,5vw,96px)));max-width:none;padding:1.75rem 2rem 2rem}
  .top-links:has(.drop.wide[data-open="true"]),.dd:has(.drop.wide[data-open="true"]){position:static}
  .drop.wide{right:clamp(20px,5vw,96px);top:calc(100% - 4px)}
  .drop-grid{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:clamp(2rem,4vw,3.5rem);align-items:start}
  .drop.wide .p-feat+.mev-wrap .mev-list{grid-template-columns:1fr!important}
  .top-links .drop .p-feat h3 a,.top-links .drop .mev a{font-weight:700}
  .top-links .drop .p-feat h3 a,.top-links .drop .mev a,.top-links .drop .mev-all{display:inline;padding:0;border-radius:0;background:none;white-space:normal;font-size:inherit}
  .top-links .drop .mev a{display:block}
  .top-links .drop .mev-all{display:inline-flex}
  @media (max-width:1000px){.drop-grid{grid-template-columns:1fr}.drop.wide{max-height:calc(100vh - 110px);overflow:auto}}
  .drop .drop-title{display:flex;align-items:center;gap:.6rem;font-size:1.3rem;line-height:1.15;font-weight:800;color:#fff;margin-bottom:1rem;padding-bottom:1rem;border-bottom:1px solid rgba(255,255,255,.14);text-decoration:none;letter-spacing:-.01em;white-space:nowrap}
  .drop .drop-title:hover{color:#fff;text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:7px;text-decoration-thickness:1.6px}
  .drop .arrow{width:17px;height:17px;min-width:17px;max-width:17px;min-height:17px;max-height:17px;aspect-ratio:1;padding:0;box-sizing:border-box;line-height:0;align-self:center;border-radius:50%;background:var(--sun);color:var(--ink);display:inline-grid;place-items:center;flex:none}
  .drop .arrow svg{width:10px;height:10px;display:block}
  .drop ul{list-style:none;margin:0;padding:0}
  .top-links .drop li a{display:block;color:#fff;font-weight:500;line-height:1.35;padding-top:.6rem;padding-bottom:.6rem;text-decoration:none;text-underline-offset:5px;text-decoration-thickness:1px;border-radius:0;white-space:normal}
  .top-links .drop li a:hover{background:none;text-decoration:none;color:var(--sun)}
  .top-links .drop .drop-title,.top-links .drop .drop-title:hover{background:none;border-radius:0}
  .top-links .drop .drop-title,.top-links .drop li a{padding-left:0;padding-right:0}
  .top-links .drop .drop-title{padding-top:0;margin-bottom:.4rem}
  @media (max-width:1320px){.top-links a,.top-links button{padding:.75rem .55rem;font-size:.93rem}.search input{width:120px}.bar{gap:.75rem}.bar-left{margin-left:.75rem}}
  @media (max-width:1120px){.search{padding:0;width:48px;height:48px;justify-content:center}.search input{display:none}.explore{padding:0 .8rem}.logo img{width:200px}.bar-left{gap:.25rem}}
  @media (max-width:900px){.bar{gap:.5rem}.logo img{width:min(190px,44vw)}.top-links a,.top-links button{padding:.75rem .45rem;font-size:.92rem}.plus-link{font-size:.9rem!important}.bar-left{margin-left:0;gap:.25rem}}
  @media (max-width:640px){.top-links{display:none}.bar-left{margin-left:auto}}
  .m-only{display:none}
  @media (max-width:900px){.m-only{display:block}}

  @media (max-width:1120px){.bar-left{gap:.5rem!important}}
  .dd{position:relative;align-self:stretch;display:flex;align-items:center}
  .bar>.top-links{align-self:stretch}
  .top-links .dd>.drop{top:100%!important}
  .plus-link{font-weight:800!important;display:inline-flex;align-items:center;gap:.45rem}
  .top-links a.plus-link,.top-links a.plus-link:hover,.top-links a.plus-link[aria-current="page"]{background:none;padding:.75rem .5rem;text-decoration:none}
  .plus-link .live{transition:background-color .15s,color .15s;font-size:.72rem!important;padding:.2rem .55rem!important}
  .live{display:inline-block;font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;font-size:.72rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;padding:.2rem .55rem;border:1.5px solid #E3A538;color:#E3A538;border-radius:2px;line-height:1.25}
  .plus-link:hover .live,.plus-link[aria-current="page"] .live{background:#E3A538;border-color:#E3A538;color:#15262C}
  .top-links button[aria-current="page"]{text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:7px;text-decoration-thickness:1.6px}
  .subnav{background:#c5dcdf;border-top:0}
  .scroll-strip{position:relative}
  .scroll-strip ul{cursor:grab;user-select:none;scroll-behavior:auto}
  .scroll-strip ul.dragging{cursor:grabbing}
  .scroll-strip ul.dragging a{pointer-events:none}
  .strip-arrow{position:absolute;top:50%;transform:translateY(-50%);z-index:3;width:34px;height:34px;border-radius:50%;border:1px solid rgba(255,255,255,.35);background:var(--teal);color:#fff;display:grid;place-items:center;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.35)}
  .strip-arrow svg{width:12px;height:12px;display:block}
  .strip-arrow{padding:0;line-height:0}
  .strip-arrow:hover{background:var(--sun);color:var(--ink);border-color:var(--sun)}
  .strip-arrow[hidden]{display:none}
  .strip-arrow.prev{left:8px}.strip-arrow.next{right:8px}
  .ptabs .strip-arrow{top:calc(50% + 1px)}
  .subnav .strip-arrow{top:calc(50% - 1.75px)}
  .row-strip .scroller{scroll-snap-type:x proximity}
  .row-strip .strip-arrow{top:calc(.25rem + min(300px,78vw)*9/32);width:44px;height:44px;border-color:rgba(255,255,255,.5)}
  .row-strip .strip-arrow svg{width:14px;height:14px}
  .row-strip .strip-arrow.prev{left:-12px}.row-strip .strip-arrow.next{right:-12px}
  @media (hover:none){.strip-arrow{display:none}}
  .subnav ul{list-style:none;margin:0;padding:0 clamp(20px,5vw,96px);display:flex;justify-content:safe center;gap:.25rem;overflow-x:auto;scrollbar-width:none}
  .subnav a{display:block;color:var(--teal);text-decoration:none;font-weight:700;font-size:.95rem;padding:.9rem .8rem;white-space:nowrap;border-bottom:4px solid transparent}
  .subnav a:hover{color:#084052;border-bottom-color:var(--sun)}
  .subnav a[aria-current="page"]{border-bottom-color:var(--sun)}
  @media (max-width:900px){.subnav ul{justify-content:flex-start}}

  /* ---------- Explore menu ---------- */
  .mega{display:none;background:#084052;color:#fff;border-top:1px solid rgba(255,255,255,.12);position:absolute;left:0;right:0;top:100%;max-height:calc(100vh - 76px);overflow:auto;box-shadow:0 30px 60px rgba(0,0,0,.45)}
  .mega[data-open="true"]{display:block}
  .search input,.search input::placeholder{font-family:var(--serif)}
  @media (min-width:1121px){.explore,.search{min-height:40px}.explore{padding:0 .95rem}.search button{width:34px;height:34px}.search svg{width:18px;height:18px}}
  .sections button,.sections a,.top-links button[aria-controls],.explore,.top-links .drop .drop-title,.p-title{font-family:var(--serif)!important;font-weight:700}
  .mega .wrap{display:grid;grid-template-columns:250px minmax(0,1fr);gap:4rem;padding-top:2.25rem;padding-bottom:2.75rem}
  .sections{list-style:none;margin:0;padding:0;border-right:1px solid rgba(255,255,255,.18)}
  .sections button,.sections a{display:block;width:100%;text-align:left;background:none;border:0;color:#fff;font:500 1.05rem/1.3 var(--sans);padding:.55rem 1rem .55rem 0;cursor:pointer;text-decoration:none}
  .sections button[aria-selected="true"],.sections button:hover,.sections a:hover{color:#fff;text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:7px;text-decoration-thickness:1.6px}
  .sections button[aria-selected="true"]{font-weight:700;text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:7px;text-decoration-thickness:1.6px}
  .sections .lang{margin-top:.75rem;padding-top:.75rem;border-top:1px solid rgba(255,255,255,.18)}
  .sections .grp{margin-top:.6rem;padding-top:.6rem;border-top:1px solid rgba(255,255,255,.18);margin-right:1.75rem}
  .sections .m-only a{font-weight:700}
  .panel{display:none}
  .panel[data-active="true"]{display:block}
  .back{display:none}
  .label{font-size:.8rem;font-weight:700;color:var(--teal-pale);margin:0 0 1rem;letter-spacing:.04em;text-transform:uppercase}
  .panel-grid{display:grid;grid-template-columns:minmax(0,520px) minmax(0,1fr);gap:clamp(2.5rem,4vw,5rem);align-items:start}
  .p-title{display:inline-flex;align-items:center;gap:.7rem;font-weight:800;font-size:1.5rem;line-height:1.15;color:#fff;text-decoration:none;margin-bottom:1rem;letter-spacing:-.01em;white-space:nowrap}
  .p-title:hover{color:#fff;text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:7px;text-decoration-thickness:1.6px}
  .p-title .arrow{width:18px;height:18px;min-width:18px;max-width:18px;min-height:18px;max-height:18px;aspect-ratio:1;padding:0;box-sizing:border-box;line-height:0;align-self:center;border-radius:50%;background:var(--sun);color:var(--ink);display:inline-grid;place-items:center;flex:none}
  .p-title .arrow svg{width:11px;height:11px;display:block}
  .p-links{list-style:none;margin:0;padding:0;max-width:520px}
  .p-links li{border-bottom:1px solid rgba(255,255,255,.2)}
  .p-links a{display:flex;justify-content:space-between;align-items:center;gap:1rem;color:#fff;text-decoration:none;font-weight:500;padding-top:.7rem;padding-bottom:.7rem}
  .p-links a svg{width:16px;height:16px;flex:none;color:var(--sun)}
  .p-links a:hover{color:var(--sun)}
  .p-feat{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.5rem}
  .p-feat li{display:grid;grid-template-rows:auto 1fr;gap:.75rem;align-items:start;position:relative}
  .p-feat img{border-radius:6px;aspect-ratio:16/9;object-fit:cover;width:100%}
  .kind{display:block;font-size:.78rem;font-weight:700;color:var(--teal-pale);letter-spacing:.04em;text-transform:uppercase}
  .p-feat h3{font-size:1.1rem;margin-top:.25rem;line-height:1.35}
  .p-feat h3 a{color:#fff;text-decoration:none}
  .p-feat h3 a::after{content:"";position:absolute;inset:0}
  .p-feat li:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .p-feat .meta{display:block;font-size:.8rem;color:#B9CDD3;margin-top:.35rem}
  .mission{margin:0 0 2rem;padding-bottom:2rem;border-bottom:1px solid rgba(255,255,255,.14);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:clamp(2rem,4vw,4rem);align-items:center}
  .mission .m-logo{width:clamp(120px,10vw,160px);height:auto;background:#fff;border-radius:12px}
  @media (max-width:700px){.mission{grid-template-columns:1fr}.mission .m-logo{display:none}}
  .logo img.logo-word{width:auto;height:58px}
  @media (max-width:900px){.logo img.logo-word{height:48px}}
  @media (max-width:380px){.logo img.logo-word{height:42px;width:auto}}
  .mission .m-text{font-family:var(--serif);font-weight:700;font-size:clamp(1.1rem,1.3vw,1.35rem);line-height:1.45;color:#fff;max-width:56em;margin:.25rem 0 1rem}
  .feat{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem}
  .mev a{display:block}
  .p-feat{grid-template-columns:1fr!important;gap:1rem}
  .p-feat li{grid-template-columns:128px minmax(0,1fr)!important;grid-template-rows:none!important;gap:0 1rem!important}
  .p-feat img{aspect-ratio:16/10!important}
  .p-feat h3{font-size:.98rem!important;margin-top:.15rem}
  .p-feat+.mev-wrap .mev-list{grid-template-columns:1fr!important;gap:1rem}
  .p-feat+.mev-wrap .mev{grid-template-columns:64px minmax(0,1fr);gap:0 1rem;align-items:start}
  .p-feat+.mev-wrap .mev .d{height:64px;display:flex;flex-direction:column;justify-content:center;border-radius:6px}
  .p-feat+.mev-wrap .mev .d span{font-size:.72rem}.p-feat+.mev-wrap .mev .d b{font-size:1.5rem}
  .p-feat+.mev-wrap .mev a{font-size:.98rem;line-height:1.3;margin-top:.15rem}
  @media (max-width:540px){.p-feat+.mev-wrap .mev-list{grid-template-columns:1fr!important}}
  .mcontact{margin-top:1.75rem}
  .mc{display:grid;grid-template-columns:52px minmax(0,1fr);gap:.9rem;align-items:center;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);border-radius:8px;padding:.9rem 1rem;max-width:520px}
  .mc .av{width:52px;height:52px;border-radius:50%;background:var(--teal);color:#fff;display:grid;place-items:center;font-weight:800}
  .mc b{display:block;color:#fff}
  .mc span:not(.av){display:block;font-size:.85rem;color:#B9CDD3;line-height:1.4}
  .mc a{color:#fff}
  .home-row{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(2rem,4vw,4rem);align-items:start}
  .home-row .feat{grid-template-columns:1fr;gap:1rem}
  .home-row .feat article{display:grid;grid-template-columns:128px minmax(0,1fr);gap:0 1rem;align-items:start}
  .home-row .feat article img{grid-row:1/span 3;aspect-ratio:16/10}
  .home-row .feat .kind{margin-top:0}
  .home-row .feat h3{font-size:.98rem;margin-top:.15rem}
  .home-row .mev-wrap{margin-top:0;padding-top:0;border-top:0}
  .p-feat+.mev-all,.feat+.mev-all{margin-top:1rem}
  .p-feat+.mev-all+.mev-wrap{margin-top:1.5rem}
  .home-row .mev-list{grid-template-columns:1fr!important;gap:1rem}
  .home-row .mev{grid-template-columns:64px minmax(0,1fr);gap:0 1rem;align-items:start;min-height:80px}
  .home-row .mev .d{height:64px;display:flex;flex-direction:column;justify-content:center;border-radius:6px}
  .home-row .mev .d span{font-size:.72rem}.home-row .mev .d b{font-size:1.5rem}
  .home-row .mev a{font-size:.98rem;margin-top:.15rem}
  @media (max-width:1100px){.home-row{grid-template-columns:1fr}.home-row .mev-wrap{margin-top:.5rem;padding-top:1.5rem;border-top:1px solid rgba(255,255,255,.14)}}
  .mev-wrap{margin-top:1.75rem;padding-top:1.5rem;border-top:1px solid rgba(255,255,255,.14)}
  .mev-list{list-style:none;margin:0;padding:0;display:grid;gap:.85rem}
  .mev{display:grid;grid-template-columns:56px minmax(0,1fr);gap:.9rem;align-items:center}
  .mev .d{display:block;text-align:center;border-radius:6px;padding:.35rem .25rem;line-height:1.05}
  .mev .d span{display:block;font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.05em}
  .mev .d b{display:block;font-size:1.35rem;font-weight:800}
  .mev a{color:#fff;font-weight:700;text-decoration:none;line-height:1.3}
  .mev a:hover{text-decoration:underline;text-decoration-color:var(--sun)}
  .mev div span{display:block;font-size:.82rem;color:#B9CDD3;margin-top:.15rem}
  .mev-all{display:inline-flex;align-items:center;gap:.35rem;margin-top:.75rem;color:#fff;font-weight:600;font-size:.86rem!important;line-height:1.3;text-decoration:none}
  .mev-all svg{width:12px;height:12px;flex:none;color:var(--sun)}
  #mega .mev-all,.top-links .drop .mev-all{margin-top:1.25rem!important}
  #mega .m-text{margin-bottom:0!important}
  .fit-hide{display:none!important}
  #mega .panel-grid .mev-list{grid-template-columns:minmax(0,1fr)!important}
  #mega .p-feat li,.top-links .drop .p-feat li,#mega .home-row .feat article{align-items:stretch!important;min-height:64px}
  #mega .p-feat li>img,.top-links .drop .p-feat li>img,#mega .home-row .feat article>img{aspect-ratio:auto!important;height:0;min-height:100%;width:100%;object-fit:cover;align-self:stretch}
  #mega .p-feat li>div{align-self:center}
  #mega .p-feat .kind,#mega .home-row .feat .kind{margin-top:0!important;display:block;line-height:1.2}
  #mega .p-feat .meta,#mega .home-row .feat .meta{margin-bottom:0;line-height:1.2}
  #mega .mev,.top-links .drop .mev{align-items:stretch!important;min-height:0!important}
  #mega .mev .d,.top-links .drop .mev .d{display:flex!important;flex-direction:column;justify-content:center;height:auto!important;min-height:52px;align-self:stretch}
  #mega .mev>div,.top-links .drop .mev>div{align-self:center}
  #mega .mev>div>a,.top-links .drop .mev>div>a{margin-top:0!important;display:block}
  .mev-all:hover{text-decoration:none;color:var(--sun)}
  @media (min-width:1301px){.feat+div .mev-list,.mev-wrap .mev-list{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}}
  .feat article{position:relative}
  .feat img{border-radius:6px;aspect-ratio:16/9;object-fit:cover;width:100%}
  .feat .kind{margin-top:.75rem}
  .feat h3{font-size:1.05rem;margin-top:.3rem;line-height:1.35}
  .feat h3 a{color:#fff;text-decoration:none}
  .feat h3 a::after{content:"";position:absolute;inset:0}
  .feat article:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .feat .meta{display:block;font-size:.8rem;color:#B9CDD3;margin-top:.35rem}
  @media (max-width:1300px){.panel-grid{grid-template-columns:minmax(0,1fr)}.p-links{max-width:none}.p-feat li{grid-template-columns:140px minmax(0,1fr);grid-template-rows:none;gap:1rem}.p-feat img{aspect-ratio:16/10}.p-feat h3{font-size:1rem}}
  @media (max-width:700px){.p-feat,.feat{grid-template-columns:minmax(0,1fr)}.feat article{display:grid;grid-template-columns:120px minmax(0,1fr);gap:0 1rem}.feat article img{grid-row:span 3}.feat .kind{margin-top:0}}
  @media (max-width:900px){
    .p-title{white-space:normal}
    .mega .wrap{display:block;padding-top:.5rem;padding-bottom:1.5rem}
    .sections{border-right:0}
    .sections li{border-top:0;border-bottom:1px solid rgba(255,255,255,.12)}
    .sections .grp{margin:0;padding-top:0;border-top:0}
    .sections button,.sections a{padding-top:.9rem;padding-bottom:.9rem;font-size:1.1rem;display:flex;justify-content:space-between;align-items:center}
    .sections button::after{content:"";width:10px;height:10px;border-right:2px solid currentColor;border-top:2px solid currentColor;transform:rotate(45deg);margin-right:.5rem}
    .sections button[aria-selected="true"]{text-decoration:none;font-weight:500;color:#fff}
    .mega[data-drill="true"] .sections{display:none}
    .mega:not([data-drill="true"]) .panels{display:none}
    .back{display:inline-flex;align-items:center;gap:.5rem;background:none;border:0;color:var(--teal-pale);font:600 1rem var(--sans);padding:.9rem 0;margin-bottom:1rem;cursor:pointer}
    .back::before{content:"";width:7px;height:7px;flex:none;margin-left:2px;border-left:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg)}
    .panel-grid{grid-template-columns:1fr;gap:1.5rem}
    .p-links{max-width:none}
    .p-feat{grid-template-columns:1fr}.p-feat li{grid-template-columns:120px 1fr}
    .feat{grid-template-columns:1fr}
    .feat article:nth-child(n+3){display:none}
  }

  /* ---------- Shared page pieces ---------- */
  .page-hero{position:relative;min-height:min(52vh,460px);display:flex;align-items:flex-end;color:#fff;background:var(--night)}
  .page-hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .page-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,.3) 0%,rgba(14,34,41,.62) 45%,rgba(14,34,41,.92) 100%)}
  .page-hero .wrap{position:relative;z-index:2;padding-top:5rem;padding-bottom:2.5rem;width:100%}
  .page-hero h1{font-size:clamp(2.2rem,4.5vw,3.6rem)}
  .page-hero p{font-size:clamp(1.05rem,1.4vw,1.25rem);max-width:40em;color:#E6EEF0;margin:1rem 0 0}
  .crumbs{font-size:.9rem;color:#C7D7DC;margin-bottom:1.25rem;line-height:1.5}
  .page-hero .crumbs{margin-bottom:1.5rem}
  .crumbs .sep{opacity:.7;margin:0 .2rem;font-size:1.15em;line-height:1}
  .crumbs a{color:#fff}
  .page-hero .crumbs{color:#E6EEF0!important;text-shadow:0 1px 3px rgba(0,0,0,.55)}
  .page-hero .crumbs a{color:#fff!important;text-decoration-color:rgba(255,255,255,.7);text-underline-offset:3px}
  .ph .crumbs,.eh .crumbs,.oh .crumbs,.lh .crumbs,.ih .crumbs,.ah .crumbs,.gh .crumbs,.mh .crumbs,.art-head .crumbs,.ric-head .crumbs,.vh .crumbs,.ch .crumbs,.tools-head .crumbs{margin-bottom:1.25rem}
  .scroller{display:flex;gap:1rem;overflow-x:auto;scroll-snap-type:x mandatory;padding-top:.25rem;padding-bottom:1rem;scrollbar-width:thin;scrollbar-color:var(--teal-light) transparent}
  .scroller>*{scroll-snap-align:start;flex:0 0 min(300px,78vw);min-width:0}
  .scroll-nav{display:flex;gap:.5rem}
  .scroll-nav button{width:44px;height:44px;border-radius:50%;border:2px solid currentColor;background:transparent;color:inherit;cursor:pointer;display:grid;place-items:center}
  .scroll-nav button:hover{background:var(--sun);color:var(--ink);border-color:var(--sun)}
  .scroll-nav svg{width:18px;height:18px}
'''


# ---- event color and image by body ----
EV_STYLE=[('CEDS','#5C6B8A','#fff','skyline.jpg'),('Economic Development','#5C6B8A','#fff','skyline.jpg'),('Coastal Master Plan','#C97A1F','#fff','seagrass.jpg'),('Agency on Bay','#E59641','#fff','mangrove.jpg'),('ABCM','#E59641','#fff','mangrove.jpg'),('Nominating','#3F7F88','#fff','council.jpg'),('Executive Budget','#3F7F88','#fff','council.jpg'),('Council Meeting','#185568','#fff','council.jpg'),('LEPC','#D8402B','#fff','standing-water.jpg'),('Emergency Planning','#D8402B','#fff','standing-water.jpg'),('Stormwater','#3F7F88','#fff','river.jpg'),('Resiliency Coalition','#C97A1F','#fff','summit.jpg'),('Coalition','#C97A1F','#fff','summit.jpg'),('Summit','#A3561A','#fff','summit.jpg'),('Awards','#E59641','#fff','summit-collage.jpg'),('Phoenix','#D8402B','#fff','phoenix.jpg'),('Geospatial','#185568','#fff','map.jpg'),('Economic Prosperity','#5C6B8A','#fff','skyline.jpg'),('Work Group','#C97A1F','#fff','seagrass.jpg'),('Scenic','#4F7A3A','#fff','pier.jpg')]
import re as _re
def staff_photo(name):
    import unicodedata as _ud
    base = _ud.normalize('NFKD', name.split(',')[0]).encode('ascii', 'ignore').decode().lower()
    slug = _re.sub(r'[^a-z]+', '-', base).strip('-')
    for d in ('staff', 'council'):
        if (OUT/'img'/d/f'{slug}.jpg').exists(): return f'img/{d}/{slug}.jpg'
    return None
def ev_style(title, typ=''):
    for k,bg,fg,img in EV_STYLE:
        if k.lower() in (title+' '+typ).lower(): return bg,fg,img
    return '#185568','#fff','council.jpg'

SVG_ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SVG_CHEV = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M1 4l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'

SECTIONS = [
 ('news','News and Events',['News Releases','Recently Published','In the News','Council Newsletter','Events and Meetings Calendar','Meeting Recordings','Regional Resiliency Summit','Future of the Region Awards','Subscribe to Email Updates'],
  [('img9079.jpg','Award','TBRPC Honored With 2026 Impact Award From NADO','November 23, 2026'),('oaks.jpg','Report','Tampa Bay’s Regional Tree Canopy: Current Management and Opportunities for Growth','October 12, 2026')]),
 ('resiliency','Resiliency Planning',['Tampa Bay Regional Resiliency Coalition','Coalition Work Groups','Regional Resiliency Action Plan','Tampa Bay Coastal Master Plan','Military Installation Resilience Review','Regional Resiliency Summit'],
  [('summit.jpg','Event','Registration Is Open for the 2027 Regional Resiliency Summit','November 19, 2026'),('cover-roadmap.jpg','Map','Resilience Roadmap: Vulnerability Assessments Across the Region','Updated monthly')]),
 ('emergency','Emergency Management',['Disaster Preparedness and Recovery','Project Phoenix Hurricane Simulation','Hazard Mitigation and Vulnerability Assessments','Tampa Bay Local Emergency Planning Committee','Hurricane Resource Hub','Disaster Recovery Hub'],
  [('phoenix.jpg','Program','Project Phoenix: a Hurricane Simulation for the Tampa Bay Region','Exercise'),('flooding.jpg','Resource','Hurricane Preparedness Resources for Residents and Local Governments','September 3, 2026')]),
 ('environment','Environmental Planning',['Agency on Bay and Coastal Management','Stormwater Outreach and Education Funding','Stormwater Education and Training Committee','Clean Air Tampa Bay','Tampa Bay Coastal Master Plan','Bay Soundings'],
  [('seagrass.jpg','Plan','Tampa Bay Coastal Master Plan: Living Shorelines and Seagrass','Joint workgroup Dec 3'),('oaks.jpg','Report','Tampa Bay’s Regional Tree Canopy: Current Management and Opportunities','October 12, 2026')]),
 ('economy','Economic Development',['Economic Development District (CEDS and EDA)','Comprehensive Economic Development Strategy','Economic and Fiscal Impact Analysis','Data Center Resource Hub'],
  [('cover-trails.jpg','Award','Award of Merit for the Economic Analysis of Multi-Use Trails in Hillsborough County','November 19, 2026'),('datacenter.jpg','Resource','Data Center Resource Hub for Local Governments','August 6, 2026')]),
 ('data','Data & Technology',['GeoHub: Regional GIS Data','Regional Information Center','Open Data Portal','Planning and Design Visualization','StoryMaps and Resource Hubs','Drone Program'],
  [('map.jpg','Tool','Explore the Regional GeoHub','Open data'),('clearwater.jpg','Project','Visualizing Downtown Clearwater: 3D Flythrough and Augmented Reality','September 29, 2026')]),
 ('services','Services',['All Services','Planning and Policy','Data, Analysis, and Modeling','GIS and Mapping','Visualization and Civic Technology','Emergency Management Support','Grants, Funding, and Coordination','Request Technical Assistance'],
  [('cover-trails.jpg','Analysis','Economic Analysis of Multi-Use Trails in Hillsborough County','Technical assistance for Hillsborough TPO'),('clearwater.jpg','Visualization','Downtown Clearwater in 3D and Augmented Reality','For the City of Clearwater')]),
 ('council','Governance',['Council Members and Leadership','Our Members','Membership Benefits','Council Meetings','How to Attend a Meeting','Agendas and Meeting Materials','Bylaws and Governing Documents','Budget and Financial Reports','Non-Discrimination and Civil Rights'],
  [('council.jpg','Meeting','Council Meeting: Monday, December 14 at 10:00 a.m.','Agenda posted December 7'),('cover-initiatives.jpg','Plan','TBRPC Initiatives Plan 2025–2029','The Council’s strategic plan')]),
 ('committees','Committees',['Agency on Bay and Coastal Management','Tampa Bay Regional Resiliency Coalition','Local Emergency Planning Committee','Stormwater Education and Training Committee','Courtney Campbell Scenic Highway','Executive Budget Committee','Economic Prosperity Advisory Committee'],
  [('tarpon.jpg','Meeting','Agency on Bay and Coastal Management: Thursday, December 10','9:00 a.m., Council Chambers and Online (Zoom)'),('summit.jpg','Coalition','Regional Resiliency Coalition Quarterly Meeting','January 22, 2027')]),
 ('resources','Resources',['Plans, Documents and Reports','Maps and Apps','3D and Augmented Reality','StoryMaps and Dashboards','Videos and Recordings','Photo Library','Newsletters','Meeting Materials Library','Bay Soundings'],
  [('cover-baysoundings.jpg','Magazine','Bay Soundings: News From the Tampa Bay Estuary','Quarterly'),('cover-initiatives.jpg','Plan','TBRPC Initiatives Plan 2025–2029','April 17, 2025')]),
 ('ric','Information Center',['Regional Information Center','Live Data','Regional Indicators','Live Cameras','Census and Population Data','Ask the RIC','Weather, Tides and Water','Traffic, Transit and Ports','Hurricane Resource Hub','Disaster Recovery Hub','Red Tide Resource Hub','Resilient Shorelines Resource Hub','Data Center Resource Hub','Developments of Regional Impact (DRI)'],
  [('safety-harbor.jpg','Cameras','Live Cameras Across the Region','Beaches, piers, rivers, and the bay'),('skyline.jpg','Indicators','Regional Indicators for Tampa Bay','Population, jobs, seagrass, and heat')]),
 ('about','About',['Who We Are','What Guides Us','Staff Directory','Projects','Get Involved','Careers','Requests for Proposals','Reserve the Council Chambers','Brand Center','Contact'],
  [('plant-park.jpg','About','Who We Are and What We Do for the Region','Since 1962'),('summit-collage.jpg','Event','Future of the Region Awards: Nominations Open in January','Annual')]),
]

def subnav(items):
    lis=''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if c else ""}>{t}</a></li>' for t,h,c in items)
    return f'<nav class="subnav" aria-label="Section"><ul>{lis}</ul></nav>'

# Upcoming meetings, tagged by Explore section (the calendar filters on the same tags)
UPCOMING = [
 ('2026-12-03','Tampa Bay Coastal Master Plan Joint Workgroup','Thursday, 1:00 p.m. · Online (Zoom)',['resiliency','environment','committees']),
 ('2026-12-10','Agency on Bay and Coastal Management','Thursday, 9:00 a.m. · Council Chambers and Online (Zoom)',['environment','committees']),
 ('2026-12-10','Nominating Committee','Thursday, 3:00 p.m. · Online (Zoom)',['council']),
 ('2026-12-14','Council Meeting','Monday, 10:00 a.m. · Council Chambers and Online (Zoom)',['council','services','home']),
 ('2026-12-15','LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance','Tuesday, 10:00 a.m. · Online (Zoom)',['emergency','committees']),
 ('2027-02-08','Council Meeting','Monday, 10:00 a.m. · Council Chambers and Online (Zoom)',['council']),
 ('2027-01-21','Tampa Bay Local Emergency Planning Committee','Thursday, 10:00 a.m. · Council Chambers and Online (Zoom)',['emergency','committees']),
 ('2027-01-21','Regional Resiliency Coalition Quarterly Meeting','Thursday, 10:00 a.m. · Council Chambers and Online (Zoom)',['resiliency','committees']),
 ('2027-01-27','Stormwater Education and Training Committee','Tuesday, 10:00 a.m. · Online (Zoom)',['environment','committees']),
 ('2027-02-05','Economic Prosperity Advisory Committee (inaugural meeting)','Friday, 10:00 a.m. · Council Chambers and Online (Zoom)',['economy','committees']),
 ('2027-02-12','Regional Geospatial Technologies Work Group','Thursday, 2:00 p.m. · Online (Zoom)',['data']),
 ('2027-03-18','Regional Resiliency Leadership Summit','Two days · Tampa',['resiliency','home']),
]
# Keywords that tag a calendar row with the sections it belongs to
EV_TAGS = [('Coastal Master Plan',['resiliency','environment','committees']),('Agency on Bay',['environment','committees']),('ABCM',['environment','committees']),
 ('Nominating',['council']),('Executive Budget',['council']),('Council Meeting',['council']),('LEPC',['emergency','committees']),('Emergency Planning',['emergency','committees']),
 ('Phoenix',['emergency']),('Stormwater',['environment','committees']),('Coalition',['resiliency','committees']),('Summit',['resiliency']),('Economic Prosperity',['economy','committees']),
 ('CEDS',['economy']),('Geospatial',['data']),('GIS',['data']),('Awards',['council'])]
POST_TAGS = [('resiliency',['Resilien','Sea Level','Coastal','Vulnerab','Shoreline','Summit','Roadmap','Heat']),('emergency',['Hurricane','Phoenix','Disaster','LEPC','Hazard','Dengue','Evacuat','Emergency','Recovery']),
 ('environment',['Canopy','Bay','Seagrass','Stormwater','Clean Air','Red Tide','Environment','Tree']),('economy',['Economic','CEDS','Data Center','Trails','NADO','Aquarium','Jobs','Prosperity']),
 ('data',['3D','Augmented','StoryMap','Visualiz','Flythrough','Phoenix','Drone','Hub','GeoHub','GIS','Map','Data','Indicator','Canopy']),
 ('council',['Council','Award','Leadership','Budget','Initiatives Plan','NADO']),('committees',['Agency on Bay','ABCM','LEPC','Stormwater','Coalition','Committee']),
 ('about',['TBRPC','Council','Award','Initiatives']),('services',['Analysis','Assessment','Hub','3D','Study']),('news',['']),('ric',['Indicator','Camera','Live','Hurricane','Red Tide','Tides','Data','Recovery']),('resources',['Recording','Video','StoryMap','Report','Map'])]
def post_tags(title):
    return sorted({k for k, ws in POST_TAGS if any(w.lower() in title.lower() for w in ws)})
def ev_tags(title):
    return sorted({t for k, ts in EV_TAGS if k.lower() in title.lower() for t in ts})
SECTION_NAMES = {'ric':'Information Center','home':'Upcoming','about':'About','council':'Governance','services':'Services','committees':'Committee','news':'News and Events','resources':'Resources','resiliency':'Resiliency Planning','emergency':'Emergency Management',
 'environment':'Environmental Planning','economy':'Economic Development','data':'Data & Technology'}
# Sections with no updates or meetings of their own show the site-wide lists
GENERAL = ('home', 'news', 'about', 'services')
def mega_updates(key):
    if key in GENERAL: return f'<a class="mev-all" href="recent.html">All Recent Updates {SVG_ARROW}</a>'
    return f'<a class="mev-all" href="recent.html?tag={key}">All {SECTION_NAMES.get(key, "")} Updates {SVG_ARROW}</a>'
def mega_events(key, n=6):
    import datetime as _d
    evs = (UPCOMING[:n] if key in GENERAL else [e for e in UPCOMING if key in e[3]][:n])
    if not evs: return ''
    lis = ''
    for d, t, w, _ in evs:
        dt = _d.date.fromisoformat(d); bg, fg, _img = ev_style(t)
        lis += f'<li class="mev"><span class="d" style="background:{bg};color:{fg}"><span>{dt.strftime("%b")}</span><b>{dt.day}</b></span><div><a href="event.html">{t}</a><span>{w}</span></div></li>'
    tag = '' if key in GENERAL else f'?tag={key}'
    label = 'Full Calendar' if key in GENERAL else f'All {SECTION_NAMES.get(key, "")} Meetings'
    return f'<div class="mev-wrap"><p class="label">Upcoming Meetings</p><ul class="mev-list">{lis}</ul><a class="mev-all" href="events.html{tag}">{label} {SVG_ARROW}</a></div>'
# Staff contact shown under each Explore section's links
MEGA_CONTACTS = {
 'about':('Maria Robles','Manager of Administration/Public Information','11','maria@tbrpc.org'),
 'council':('Wren Krahl, CP-PHR','Executive Director','22','wren@tbrpc.org'),
 'services':('Cara Woods Serra, AICP, CFM','Planning Director and Deputy Executive Director','28','cara@tbrpc.org'),
 'committees':('Maria Robles','Manager of Administration/Public Information and Board Liaison','11','maria@tbrpc.org'),
 'resiliency':('Amy Bidwell','Manager of Resiliency and Emergency Management','34','amy@tbrpc.org'),
 'emergency':('Amy Bidwell','Manager of Resiliency and Emergency Management','34','amy@tbrpc.org'),
 'environment':('Alana Todd','Principal Environmental Planner','40','alana@tbrpc.org'),
 'economy':('Sarah Vitale, AICP','Director of Civic Technology','27','sarah@tbrpc.org'),
 'data':('Ashley Mott, GISP','GIS Director','70','ashley@tbrpc.org'),
 'resources':('Maria Robles','Manager of Administration/Public Information','11','maria@tbrpc.org'),
}
def mega_contact(key):
    c = MEGA_CONTACTS.get(key)
    if not c: return ''
    name, role, ext, email = c
    ini = ''.join(w[0] for w in name.split(',')[0].split()[:2])
    return f'<div class="mcontact"><p class="label">Contact</p><div class="mc"><span class="av" aria-hidden="true">{ini}</span><div><b>{name}</b><span>{role}</span><span>727-570-5151 ext. {ext} · {email}</span></div></div></div>'
RECENT_ITEMS=[('2026-11-24','Press Coverage','Regional planning council wins national award for data center guidance','Tampa Bay Times','in-the-news.html','img9079.jpg'),('2026-11-23','News Release','TBRPC Honored With 2026 Impact Award From NADO','','article.html','img9079.jpg'),('2026-11-19','Event','Registration Is Open for the 2027 Regional Resiliency Summit','','summit.html','summit.jpg'),('2026-11-19','News Release','Award of Merit for the Economic Analysis of Multi-Use Trails in Hillsborough County','','article.html','cover-trails.jpg'),('2026-11-18','Recording','Tampa Bay Local Emergency Planning Committee, November 18','1:05:33','recording.html','standing-water.jpg'),('2026-11-18','Recording','Resilient Infrastructure and Stormwater Work Group','58:20','recording.html','river.jpg'),('2026-11-12','Recording','Agency on Bay and Coastal Management, November 12','2:10:45','recording.html','mangrove.jpg'),('2026-10-12','Recording','Council Meeting, October 12','1:42:10','recording.html','council.jpg'),('2026-10-12','Meeting Materials','Council Meeting Agenda Packet and Minutes','PDF','documents.html','council.jpg'),('2026-11-04','Newsletter','Council Newsletter, October 2026','','newsletters.html','council.jpg'),('2026-10-19','Project','Economic Analysis of Multi-Use Trails in Hillsborough County','','project.html','cover-trails.jpg'),('2026-10-12','Report','Tampa Bay Regional Tree Canopy Study','84 pages','resource.html','oaks.jpg'),('2026-10-12','News Release','Debrief on the Dengue Fever Outbreak','','article.html','hurricane-sat.jpg'),('2026-09-29','Project','Visualizing Downtown Clearwater: 3D Flythrough and Augmented Reality','','project.html','clearwater.jpg'),('2026-09-29','Project','Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps','','project.html','cover-hub.jpg'),('2026-09-14','Map','Resilience Roadmap','Interactive','tools.html','cover-roadmap.jpg'),('2026-09-03','Resource','Hurricane Preparedness and Recovery Resources','','hub-hurricane.html','flooding.jpg'),('2026-08-06','News Release','TBRPC Launches New Data Center Hub to Support Local Governments','','article.html','datacenter.jpg')]
_SMALLW = {'a','an','the','and','or','for','of','to','in','on','at','by','as','with','from','into','per','vs'}
def tcase(t): return ' '.join(w if (i and w.lower() in _SMALLW) else w[:1].upper() + w[1:] for i, w in enumerate(t.split(' ')))
def feat_item(img, kind, title, meta, href="#"):
    return f'<li><img src="img/{img}" alt="" width="700" height="438"><div><span class="kind">{kind}</span><h3><a href="{href}">{title}</a></h3><span class="meta">{tcase(meta)}</span></div></li>'
def extra_feats(key, have, n=6):
    # More items for the menu, newest first; the menu script shows as many as fit
    import datetime as _d
    seen={h.lower().replace('&','and') for h in have}; out=[]
    for d,k,t,src,href,img in RECENT_ITEMS:
        tl=t.lower().replace('&','and')
        if tl in seen: continue
        if key in GENERAL or key in post_tags(t):
            seen.add(tl); dt=_d.date.fromisoformat(d)
            out.append((img,k,t,f'{dt.strftime("%B")} {dt.day}, {dt.year}',href))
    return out[:max(0,n-len(have))]

# Explore order: key sections first, then the five program topics, then the rest
_ORDER=['about','council','committees','services','resiliency','emergency','environment','economy','data','news','resources','ric']
SECTIONS=sorted(SECTIONS,key=lambda x:_ORDER.index(x[0]))
LINKMAP={'Governance Overview':'governance.html','Governance':'governance.html','Council Meetings':'committee-council.html','Bylaws and Governing Documents':'governance.html#documents','Budget and Financial Reports':'budget.html','Non-Discrimination and Civil Rights':'civil-rights.html','Brand Center':'brand.html','Plans, Documents and Reports':'documents.html','Maps and Apps':'tools.html#maps-h','3D and Augmented Reality':'tools.html#ar-h','StoryMaps and Dashboards':'tools.html#story-h','Videos and Recordings':'videos.html','Photo Library':'media.html','Newsletters':'newsletters.html','Weather, Tides and Water':'live-data.html#weather-h','Traffic, Transit and Ports':'live-data.html#move-h','Red Tide Resource Hub':'hub-redtide.html','Resilient Shorelines Resource Hub':'hub-reach.html','Data Center Resource Hub':'hub-datacenter.html','Disaster Recovery Hub':'hub-recovery.html','Bay Soundings':'program-environment-bay-soundings.html','Events and Meetings Calendar':'events.html','News Releases':'news.html','Recently Published':'recent.html','Council Newsletter':'newsletters.html','Subscribe to Email Updates':'subscribe.html','Executive Budget Committee':'committee-council.html','Economic Prosperity Advisory Committee':'program-economy-prosperity-committee.html','Services':'services.html','Staff Directory':'staff.html','Careers':'careers.html','Requests for Proposals':'rfps.html','Contact':'contact.html','Regional Resiliency Summit':'summit.html','Future of the Region Awards':'awards.html','Hurricane Resource Hub':'hub-hurricane.html','Document Library':'documents.html','Meeting Materials Library':'meeting-materials.html','Reports and Plans':'documents.html','Accessibility Statement':'accessibility.html','Regional Resiliency Coalition':'committee-coalition.html','Tampa Bay Regional Resiliency Coalition':'committee-coalition.html','Agency on Bay and Coastal Management':'program-environment-abcm.html','Tampa Bay Local Emergency Planning Committee':'committee-lepc.html','Local Emergency Planning Committee':'committee-lepc.html','Stormwater Education and Training Committee':'committee-stormwater.html','Courtney Campbell Scenic Highway':'committee-scenic.html','Tampa Bay Regional Planning Council':'committee-council.html','Resiliency Planning':'program-resiliency.html','Emergency Management':'program-emergency.html','Environmental Planning':'program-environment.html','Economic Development':'program-economy.html','Data & Technology':'program-data.html','Civic Technology':'program-data.html','Geographic Information Systems':'program-data.html','GeoHub: Regional GIS Data':'program-data-geohub.html','Live Cameras':'webcams.html','Who We Are':'about.html','About TBRPC':'about.html','Our Members':'members.html','Meet the Council Members':'members.html','What Guides Us':'guides.html','Leadership':'leadership.html','Council Members and Leadership':'leadership.html','In the News':'in-the-news.html','How to Attend a Meeting':'attend.html','Attend a Meeting':'attend.html','Membership Benefits':'membership.html','Reserve the Council Chambers':'meeting-space.html','All Services':'services.html','Planning and Policy':'services.html#planning','Data, Analysis, and Modeling':'services.html#analysis','GIS and Mapping':'services.html#gis','Visualization and Civic Technology':'services.html#viz','Emergency Management Support':'services.html#em','Grants, Funding, and Coordination':'services.html#grants','Request Technical Assistance':'services.html','Regional Indicators':'vital-signs.html','Developments of Regional Impact (DRI)':'dri.html','Events and Meeting Calendar':'events.html','Meeting Recordings':'videos.html','Organization and Leadership':'leadership.html','Projects':'projects.html','Get Involved':'get-involved.html','Regional Information Center':'information-center.html','Live Data':'live-data.html','Census and Population Data':'information-center.html#census','Ask the RIC':'information-center.html#ask'}
TITLE_LINK={'news':'news.html','ric':'information-center.html','resiliency':'program-resiliency.html','emergency':'program-emergency.html','environment':'program-environment.html','economy':'program-economy.html','data':'program-data.html','services':'services.html','council':'governance.html','committees':'program-environment-abcm.html','resources':'tools.html','about':'about.html'}
def panel(key, title, links, feats):
    lis = ''.join(f'<li><a href="{LINKMAP.get(l,"#")}">{l}{SVG_ARROW}</a></li>' for l in links)
    feats = [f for f in feats if f[1] != 'Meeting']
    had = bool(feats)
    if key in ('about', 'services'): feats = []
    fl = ''.join(feat_item(*f) for f in feats + (extra_feats(key, [f[2] for f in feats]) if had else []))
    return f'''<div class="panel" id="p-{key}" role="tabpanel" aria-labelledby="t-{key}" data-active="false">
          <button type="button" class="back">All Sections</button>
          <div class="panel-grid">
            <div><a class="p-title" href="{TITLE_LINK.get(key,"#")}">{title} <span class="arrow">{SVG_ARROW}</span></a><ul class="p-links">{lis}</ul></div>
            <div>{f'<p class="label">Updates</p><ul class="p-feat">{fl}</ul>{mega_updates(key)}' if fl else ''}{mega_events(key)}</div>
          </div>
        </div>'''

NEWS_FEAT = ''.join(feat_item(*f) for f in [('img9079.jpg','Award','TBRPC Honored With 2026 Impact Award From NADO','November 23, 2026'),('oaks.jpg','Report','Tampa Bay’s Regional Tree Canopy: Current Management and Opportunities for Growth','October 12, 2026')])
def header(current='', subnav_items=None):
    tabs = ''.join(f'<li role="presentation"{" class=grp" if k in ("resiliency","news") else ""}><button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="false" tabindex="-1" data-href="{TITLE_LINK.get(k,'#')}">{t}</button></li>' for k,t,*_ in SECTIONS)
    panels = ''.join(panel(k,t,l,f) for k,t,l,f in SECTIONS)
    HOME_MORE = ''.join(f'<article><img src="img/{img}" alt="" width="700" height="438"><span class="kind">{k}</span><h3><a href="{href}">{t}</a></h3><span class="meta">{m}</span></article>' for img,k,t,m,href in extra_feats('home', ['Registration Is Open for the 2027 Regional Resiliency Summit','Tampa Bay’s Regional Tree Canopy: Current Management and Opportunities for Growth','Watch the November Council Meeting']))
    cur = lambda name: ' aria-current="page"' if current==name else ''
    sub = subnav(subnav_items) if subnav_items else ''
    return f'''<header class="site">
  <div class="wrap wide bar">
    <a class="logo" href="index.html" aria-label="Tampa Bay Regional Planning Council home"><img class="logo-word" src="logo-stacked-wide-white.png" alt="" width="600" height="206"><img class="logo-icon" src="logo-icon.png" alt="" width="44" height="44"></a>
    <div class="bar-left">
      <button class="explore" type="button" aria-expanded="false" aria-controls="mega">Menu <span class="plus" aria-hidden="true"></span></button>
      <form class="search" role="search" action="search.html">
        <label class="visually-hidden" for="q">Search the site</label>
        <input id="q" name="q" type="search" placeholder="Search">
        <button type="submit" aria-label="Search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button>
      </form>
    </div>
    <nav class="top-links bar-right" aria-label="Quick links">
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="drop-news"{cur('news')}>News and Events {SVG_CHEV}</button>
      <div class="drop" id="drop-news"><a class="drop-title" href="news.html">News and Events <span class="arrow">{SVG_ARROW}</span></a><ul><li><a href="news.html">News Releases</a></li><li><a href="recent.html">Recently Published</a></li><li><a href="in-the-news.html">In the News</a></li><li><a href="newsletters.html">Council Newsletter</a></li><li><a href="events.html">Events and Meetings Calendar</a></li><li><a href="videos.html">Meeting Recordings</a></li><li><a href="summit.html">Regional Resiliency Summit</a></li><li><a href="awards.html">Future of the Region Awards</a></li><li><a href="get-involved.html">Get Involved</a></li><li><a href="subscribe.html">Subscribe to Email Updates</a></li></ul></div></div>
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="drop-tools"{cur('tools')}>Resources {SVG_CHEV}</button>
      <div class="drop" id="drop-tools"><a class="drop-title" href="tools.html">Resources <span class="arrow">{SVG_ARROW}</span></a><ul><li><a href="documents.html">Plans, Documents and Reports</a></li><li><a href="tools.html#maps-h">Maps and Apps</a></li><li><a href="tools.html#ar-h">3D and Augmented Reality</a></li><li><a href="tools.html#story-h">StoryMaps and Dashboards</a></li><li><a href="videos.html">Videos and Recordings</a></li><li><a href="media.html">Photo Library</a></li><li><a href="newsletters.html">Newsletters</a></li></ul></div></div>
      <a class="plus-link" href="live-data.html"{cur('ric')}><span class="live">Live Data</span></a>
    </nav>

  </div>
  <nav class="mega" id="mega" aria-label="Menu">
    <div class="wrap wide">
      <ul class="sections" role="tablist" aria-label="Sections" aria-orientation="vertical">
        <li role="presentation"><button type="button" role="tab" id="t-home" aria-controls="p-home" aria-selected="true" tabindex="0" data-href="index.html">Home</button></li>
        {tabs}
      </ul>
      <div class="panels">
        <div class="panel" id="p-home" role="tabpanel" aria-labelledby="t-home" data-active="true">
          <button type="button" class="back">All Sections</button>
          <div class="mission"><div><p class="label">Our Mission</p><p class="m-text">To serve our citizens and member governments by providing a forum to foster communication, coordination, and collaboration in identifying and addressing issues and needs regionally.</p><a class="mev-all" href="guides.html">What Guides Us {SVG_ARROW}</a></div><img class="m-logo" src="logo-stacked-color.png" alt="" width="793" height="894"></div>
          <div class="home-row"><div><p class="label">Updates</p>
          <div class="feat">
            <article><img src="img/summit.jpg" alt="A full conference room at the Regional Resiliency Summit" width="1000" height="667"><span class="kind">Event</span><h3><a href="#">Registration Is Open for the 2027 Regional Resiliency Summit</a></h3><span class="meta">November 19, 2026</span></article>
            <article><img src="img/oaks.jpg" alt="A road shaded by a canopy of live oaks" width="900" height="594"><span class="kind">Report</span><h3><a href="#">Tampa Bay’s Regional Tree Canopy: Current Management and Opportunities for Growth</a></h3><span class="meta">October 12, 2026</span></article>
            <article><img src="img/council.jpg" alt="Council members standing together in the Council Chambers" width="900" height="594"><span class="kind">Recording</span><h3><a href="recording.html">Watch the November Council Meeting</a></h3><span class="meta">1 hr 42 min</span></article>
            {HOME_MORE}
          </div>
          {mega_updates('home')}</div>{mega_events('home', 6)}</div>
        </div>
        {panels}
      </div>
    </div>
  </nav>
</header>
{sub}'''

FOOTER_CSS = r"""
  footer{background:#071820;color:#C7D7DC;font-size:.95rem}
  footer a{color:#fff;text-decoration:none}
  footer a:hover{text-decoration:underline;text-decoration-color:var(--sun)}
  footer .wrap{padding-top:3.5rem;padding-bottom:2rem}
  .f-top{display:flex;align-items:flex-start;justify-content:space-between}
  .f-id{flex:0 1 32rem}
  .f-follow{flex:none}
  .f-id .f-logo{margin:0 0 1.25rem}
  .f-id .f-logo img{width:min(340px,100%);height:auto;display:block}
  .f-id h2{font-size:1.35rem;font-weight:800;color:#fff;margin:1.5rem 0 .75rem;letter-spacing:-.01em;line-height:1.25}
  .f-id p{max-width:34em;margin:0 0 1rem}
  .f-id .join{display:inline-flex;align-items:center;gap:.5rem;font-weight:800;font-size:1.1rem;margin-top:.5rem}
  .f-id .join .arrow{width:22px;height:22px;border-radius:50%;background:var(--sun);color:var(--ink);display:inline-grid;place-items:center}
  .f-id .join .arrow svg{width:11px;height:11px}
  .f-tree{flex:1 1 auto;display:flex;justify-content:space-evenly;gap:clamp(2rem,3vw,3.5rem);padding:.5rem clamp(2rem,3vw,3.5rem) 0}
  footer ul{list-style:none;margin:0;padding:0}
  .f-tree li{padding-top:.35rem;padding-bottom:.35rem}
  .f-tree a{font-weight:500}
  .f-follow h2{font-size:1rem;font-weight:700;color:#C7D7DC;margin:.5rem 0 .75rem}
  .socials{display:flex;gap:.6rem;margin-bottom:1rem}
  .socials a{width:40px;height:40px;border-radius:50%;background:#1F3A45;display:inline-grid;place-items:center;color:#fff}
  .socials a:hover{background:var(--sun);color:var(--ink)}
  .socials svg{width:18px;height:18px}
  .f-follow li{padding-top:.3rem;padding-bottom:.3rem}
  .f-follow li a{font-weight:500}
  .f-bottom{border-top:1px solid #1F3A45;margin-top:2.5rem;padding-top:1.25rem}
  .f-links{display:flex;flex-wrap:wrap;gap:.25rem 1.75rem}
  .f-links a{color:#C7D7DC;font-weight:500}
  .f-meta{display:flex;flex-wrap:wrap;gap:.25rem 2.5rem;margin-top:1.25rem;color:#9FB6BD;font-size:.9rem}
  .f-meta b{color:#fff;font-weight:600;margin-left:.3rem}
  .f-legal{margin-top:1.25rem;font-size:.82rem;color:#8EA6AE;line-height:1.55}
  .f-tree a{white-space:nowrap}
  .f-main{display:none}
  .f-main ul{display:grid;grid-template-columns:repeat(4,auto);justify-content:end;gap:.6rem 2.25rem}
  .f-main a{font-weight:700;white-space:nowrap}
  @media (max-width:1440px){
    .f-top{display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-areas:"id follow" "id main";gap:1.5rem 4rem}
    .f-id{grid-area:id}.f-follow{grid-area:follow;justify-self:end}.f-main{display:block;grid-area:main;align-self:end;justify-self:end}
    .f-tree{display:none}}
  @media (max-width:1000px){.f-main ul{grid-template-columns:repeat(2,auto)}}
  @media (max-width:700px){
    .f-top{grid-template-columns:1fr;grid-template-areas:"id" "main" "follow";gap:2rem}
    .f-follow,.f-main{justify-self:start}.f-main ul{grid-template-columns:1fr 1fr;justify-content:start;gap:.85rem 2rem}
    .f-main a{white-space:normal}}
"""

def footer(page_editor='Sarah Vitale', official='Maria Robles, Manager of Administration/Public Information', updated='Dec 01, 2026'):
    return f"""<footer>
  <div class="wrap wide">
    <div class="f-top">
      <div class="f-id">
        <h2 class="f-logo"><img src="logo-horizontal-white.png" alt="Tampa Bay Regional Planning Council" width="720" height="126"></h2>
        <p>Since 1962, the Council has coordinated planning among Tampa Bay's six counties and their cities on storms and sea level rise, the economy, and the bay.</p>
        <a href="guides.html">About the Council's Mission</a><br>
        <a class="join" href="get-involved.html">Join Us <span class="arrow">{SVG_ARROW}</span></a>
      </div>
      <nav class="f-tree" aria-label="Site">
        <ul><li><a href="index.html">Home</a></li><li><a href="news.html">News and Events</a></li><li><a href="tools.html">Resources</a></li><li><a href="documents.html">Plans and Reports</a></li><li><a href="information-center.html">Regional Information Center</a></li><li><a href="vital-signs.html">Regional Indicators</a></li><li><a href="projects.html">Projects</a></li><li><a href="events.html">Events</a></li><li><a href="dri.html">DRI Lookup</a></li></ul>
        <ul><li><a href="program-resiliency.html">Resiliency Planning</a></li><li><a href="program-emergency.html">Emergency Management</a></li><li><a href="program-environment.html">Environmental Planning</a></li><li><a href="program-economy.html">Economic Development</a></li><li><a href="program-data.html">Data &amp; Technology</a></li></ul>
        <ul><li><a href="governance.html">Governance</a></li><li><a href="committee-council.html">Council Meetings</a></li><li><a href="attend.html">Attend a Meeting</a></li><li><a href="members.html">Our Members</a></li><li><a href="leadership.html">Leadership</a></li><li><a href="services.html">Services</a></li><li><a href="membership.html">Membership</a></li><li><a href="meeting-space.html">Meeting Space</a></li><li><a href="get-involved.html">Get Involved</a></li></ul>
      </nav>
      <div class="f-follow">
        <h2>Follow TBRPC</h2>
        <div class="socials">
          <a href="#" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.4V14h2.8v8h3.3z"/></svg></a>
          <a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
          <a href="#" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.5 8.5H3.6V21h2.9V8.5zM5 3.5a1.7 1.7 0 100 3.4 1.7 1.7 0 000-3.4zM21 13.3c0-3.3-1.8-5-4.3-5-1.9 0-2.8 1-3.3 1.8V8.5H10.5V21h2.9v-6.2c0-1.6.3-3.2 2.3-3.2s2.3 1.9 2.3 3.3V21H21v-7.7z"/></svg></a>
          <a href="#" aria-label="YouTube"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M22.5 7.2a2.8 2.8 0 00-2-2C18.8 4.8 12 4.8 12 4.8s-6.8 0-8.5.4a2.8 2.8 0 00-2 2A29 29 0 001 12a29 29 0 00.5 4.8 2.8 2.8 0 002 2c1.7.4 8.5.4 8.5.4s6.8 0 8.5-.4a2.8 2.8 0 002-2A29 29 0 0023 12a29 29 0 00-.5-4.8zM9.8 15.3V8.7l5.7 3.3-5.7 3.3z"/></svg></a>
        </div>
        <ul><li><a href="media.html">More TBRPC Social Accounts</a></li><li><a href="newsletters.html">TBRPC Newsletters</a></li></ul>
      </div>
      <nav class="f-main" aria-label="Main sections">
        <ul><li><a href="about.html">About</a></li><li><a href="governance.html">Governance</a></li><li><a href="services.html">What We Do</a></li><li><a href="news.html">News and Events</a></li><li><a href="tools.html">Resources</a></li><li><a href="information-center.html">Regional Information Center</a></li><li><a href="committee-council.html">Council Meetings</a></li><li><a href="get-involved.html">Get Involved</a></li><li><a href="contact.html">Contact</a></li></ul>
      </nav>
    </div>
    <div class="f-bottom">
      <div class="f-links"><a href="sitemap.html">Sitemap</a><a href="media.html">For Media</a><a href="privacy.html">Privacy Policy</a><a href="public-records.html">Public Records</a><a href="civil-rights.html">Non-Discrimination and Civil Rights</a><a href="budget.html">Budget and Annual Reports</a><a href="documents.html">Financial Reports</a><a href="contact.html">Contact TBRPC</a><a href="accessibility.html">Accessibility</a></div>
      <div class="f-meta"><span>Page Last Updated:<b>{updated}</b></span><span>Page Editor:<b>{page_editor}</b></span><span>Responsible Official:<b>{official}</b></span></div>
      <p class="f-legal">Under Florida law, email addresses are public records. If you do not want your email address released in response to a public records request, do not send electronic mail to this entity. Instead, contact this office by phone or in writing. © 2026 Tampa Bay Regional Planning Council.</p>
    </div>
  </div>
</footer>"""

SCRIPT = r'''<script>
  // Dropdowns: replace each native select with a listbox that always opens below it.
  let ddN=0; window.initDropdowns=function(root){ let n=ddN;
    (root||document).querySelectorAll('select:not([multiple]):not(.dd-native)').forEach(sel=>{
      const id='dd'+(n++), r=sel.getBoundingClientRect(), pr=sel.parentElement.getBoundingClientRect();
      const wrap=document.createElement('div'); wrap.className='dd-sel';
      if(r.width&&Math.abs(r.width-pr.width)<2) wrap.style.width='100%'; else if(r.width) wrap.style.width=Math.round(r.width)+'px';
      const btn=document.createElement('button'); btn.type='button'; btn.className='dd-btn'; btn.id=id+'-b'; btn.setAttribute('aria-haspopup','listbox'); btn.setAttribute('aria-expanded','false');
      const lab=sel.id&&document.querySelector('label[for="'+sel.id+'"]');
      const txt=document.createElement('span'); btn.appendChild(txt);
      const list=document.createElement('ul'); list.className='dd-list'; list.id=id+'-l'; list.setAttribute('role','listbox'); list.tabIndex=-1; list.hidden=true;
      if(lab){ lab.id=lab.id||id+'-lab'; lab.htmlFor=btn.id; btn.setAttribute('aria-labelledby',lab.id+' '+btn.id); list.setAttribute('aria-labelledby',lab.id); }
      else if(sel.getAttribute('aria-label')){ btn.setAttribute('aria-label',sel.getAttribute('aria-label')); list.setAttribute('aria-label',sel.getAttribute('aria-label')); }
      const items=[...sel.options].map((o,i)=>{ const li=document.createElement('li'); li.setAttribute('role','option'); li.id=id+'-o'+i; li.textContent=o.textContent; list.appendChild(li); return li; });
      let act=0;
      const sync=()=>{ txt.textContent=sel.options[sel.selectedIndex]?sel.options[sel.selectedIndex].textContent:''; items.forEach((li,i)=>li.setAttribute('aria-selected',String(i===sel.selectedIndex))); };
      const hi=i=>{ act=Math.max(0,Math.min(items.length-1,i)); items.forEach((li,j)=>li.classList.toggle('on',j===act)); list.setAttribute('aria-activedescendant',items[act].id); items[act].scrollIntoView({block:'nearest'}); };
      const open=()=>{ document.querySelectorAll('.dd-list:not([hidden])').forEach(l=>l!==list&&l.dispatchEvent(new Event('ddclose'))); list.hidden=false; btn.setAttribute('aria-expanded','true'); hi(sel.selectedIndex); list.focus(); };
      const close=(f)=>{ list.hidden=true; btn.setAttribute('aria-expanded','false'); if(f) btn.focus(); };
      const pick=i=>{ if(sel.selectedIndex!==i){ sel.selectedIndex=i; sel.dispatchEvent(new Event('input',{bubbles:true})); sel.dispatchEvent(new Event('change',{bubbles:true})); } sync(); close(true); };
      list.addEventListener('ddclose',()=>close(false));
      btn.addEventListener('click',()=>list.hidden?open():close(true));
      btn.addEventListener('keydown',e=>{ if(['ArrowDown','ArrowUp'].includes(e.key)){ e.preventDefault(); open(); } });
      list.addEventListener('keydown',e=>{ const k=e.key;
        if(k==='ArrowDown'){ e.preventDefault(); hi(act+1); } else if(k==='ArrowUp'){ e.preventDefault(); hi(act-1); }
        else if(k==='Home'){ e.preventDefault(); hi(0); } else if(k==='End'){ e.preventDefault(); hi(items.length-1); }
        else if(k==='Enter'||k===' '){ e.preventDefault(); pick(act); } else if(k==='Escape'){ e.preventDefault(); close(true); } else if(k==='Tab'){ close(false); } });
      items.forEach((li,i)=>{ li.addEventListener('click',()=>pick(i)); li.addEventListener('mousemove',()=>hi(i)); });
      sel.classList.add('dd-native'); sel.tabIndex=-1; sel.setAttribute('aria-hidden','true');
      sel.parentNode.insertBefore(wrap,sel); wrap.append(btn,list,sel);
      sel.addEventListener('change',sync); document.addEventListener('click',e=>{ if(!wrap.contains(e.target)&&!list.hidden) close(false); setTimeout(sync); });
      // never cut off an option: the box is at least as wide as its longest option, its padding, and the arrow
      if(wrap.style.width!=='100%'){ const cs=getComputedStyle(btn), cx=(window._ddc=window._ddc||document.createElement('canvas').getContext('2d')); cx.font=cs.fontWeight+' '+cs.fontSize+' '+cs.fontFamily;
        const need=Math.ceil(Math.max(...[...sel.options].map(o=>cx.measureText(o.textContent).width))+parseFloat(cs.paddingLeft)+parseFloat(cs.paddingRight)+parseFloat(cs.borderLeftWidth)*2+parseFloat(cs.columnGap||12)+9+2);
        wrap.style.width=Math.max(Math.round(r.width)||0,need)+'px'; }
      sync(); }); ddN=n; };
  initDropdowns();
  // Section strip: fade the edge while more items are hidden, and bring the current item into view.
  (function(){ const u=document.querySelector('.subnav ul'); if(!u) return;
    function f(){ const more=u.scrollWidth>u.clientWidth+2; u.classList.toggle('more',more); u.classList.toggle('at-end',!more||u.scrollLeft+u.clientWidth>=u.scrollWidth-4); }
    const c=u.querySelector('[aria-current="page"]'); if(c&&u.scrollWidth>u.clientWidth){ const l=c.parentElement; if(l.offsetLeft+l.offsetWidth>u.clientWidth-24) u.scrollLeft=l.offsetLeft-(u.clientWidth-l.offsetWidth)/2; }
    u.addEventListener('scroll',f,{passive:true}); addEventListener('resize',f); f(); })();
  // Overflowing strips (section strip, program tabs): drag with the mouse, scroll with the wheel, or use the arrow buttons.
  window.initStrips=function(root){ (root||document).querySelectorAll('.subnav ul, .ptabs ul, .scroller').forEach(u=>{ if(u.dataset.strip) return; u.dataset.strip='1';
    let box=u.parentElement;
    if(u.matches('.scroller')){ box=document.createElement('div'); u.before(box); box.appendChild(u); box.className='row-strip'; const nav=document.querySelector('[data-scroll-for="'+u.id+'"]')||(u.closest('.row')&&u.closest('.row').querySelector('.scroll-nav')); if(nav) nav.remove(); }
    box.classList.add('scroll-strip');
    const mk=(dir,label)=>{ const b=document.createElement('button'); b.type='button'; b.className='strip-arrow '+dir; b.setAttribute('aria-label',label); b.tabIndex=-1;
      b.innerHTML='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="'+(dir==='prev'?'M8.25 1.5L3.75 6l4.5 4.5':'M3.75 1.5L8.25 6l-4.5 4.5')+'" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
      b.addEventListener('click',()=>u.scrollBy({left:(dir==='prev'?-1:1)*u.clientWidth*.7,behavior:'smooth'})); box.appendChild(b); return b; };
    const prev=mk('prev','Scroll left'), next=mk('next','Scroll right');
    const place=()=>{ if(!box.classList.contains('row-strip')) return; const im=u.querySelector('li img, li .thumb, li .mimg'); if(!im) return; const t=im.getBoundingClientRect().top-box.getBoundingClientRect().top+im.getBoundingClientRect().height/2; prev.style.top=next.style.top=t+'px'; };
    addEventListener('resize',place); addEventListener('load',place); setTimeout(place,50);
    const upd=()=>{ const max=u.scrollWidth-u.clientWidth; prev.hidden=u.scrollLeft<=2; next.hidden=max<=2||u.scrollLeft>=max-2;
      const L=prev.hidden?'#000 0,#000 0':'transparent 0,transparent 48px,#000 104px', R=next.hidden?'#000 100%':'#000 calc(100% - 104px),transparent calc(100% - 48px),transparent 100%';
      const m='linear-gradient(90deg,'+L+','+R+')'; u.style.webkitMaskImage=m; u.style.maskImage=m; };
    u.addEventListener('scroll',upd,{passive:true}); addEventListener('resize',upd); upd();
    // vertical wheel scrolls the strip sideways while it can move; otherwise the page scrolls as usual
    u.addEventListener('wheel',e=>{ if(Math.abs(e.deltaY)<=Math.abs(e.deltaX)) return; const max=u.scrollWidth-u.clientWidth; if(max<=2) return;
      if((e.deltaY<0&&u.scrollLeft<=0)||(e.deltaY>0&&u.scrollLeft>=max-1)) return; e.preventDefault(); u.scrollLeft+=e.deltaY; },{passive:false});
    // click and drag (mouse); a drag does not follow the link it started on
    let down=false,x0=0,s0=0,moved=false;
    u.addEventListener('pointerdown',e=>{ if(e.pointerType!=='mouse'||e.button!==0||u.scrollWidth<=u.clientWidth) return; down=true; moved=false; x0=e.clientX; s0=u.scrollLeft; });
    addEventListener('pointermove',e=>{ if(!down) return; const dx=e.clientX-x0; if(Math.abs(dx)>5){ moved=true; u.classList.add('dragging'); } if(moved) u.scrollLeft=s0-dx; });
    addEventListener('pointerup',()=>{ if(!down) return; down=false; setTimeout(()=>u.classList.remove('dragging')); });
    u.addEventListener('click',e=>{ if(moved){ e.preventDefault(); e.stopPropagation(); moved=false; } },true);
    u.addEventListener('dragstart',e=>e.preventDefault());
  }); }; initStrips();
  // Program tabs and section strips: swap only the page content and keep the clicked row where it is on screen.
  (function(){
    const KEY='tabY';
    let SEL='.ptabs', CUR=location.pathname+location.search;
    function tabY(){ const t=document.querySelector(SEL); return t?t.getBoundingClientRect().top:null; }
    function settle(y){ const t=document.querySelector(SEL); if(!t||y==null) return; window.scrollBy(0,t.getBoundingClientRect().top-y); }
    // after a full page load (fallback), put the tab row back where it was
    const saved=sessionStorage.getItem(KEY); if(saved!==null){ sessionStorage.removeItem(KEY); SEL=sessionStorage.getItem(KEY+'s')||'.ptabs'; if('scrollRestoration' in history) history.scrollRestoration='manual';
      const y=+saved; settle(y); addEventListener('load',()=>settle(y)); }
    async function go(url,push,mode){
      const y=mode==='top'?null:tabY();
      try{
        if(!/^https?:$/.test(location.protocol)) throw 0;
        const r=await fetch(url); if(!r.ok) throw 0;
        const doc=new DOMParser().parseFromString(await r.text(),'text/html');
        const nm=doc.querySelector('main'), om=document.querySelector('main'); if(!nm||!om) throw 0;
        const nst=doc.querySelector('head style'), ost=document.querySelector('head style'); if(nst&&ost) ost.textContent=nst.textContent;
        om.replaceWith(nm); document.title=doc.title; { const cu=new URL(url,location.href); CUR=cu.pathname+cu.search; }
        doc.querySelectorAll('.top-links [aria-controls], .top-links a.plus-link').forEach((n,i)=>{ const o=document.querySelectorAll('.top-links [aria-controls], .top-links a.plus-link')[i]; if(!o) return; if(n.hasAttribute('aria-current')) o.setAttribute('aria-current',n.getAttribute('aria-current')); else o.removeAttribute('aria-current'); });
        const ns=doc.querySelector('.subnav'), os=document.querySelector('.subnav');
        if(ns&&os){ const sl=os.querySelector('ul')?os.querySelector('ul').scrollLeft:0; os.replaceWith(ns); const nu=ns.querySelector('ul'); if(nu) nu.scrollLeft=sl; }
        else if(os&&!ns) os.remove(); else if(ns&&!os){ const hd=document.querySelector('header.site'); if(hd) hd.after(ns); }
        if(push) history.pushState({tab:1},'',url);
        nm.querySelectorAll('script').forEach(o=>{ const s=document.createElement('script'); if(o.src) s.src=o.src; else s.textContent='{\n'+o.textContent+'\n}'; o.replaceWith(s); });
        window.initStrips&&initStrips(document); window.initDropdowns&&initDropdowns(document);
        { const id=new URL(url,location.href).hash.slice(1), t=id&&document.getElementById(id); if(t) t.scrollIntoView(); else if(mode==='top') window.scrollTo(0,0); else settle(y); }
        const h=nm.querySelector('h1'); if(h){ h.setAttribute('tabindex','-1'); h.focus({preventScroll:true}); }
      }catch(e){ if(mode!=='top'){ sessionStorage.setItem(KEY,String(y)); sessionStorage.setItem(KEY+'s',SEL); } location.href=url; }
    }
    document.addEventListener('click',e=>{ const a=e.target.closest('.ptabs a, .subnav a'); if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.button) return;
      const u=new URL(a.href,location.href); if(u.origin!==location.origin||u.hash) return;
      if(a.getAttribute('aria-current')==='page'){ e.preventDefault(); return; }
      SEL=a.closest('.ptabs')?'.ptabs':'.subnav'; e.preventDefault(); go(a.href,true); });
    // Explore menu, header dropdown, footer, and page links: close the menu and load the page in place, starting at the top (or the #section)
    document.addEventListener('click',e=>{ const a=e.target.closest('#mega a, .top-links .drop a, .logo, footer a, main a'); if(a&&a.closest('.ptabs, .subnav')) return; if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.button||a.target||(a.getAttribute('href')||'#').startsWith('#')) return;
      const u=new URL(a.href,location.href); if(u.origin!==location.origin||!/\.html$|\/$/.test(u.pathname)) return;
      if(u.pathname===location.pathname&&u.hash){ const ex0=document.querySelector('.explore'); if(ex0&&ex0.getAttribute('aria-expanded')==='true') ex0.click(); document.querySelectorAll('.top-links button[aria-expanded="true"]').forEach(b=>b.click()); return; }
      e.preventDefault();
      const ex=document.querySelector('.explore'); if(ex&&ex.getAttribute('aria-expanded')==='true') ex.click();
      document.querySelectorAll('.top-links button[aria-expanded="true"]').forEach(b=>b.click());
      go(u.href,true,'top'); });
    window.__swapped=true;
    window.swapTo=function(href){ const ex=document.querySelector('.explore'); if(ex&&ex.getAttribute('aria-expanded')==='true') ex.click(); go(new URL(href,location.href).href,true,'top'); };
    // a jump to a #section on the same page also fires popstate: let the browser scroll, do not reload the page
    addEventListener('popstate',()=>{ if(location.pathname+location.search===CUR) return; if(document.querySelector('.ptabs, .subnav')){ SEL=document.querySelector('.ptabs')?'.ptabs':'.subnav'; go(location.href,false); } else go(location.href,false,'top'); });
  })();
  // Explore menu: section tabs at left, panel at right. Hover, focus, click or arrow keys change the panel.
  const ex=document.querySelector('.explore'), mega=document.getElementById('mega');
  const tabs=[...mega.querySelectorAll('[role="tab"]')];
  const mobile=()=>window.matchMedia('(max-width:900px)').matches;
  function select(tab,focus){
    tabs.forEach(t=>{ const on=t===tab; t.setAttribute('aria-selected',String(on)); t.tabIndex=on?0:-1; document.getElementById(t.getAttribute('aria-controls')).dataset.active=String(on); });
    if(focus) tab.focus();
    fitMega();
  }
  // Show as many featured items and meetings as the open panel has room for, never fewer than one of each.
  function fitMega(){
    const p=mega.querySelector('.panel[data-active="true"]'); if(!p) return;
    const F=[...p.querySelectorAll('.p-feat>li, .feat>article')], M=[...p.querySelectorAll('.mev-list>.mev')];
    [...F,...M].forEach(e=>e.classList.remove('fit-hide'));
    if(mega.dataset.open!=='true'||!(F.length+M.length)) return;
    const cap=(L,n)=>L.slice(n).forEach(e=>e.classList.add('fit-hide'));
    const fc=F[0]&&F[0].parentElement.parentElement, mc=M[0]&&M[0].closest('.mev-wrap');
    const links=p.querySelector('.p-links'), grid=p.querySelector('.panel-grid');
    const stacked=mobile()||(links&&grid&&grid.lastElementChild.getBoundingClientRect().top>=links.getBoundingClientRect().bottom);
    if(stacked){ cap(F,2); cap(M,2); return; }
    const budget=Math.max(mega.querySelector('.sections>li:last-child').getBoundingClientRect().bottom, links?links.getBoundingClientRect().bottom:0)+1;
    const side=fc&&mc&&Math.abs(fc.getBoundingClientRect().left-mc.getBoundingClientRect().left)>8;
    let f=F.length, m=M.length, guard=40;
    const bot=()=>p.getBoundingClientRect().bottom;
    while(guard--&&bot()>budget&&(f>1||m>1)){
      let pickF;
      if(side){ const fo=fc.getBoundingClientRect().bottom>budget&&f>1, mo=mc.getBoundingClientRect().bottom>budget&&m>1; if(!fo&&!mo) break; pickF=fo&&(!mo||f>=m); }
      else pickF=f>1&&(m<=1||f>=m);
      if(pickF) F[--f].classList.add('fit-hide'); else M[--m].classList.add('fit-hide');
    }
    // Put back anything that still fits after trimming
    for(const [L,n] of [[F,f],[M,m]]){ let i=n; while(i<L.length){ L[i].classList.remove('fit-hide'); if(bot()>budget){ L[i].classList.add('fit-hide'); break; } i++; } }
  }
  addEventListener('resize',()=>{ clearTimeout(fitMega.t); fitMega.t=setTimeout(fitMega,100); });
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(fitMega);
  let hoverTimer;
  tabs.forEach((t,i)=>{
    t.addEventListener('click',()=>{ select(t); if(mobile()){ mega.dataset.drill='true'; mega.querySelector('.panel[data-active="true"] .back').focus(); } else if(t.dataset.href&&t.dataset.href!=='#'){ window.swapTo?swapTo(t.dataset.href):(location.href=t.dataset.href); } });
    t.addEventListener('focus',()=>{ if(!mobile()) select(t); });
    t.addEventListener('mouseenter',()=>{ if(mobile()) return; clearTimeout(hoverTimer); hoverTimer=setTimeout(()=>select(t),120); });
    t.addEventListener('mouseleave',()=>clearTimeout(hoverTimer));
    t.addEventListener('keydown',e=>{
      if(e.key==='ArrowDown'){ select(tabs[(i+1)%tabs.length],true); e.preventDefault(); }
      if(e.key==='ArrowUp'){ select(tabs[(i-1+tabs.length)%tabs.length],true); e.preventDefault(); }
      if(e.key==='Home'){ select(tabs[0],true); e.preventDefault(); }
      if(e.key==='End'){ select(tabs[tabs.length-1],true); e.preventDefault(); }
    });
  });
  mega.querySelectorAll('.back').forEach(b=>b.addEventListener('click',()=>{ mega.dataset.drill='false'; tabs.find(t=>t.getAttribute('aria-selected')==='true').focus(); }));
  function setMega(open){ ex.setAttribute('aria-expanded',String(open)); mega.dataset.open=String(open); mega.dataset.drill='false'; if(open){ select(tabs[0]); tabs[0].focus(); } }
  ex.addEventListener('click',()=>setMega(ex.getAttribute('aria-expanded')!=='true'));
  const dds=[...document.querySelectorAll('.dd')].map(d=>({b:d.querySelector('button'),p:d.querySelector('.drop')}));
  function setDrop(d,open){ d.b.setAttribute('aria-expanded',String(open)); d.p.dataset.open=String(open); }
  dds.forEach(d=>d.b.addEventListener('click',()=>{ const open=d.b.getAttribute('aria-expanded')==='true'; dds.forEach(x=>setDrop(x,false)); setDrop(d,!open); }));
  document.addEventListener('keydown',e=>{ if(e.key==='Escape'){ if(mega.dataset.open==='true'){ setMega(false); ex.focus(); } dds.forEach(d=>{ if(d.p.dataset.open==='true'){ setDrop(d,false); d.b.focus(); } }); } });
  document.addEventListener('click',e=>{ if(mega.dataset.open==='true'&&!mega.contains(e.target)&&!ex.contains(e.target)) setMega(false); dds.forEach(d=>{ if(d.p.dataset.open==='true'&&!d.p.contains(e.target)&&!d.b.contains(e.target)) setDrop(d,false); }); });
  // Horizontal scrollers
  document.querySelectorAll('[data-scroller]').forEach(sc=>{
    const nav=document.querySelector(`[data-scroll-for="${sc.id}"]`);
    if(nav) nav.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>sc.scrollBy({left:Number(b.dataset.dir)*320,behavior:'smooth'})));
    sc.addEventListener('keydown',e=>{ if(e.key==='ArrowRight'){sc.scrollBy({left:320,behavior:'smooth'});e.preventDefault();} if(e.key==='ArrowLeft'){sc.scrollBy({left:-320,behavior:'smooth'});e.preventDefault();} });
  });
</script>'''

# ============================================================ TITLES: "and" becomes "&"
# Headings, navigation, buttons, card titles, and page titles use "&" (house style for titles).
# Body sentences keep "and". Official names (committees, laws, published reports, job titles) keep "and".
AMP_KEEP = ['Agency on Bay and Coastal Management','Education and Training Committee','Planning and Community Right-to-Know',
  'Public Works and Economic Development Act','State and Regional Planning','Tides and Currents','Current Management and Opportunities',
  'Hernando and Citrus County','Hernando and Pasco Counties','Master Plan and Main Street','Workshop Findings and Conceptual',
  'Roadmap and Roadmap to Adaptation','Title VI and Non-Discrimination Plan','Participation and Non-Discrimination Plans',
  'GIS Data and Technology Group','Chambers and Online','Fish and Wildlife','Resiliency and Emergency Management, ',
  'Manager of Resiliency and Emergency Management','Director and Deputy Executive Director','Planning and Deputy Executive Director',
  'Economic Development and Community Planning','Planner and LEPC Coordinator']
AMP_SMALL = {'a','an','the','and','or','nor','but','for','of','to','in','on','at','by','as','vs','via','from','with','into','per','en','is','are','than'}
def _is_title(t):
    t=t.strip()
    if not t or t.endswith(('.','!','?')) or 'Source:' in t: return False
    words=re.findall(r"[A-Za-z][A-Za-z’'\-]*",t)
    if not words or len(words)>16 or words[0][0].islower(): return False
    return all(w.lower() in AMP_SMALL or not w[0].islower() for w in words)
def _amp(t):
    keep={}
    for i,k in enumerate(AMP_KEEP):
        if k in t: t=t.replace(k,f'\x00{i}\x00'); keep[f'\x00{i}\x00']=k
    t=re.sub(r',\s+and\s+',' &amp; ',t)
    t=re.sub(r'(?<=\S)\s+and\s+(?=\S)',' &amp; ',t)
    for m,k in keep.items(): t=t.replace(m,k)
    return t
# Link text (as written in the source, with "and") -> target, for links still pointing at "#".
LINKFIX = {
 'Registration Is Open for the 2027 Regional Resiliency Summit':'summit.html','2027 Regional Resiliency Summit':'summit.html','Regional Resiliency Leadership Summit':'summit.html','Register':'summit.html','Call for Speakers':'summit.html','Presentations':'summit.html',
 "Tampa Bay's Regional Tree Canopy: Current Management and Opportunities for Growth":'resource.html',"Tampa Bay's Regional Tree Canopy: Current Management and Opportunities":'resource.html','The Regional Tree Canopy':'resource.html','Canopy study presentation':'resource.html','Report':'resource.html',
 'Coalition Work Groups':'committee-coalition.html',
 'Regional Resiliency Action Plan':'program-resiliency-action-plan.html','Tampa Bay Coastal Master Plan':'program-resiliency-coastal-master-plan.html','Tampa Bay Coastal Master Plan: Living Shorelines and Seagrass':'program-resiliency-coastal-master-plan.html',
 'Military Installation Resilience Review':'program-resiliency-military.html','Vulnerability Assessments':'program-resiliency-vulnerability.html','Vulnerability Assessment Maps':'program-resiliency-vulnerability.html',
 'Resilience Roadmap: Vulnerability Assessments Across the Region':'program-data-roadmap.html','Resilience Roadmap':'program-data-roadmap.html',
 'Disaster Preparedness and Recovery':'program-emergency-preparedness.html','Project Phoenix Hurricane Simulation':'program-emergency-phoenix.html','Hazard Mitigation and Vulnerability Assessments':'program-emergency-mitigation.html',
 'Project Phoenix':'project.html','Project Phoenix: a Hurricane Simulation for the Tampa Bay Region':'project.html','Explore the Simulation':'project.html','Project Phoenix: what a Category 4 would do':'project.html',
 'Disaster Recovery Hub':'hub-recovery.html','Red Tide Resource Hub':'hub-redtide.html','Resilient Shorelines Resource Hub':'hub-reach.html','REACH: Resilient Shorelines':'hub-reach.html','REACH: Resilient Shorelines Resource Hub':'hub-reach.html',
 'Data Center Resource Hub':'hub-datacenter.html','Data Center Resource Hub for Local Governments':'hub-datacenter.html','Data Center Tracker':'hub-datacenter.html','Visit the hub':'hub-datacenter.html',
 'Hurricane Preparedness Resources for Residents and Local Governments':'hub-hurricane.html','Hurricane Preparedness and Recovery Resources for Residents and Local Governments':'hub-hurricane.html','Hurricane Preparedness Resources':'hub-hurricane.html','Hurricane Resource Hub':'hub-hurricane.html',
 'Stormwater Outreach and Education Funding':'program-environment-stormwater-grants.html','Clean Air Tampa Bay':'program-environment-clean-air.html','Clean Air Tampa Bay Climate Action Plan':'program-environment-clean-air.html',
 'Bay Soundings':'program-environment-bay-soundings.html','Bay Soundings: News From the Tampa Bay Estuary':'program-environment-bay-soundings.html','Read Bay Soundings':'program-environment-bay-soundings.html',
 'Economic Development District (CEDS and EDA)':'program-economy-edd.html','Comprehensive Economic Development Strategy':'program-economy-edd.html','Economic and Fiscal Impact Analysis':'program-economy-impact-analysis.html','Economic Prosperity Advisory Committee':'program-economy-prosperity-committee.html',
 'Planning and Design Visualization':'program-data-visualization.html','3D Flythroughs and Augmented Reality':'program-data-visualization.html','All 3D Projects':'program-data-visualization.html','Sea Level Rise Street View':'program-data-visualization.html',
 'StoryMaps and Resource Hubs':'program-data-storymaps.html','All StoryMaps':'program-data-storymaps.html','Drone Program':'program-data-drones.html','Civic Tech Survey':'program-data-survey.html',
 'Regional GeoHub':'program-data-geohub.html','Explore the Regional GeoHub':'program-data-geohub.html','Open Data Portal':'program-data-geohub.html','Maps and GIS Data':'program-data-geohub.html','All Maps and Apps':'program-data-web-maps.html','Tampa Bay Regional GIS Data and Technology Group':'program-data-gis-group.html',
 'Resiliency Planning':'program-resiliency.html','Emergency Management':'program-emergency.html','Environmental Planning':'program-environment.html','Economic Development':'program-economy.html','Data & Technology':'program-data.html','Civic Technology':'program-data.html','Maps and Data':'program-data.html',
 'Request Technical Assistance':'request-assistance.html','Request a Membership Conversation':'contact.html','Directions and Parking':'contact.html','Map and parking':'contact.html',
 'Agendas and Meeting Materials':'meeting-materials.html','Meeting Materials Library':'meeting-materials.html','Agenda':'meeting-materials.html','Agenda and Materials':'meeting-materials.html','Minutes':'meeting-materials.html','Agenda posts Jan 4':'meeting-materials.html','Materials':'meeting-materials.html',
 'Council Meeting: Monday, December 14 at 10:00 a.m.':'event.html','Agency on Bay and Coastal Management: Thursday, December 10':'event.html','Regional Resiliency Coalition Quarterly Meeting':'event.html','Tampa Bay Coastal Master Plan Joint Workgroup':'event.html','LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance':'event.html','Join Online':'event.html','Full Calendar':'events.html',
 'TBRPC Honored With 2026 Impact Award From NADO':'article.html','TBRPC Honored With 2026 Impact Award From the National Association of Development Organizations':'article.html','Award of Merit for the Economic Analysis of Multi-Use Trails in Hillsborough County':'article.html',
 'TBRPC Launches New Data Center Hub to Support Local Governments':'article.html','TBRPC Releases a Debrief on the Dengue Fever Outbreak':'article.html','Debrief on the Dengue Fever Outbreak':'article.html','Port Richey Waterfront Parks: Workshop Findings and Conceptual Planning':'article.html','Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps':'article.html','Council Newsletter, October 2026':'newsletters.html',
 'Canopy study, summit registration, data center award':'article.html','Dengue debrief, Phoenix findings':'article.html','Hurricane season wrap-up':'article.html','Resilience Roadmap launch':'article.html','GeoHub refresh, 3D service menu':'article.html',
 'Council Newsletter':'subscribe.html','Emergency Management Newsletter':'subscribe.html','GIS and Technology Newsletter':'subscribe.html','Join the Mailing List':'subscribe.html',
 'TBRPC Initiatives Plan 2025–2029':'guides.html','Who We Are and What We Do for the Region':'about.html','Members and Meetings':'committee-council.html','Media Contacts and Resources':'media.html','Media Contacts':'media.html','Full Staff Directory':'staff.html','Requests for Proposals':'rfps.html',
 'Future of the Region Awards: Nominations Open in January':'awards.html','Future of the Region Awards: Nominations Open':'awards.html','Future of the Region Awards':'awards.html','Nominate a Project':'awards.html','Nominate':'awards.html','All Past Winners':'awards.html','Winners':'awards.html','Awards':'awards.html','Photos':'media.html',
 'Non-Discrimination and Civil Rights':'civil-rights.html','Title VI and Non-Discrimination Plan':'civil-rights.html','Public Participation and Non-Discrimination Plans':'civil-rights.html',
 'Annual Budget and Work Program':'budget.html','Budget and Annual Reports':'budget.html','Financial Reports':'budget.html','Annual Report':'budget.html','Executive Budget Committee':'budget.html',
 'Strategic Regional Policy Plan':'documents.html','Hazardous Materials Emergency Plan':'documents.html','Bylaws and Interlocal Agreement':'documents.html','After-Action Report':'documents.html','Exercise Package':'documents.html',
 'Request a Public Record':'public-records.html','Request a Record':'public-records.html',
 'Resiliency Planner':'job.html','GIS Analyst':'job.html','Planning Intern, Spring 2027':'job.html','Apply for an Internship':'job.html',
 'Sunshine Skyway Bridge':'webcams.html','Browse All Regional Cameras':'webcams.html','Gulfport Casino and Beach':'webcams.html','Anna Maria City Pier':'webcams.html','Clearwater Beach':'webcams.html','Downtown Tampa Skyline':'webcams.html','Manatee Viewing Center, Apollo Beach':'webcams.html','Homosassa Springs Manatees':'webcams.html',
 'Explore Economy Indicators':'vital-signs.html#economy','Explore People Indicators':'vital-signs.html#people','Explore Environment Indicators':'vital-signs.html#environment','Explore Resilience Indicators':'vital-signs.html#resilience','Explore Transportation Indicators':'vital-signs.html#transport',
 'Council Meeting':'recording.html','Paying for Resilience':'recording.html','Agency on Bay and Coastal Management':'program-environment-abcm.html',
}
LINKFIX.update({'Downtown Clearwater in 3D and Augmented Reality':'project-visualizing-downtown-clearwater.html','Hillsborough Trails Economic Analysis':'project-hillsborough-trails-economic-analysis.html',
 'TBRPC Regional Tree Canopy Study':'resource.html','Open the Dashboard':'vital-signs.html','Peer Region Benchmarks':'vital-signs.html#economy','Take the Civic Tech Survey':'program-data-survey.html',
 'Port Richey Waterfront Parks':'article.html','Register as a Vendor':'contact.html','Visit the GeoHub':'program-data-geohub.html',
 'Project Phoenix 2.0: The Simulation':'recording.html','What the Tree Canopy Study Found':'recording.html','The Coastal Master Plan, Explained':'recording.html','Opening Plenary':'recording.html',
 'After the Storms: Lessons From 2024':'recording.html','Keynote: The Next Fifty Years of the Bay':'recording.html','Resilient Infrastructure and Stormwater Work Group':'recording.html'})
# Cards whose link text runs a title into a description: match on the title at the start.
PREFIXFIX = [('Tampa Bay Regional Planning Council','committee-council.html'),('Agency on Bay and Coastal Management','program-environment-abcm.html'),('Tampa Bay Regional Resiliency Coalition','committee-coalition.html'),('Regional Resiliency Coalition','committee-coalition.html'),
 ('Tampa Bay Local Emergency Planning Committee','committee-lepc.html'),('Local Emergency Planning Committee','committee-lepc.html'),('Stormwater Education and Training Committee','committee-stormwater.html'),('Courtney Campbell Scenic Highway','committee-scenic.html'),
 ('Nominating Committee','committee-council.html'),('Executive Budget Committee','budget.html'),('Maps and Apps','program-data-web-maps.html'),('3D and Augmented Reality','program-data-visualization.html'),('StoryMaps','program-data-storymaps.html'),('Dashboards and Data','vital-signs.html')]
# Link text whose "#" link should become plain text (names with no page of their own).
LINKFIX.update({'Live Cameras Across the Region':'webcams.html','Regional Indicators for Tampa Bay':'vital-signs.html'})
UNLINK = {'Name to be confirmed'} | {n for n in ('Wren Krahl, CP-PHR','Cara Woods Serra, AICP, CFM','Maria Robles','Ashley Mott, GISP','Sarah Vitale, AICP','Amy Bidwell','Savanah Battreall','Allison Bednar','Meghan Maraia Blancher','Patrick DeCicco','Charity Franks','Julie Haskell','Sarah Haslinger','Jakob Meredith','Alison Prater','Jessica Sirois','Alana Todd')}
import json as _json0
_CONTENT = pathlib.Path(__file__).resolve().parents[2]/'content'
EXTFIX = {k.replace('&', 'and'): v for k, v in _json0.loads((_CONTENT/'links.json').read_text()).items()} if (_CONTENT/'links.json').exists() else {}
EXT_FIRST = {'Explore the Regional GeoHub', 'Open Data Portal', 'Read the 2026 CEDS', 'Apply for a Gubernatorial Appointment'}
PROJECTS_RES = _json0.loads((_CONTENT/'projects.json').read_text()) if (_CONTENT/'projects.json').exists() else {}
# project title -> its page (Project Phoenix keeps the existing detailed page)
PROJECT_HREF = {d['title'].replace('’', "'"): ('project.html' if slug == 'project-phoenix' else f'project-{slug}.html') for slug, d in PROJECTS_RES.items()}
def _ltext(inner):
    t = re.sub(r'<[^>]+>', '', inner)
    return ' '.join(t.replace('&amp;', 'and').replace('’', "'").split())
def fix_links(html):
    def sub(m):
        attrs1, attrs2, inner = m.group(1), m.group(2), m.group(3)
        t = _ltext(inner)
        if not t:
            al = re.search(r'aria-label="([^"]+)"', attrs1 + attrs2)
            t = al.group(1) if al else ''
        if t in UNLINK:
            return inner
        target = (EXTFIX.get(t) if t in EXT_FIRST else None) or PROJECT_HREF.get(t) or LINKFIX.get(t) or EXTFIX.get(t)
        if not target: target = next((h for pre, h in PREFIXFIX if t.startswith(pre)), None)
        if not target:
            return m.group(0)
        return f'<a{attrs1}href="{target}"{attrs2}>{inner}</a>'
    def sub_proj(m):
        t = _ltext(m.group(3))
        h = PROJECT_HREF.get(t)
        return f'<a{m.group(1)}href="{h}"{m.group(2)}>{m.group(3)}</a>' if h else m.group(0)
    head, sep, rest = html.partition('<body>')
    rest = re.sub(r'<a\b([^>]*?)href="#"([^>]*)>(.*?)</a>', sub, rest, flags=re.S)
    rest = re.sub(r'<a\b([^>]*?)href="project\.html"([^>]*)>(.*?)</a>', sub_proj, rest, flags=re.S)
    def ext(m):
        attrs, inner = m.group(1), m.group(2)
        if 'target=' in attrs: return m.group(0)
        hint = '' if ('aria-label=' in attrs or 'new tab' in inner) else '<span class="visually-hidden"> (opens in a new tab)</span>'
        return f'<a{attrs} target="_blank" rel="noopener">{inner}{hint}</a>'
    rest = re.sub(r'<a\b([^>]*\bhref="https?://[^"]*"[^>]*)>(.*?)</a>', ext, rest, flags=re.S)
    return head + sep + rest
def wrap_tables(html):
    def w(m):
        t = m.group(0)
        if '<thead' in t and ' stack' not in t.split('>', 1)[0]:
            t = t.replace('class="tbl', 'class="tbl stack', 1)
        return f'<div class="tbl-wrap">{t}</div>'
    return re.sub(r'(?<!<div class="tbl-wrap">)<table class="tbl[^"]*"[^>]*>.*?</table>', w, html, flags=re.S)
def link_contacts(html):
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', html, flags=re.S)
    in_a = 0
    for i, t in enumerate(parts):
        if i % 2:
            if re.match(r'<a\b', t): in_a += 1
            elif t.startswith('</a'): in_a = max(0, in_a - 1)
            continue
        t = re.sub(r'(\d) ([ap]\.m\.)', r'\1&nbsp;\2', t)
        if not in_a:
            t = re.sub(r'\b727-570-5151\b', '<a href="tel:+17275705151">727-570-5151</a>', t)
            t = re.sub(r'\b([a-z]+@tbrpc\.org)\b', r'<a href="mailto:\1">\1</a>', t)
        parts[i] = t
    return ''.join(parts)
def amp_titles(html):
    parts=re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)',html,flags=re.S)
    for i in range(0,len(parts),2):
        if ' and ' in parts[i] and _is_title(parts[i]): parts[i]=_amp(parts[i])
    return ''.join(parts)

FIX_CSS = r"""
  /* doc layout: On This Page at left, centered reading column, optional aside at right */
  .doc{display:grid;grid-template-columns:minmax(220px,1fr) minmax(0,720px) minmax(220px,1fr);gap:3rem;align-items:start;padding-top:1.5rem;padding-bottom:4.5rem}
  .doc-toc{grid-column:1;position:sticky;top:calc(84px + 1.5rem);max-height:calc(100vh - 84px - 3rem);overflow:auto;max-width:270px;padding:1.4rem 1.25rem 1rem;background:#F2F5F6;border:1px solid #DCE5E8;border-radius:8px}
  .doc-toc-h{display:inline-block;font-size:1.15rem;font-weight:700;color:var(--night);margin:0 0 1rem;padding-bottom:.2rem;border-bottom:2px solid var(--night)}
  .doc-toc-btn{display:none}
  .page-hero+.doc,.page-hero+.doc-story,div[lang]>.page-hero+.doc{padding-top:3rem}
  .doc-toc ul{list-style:none;margin:0;padding:0}
  .doc-toc li{margin:0}
  .doc-toc a{position:relative;display:block;padding:.45rem 0 .45rem 1.1rem;color:var(--ink);text-decoration:none;font-size:.95rem;line-height:1.4}
  .doc-toc a:hover{text-decoration:underline;text-underline-offset:4px}
  .doc-toc a[aria-current]{color:var(--night);font-weight:700;text-decoration:none}
  .doc-toc a[aria-current]::before{content:"";position:absolute;left:0;top:.45rem;bottom:.45rem;width:3px;border-radius:2px;background:var(--sun)}
  .doc-body{grid-column:2;min-width:0}
  .doc-sec+.doc-sec{border-top:1px solid var(--line);margin-top:2.75rem;padding-top:2.75rem}
  .doc-sec>h2{font-size:clamp(1.5rem,2.2vw,1.9rem);color:var(--night);margin:0 0 1rem}
  .doc-sec h3{font-size:1.15rem;color:var(--night);margin:1.5rem 0 .4rem}
  .doc-sec p,.doc-sec li{font-size:1.05rem;line-height:1.65}
  .doc-sec p{margin:0 0 1rem}
  .doc-sec ul.b,.doc-sec ol.b{padding-left:1.2rem;margin:0 0 1rem}
  .doc-sec ul.b li,.doc-sec ol.b li{margin:.35rem 0}
  .doc-aside{grid-column:3;max-width:300px;overflow-wrap:anywhere;background:var(--mist);border-radius:8px;padding:1.3rem 1.4rem}
  .doc-aside h2{font-size:1.05rem;color:var(--night);margin:0 0 .5rem}
  .doc-aside p{font-size:.95rem;color:var(--ink-2);margin:0 0 .75rem}
  .doc-aside .btn{width:100%;justify-content:center;margin-top:.25rem}
  .doc-aside ul{list-style:none;margin:.5rem 0 0;padding:0}
  .doc-aside li a{display:block;padding:.45rem 0;border-top:1px solid var(--line);font-weight:600}
  .doc-links{list-style:none;margin:.5rem 0 1rem;padding:0;border-top:1px solid var(--line)}
  .doc-links li{border-bottom:1px solid var(--line);margin:0}
  .doc-links a{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:.15rem 1rem;align-items:center;padding:.85rem 0;text-decoration:none;color:var(--ink)}
  .doc-links b{color:var(--night);font-size:1.02rem}
  .doc-links span{grid-column:1;color:var(--ink-2);font-size:.93rem;line-height:1.45}
  .doc-links svg{grid-column:2;grid-row:1/span 2;width:16px;height:16px;color:var(--teal)}
  .doc-links a:hover b{color:var(--teal);text-decoration:underline}
  .doc-sec>.doc-links:last-child{margin-bottom:0}
  .doc-sec>.doc-links:last-child li:last-child{border-bottom:0}
  .doc-steps{list-style:none;counter-reset:st;margin:.5rem 0 1rem;padding:0}
  .doc-steps li{counter-increment:st;display:grid;grid-template-columns:44px minmax(0,1fr);gap:1rem;padding:.9rem 0;border-bottom:1px solid var(--line);margin:0}
  .doc-steps li:last-child{border-bottom:0}
  .doc-steps li::before{content:counter(st);width:38px;height:38px;border-radius:50%;background:var(--night);color:#fff;display:grid;place-items:center;font-weight:800}
  .doc-steps b{display:block;color:var(--night)}
  .doc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem;list-style:none;margin:.5rem 0 1rem;padding:0}
  .doc-grid li{background:var(--mist);border-radius:8px;padding:1rem 1.1rem;margin:0;font-size:.98rem;line-height:1.5}
  .doc-grid b{display:block;color:var(--night);margin-bottom:.2rem}
  .doc-note{font-size:.88rem!important;color:var(--ink-2)}
  .full>.btn+.hint,.full>button+.hint{margin-top:1rem}
  .doc-lead{font-size:clamp(1.3rem,1.9vw,1.55rem)!important;line-height:1.4!important;color:var(--teal);margin:0 0 1.25rem!important}
  .doc-fig{margin:1.75rem 0}
  .doc-fig img{width:100%;height:auto;border-radius:6px;display:block}
  .doc-fig figcaption{font-size:.85rem;font-style:italic;color:var(--ink-2);margin-top:.6rem;line-height:1.45}
  .story-hero{height:clamp(220px,34vw,460px);overflow:hidden;background:var(--night)}
  .story-hero img{width:100%;height:100%;object-fit:cover;object-position:center 40%;display:block}
  main:has(.doc-story){overflow-x:clip}
  .doc-story{position:relative;z-index:0;padding-top:3rem;padding-bottom:0}
  .doc-story .doc-intro{padding-bottom:3rem}
  .doc-story .doc-intro .crumbs{margin-bottom:1rem;color:var(--ink-2)}
  .doc-story .doc-intro h1{color:var(--night);font-size:clamp(2.2rem,4vw,3.25rem);margin:0 0 1rem}
  .doc-story .doc-intro p{font-size:1.1rem;line-height:1.65;color:var(--ink);margin:0 0 1rem}
  .doc-story .doc-sec{position:relative;border:0;margin:0;padding:1.75rem 0}
  .doc-story .doc-sec:nth-child(1 of .doc-sec){padding-top:3.25rem}
  .doc-story .doc-sec:nth-last-child(2){padding-bottom:3.25rem}
  .doc-story .doc-sec::before{content:"";position:absolute;top:0;bottom:0;left:-100vw;right:-100vw;background:#F2F5F6;z-index:-1}
  .doc-story .doc-sec>h2{font-family:var(--sans);font-size:1.05rem;font-weight:800;letter-spacing:.01em;color:var(--night);margin:0 0 .8rem}
  .doc-story .doc-sec:last-child{padding:3.5rem 0 4.5rem}
  .doc-story .doc-sec:last-child::before{background:#fff}
  .doc-story .doc-toc{background:#fff}
  .doc-story .doc-sec:last-child>h2{font-family:var(--serif);font-size:clamp(1.6rem,2.4vw,2rem);font-weight:900}
  @media (max-width:900px){.doc-story{padding-top:1.5rem}}
  .doc-photo{width:100%;border-radius:8px;aspect-ratio:16/7;object-fit:cover;margin:0 0 1.25rem}
  @media (max-width:1299px){.doc{grid-template-columns:220px minmax(0,1fr);column-gap:3rem}.doc-aside{grid-column:2;max-width:760px}.doc-body{max-width:760px}}
  @media (max-width:900px){
    .doc{grid-template-columns:minmax(0,1fr);row-gap:1.5rem;padding-top:.5rem}
    .doc-toc,.doc-body,.doc-aside{grid-column:1;max-width:760px}
    .doc-toc{position:static;max-height:none;border:1px solid var(--line);border-radius:8px;padding:1rem 0 0;overflow:visible}
    .doc-toc.js{padding:0}
    .doc-toc-h{margin-left:1rem}
    .doc-toc.js .doc-toc-h{display:none}
    .doc-toc.js .doc-toc-btn{display:flex;width:100%;justify-content:space-between;align-items:center;min-height:52px;padding:.6rem 1rem;border:0;background:none;font:inherit;font-weight:700;color:var(--night);cursor:pointer}
    .doc-toc-btn::after{content:"";width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);margin:-4px 4px 0 0;transition:transform .15s}
    .doc-toc-btn[aria-expanded="true"]::after{transform:rotate(-135deg);margin-top:4px}
    .doc-toc ul{padding:0 1rem .6rem}
    .doc-toc.js .doc-toc-btn[aria-expanded="false"]+ul{display:none}
    .doc-grid{grid-template-columns:1fr}}

  /* ===== responsive review fixes (shared; loaded after page CSS) ===== */
  /* header between 641 and 820px: compress so nothing scrolls sideways; search stays in Explore */
  html{scroll-padding-top:calc(84px + 1.25rem)}
  /* page intro paragraphs use the full width of their column */
  .ph2>p,.ph p,.eh p,.oh p,.mh p,.vh p,.ric-head>p,.ch>p,.lh p,.ih p,.ah p,.gh p,.tools-head p{max-width:none}
  .logo .logo-icon{display:none;width:44px;height:44px}
  @media (min-width:641px) and (max-width:820px){.logo .logo-word{display:none}.logo .logo-icon{display:block}.bar{gap:.35rem}.explore{padding:0 .7rem}.top-links{gap:0}.top-links a,.top-links button,.top-links a.plus-link{padding:.6rem .35rem}}
  @media (max-width:1120px){.search button{width:44px;height:44px}}
  @media (max-width:380px){.explore{padding:0 .65rem}.bar{gap:.35rem}.logo img.logo-word{height:40px;width:auto}}
  /* section strip: wraps on desktop, scrolls with an edge fade on smaller screens */
  .subnav a{padding:.9rem .65rem;font-size:.92rem}
  @media (max-width:1440px){.subnav ul{gap:0}.subnav a{padding:.9rem .5rem;font-size:.88rem}}
  @media (min-width:901px){.subnav a{padding-top:.55rem;padding-bottom:.5rem}.subnav .strip-arrow{width:28px;height:28px}}
  .subnav ul.more{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 48px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 48px),transparent)}
  .subnav ul.more.at-end{-webkit-mask-image:none;mask-image:none}
  /* two-column layouts: never wider than the screen; inline column counts stack on smaller screens */
  .two-col>*{min-width:0}
  .two-col>.prose{max-width:none}
  @media (max-width:960px){.two-col[style*="grid-template-columns"]{grid-template-columns:minmax(0,1fr)!important}}
  @media (max-width:860px){.two-col{grid-template-columns:minmax(0,1fr)}.two-col>.side-box{order:-1}.side-box .btn{width:auto}}
  @media (min-width:861px) and (max-width:1200px){.two-col .evrow{grid-template-columns:70px minmax(0,1fr)}.two-col .evrow .acts{grid-column:2;justify-content:flex-start}}
  @media (max-height:950px){.side-box{position:static}}
  .side-box .tag.t-topic,.side-box .tags a{background:#fff;border:1px solid var(--line);margin:0}
  /* tables scroll inside their own box; on phones rows become small cards */
  .tbl-wrap{overflow-x:auto}
  @media (max-width:760px){
    .tbl.stack thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
    .tbl.stack tr{display:grid;grid-template-columns:1fr 1fr;gap:.25rem 1rem;padding:.9rem 0;border-bottom:1px solid var(--line)}
    .tbl.stack tr[hidden]{display:none}
    .tbl.stack td{border:0;padding:.15rem 0}
    .tbl.stack td:nth-child(1){grid-column:1/-1}}
  /* button pairs wrap with a gap instead of touching */
  p:has(> a.btn + a.btn){display:flex;flex-wrap:wrap;gap:.75rem;align-items:center}
  p > a.btn + a.btn{margin-left:0!important}
  /* card grids inside prose columns */
  .prose ul.cards3{padding-left:0;grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}
  .prose .cards3 h3{margin:0}.prose .cards3 li{margin:0}
  .dark-band .cards3 p{color:var(--ink-2)}
  /* lone last card in two-column mode spans the row with image and text side by side */
  @media (min-width:541px) and (max-width:900px){
    .cards3 li:last-child:nth-child(odd){grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr}
    .cards3 li:last-child:nth-child(odd) img{height:100%;aspect-ratio:auto;object-fit:cover}
    .benefits li:last-child:nth-child(odd),.doclist li:last-child:nth-child(odd),.svc-list li:last-child:nth-child(odd){grid-column:1/-1}}
  @media (min-width:1400px){.pgrid{grid-template-columns:repeat(4,1fr)}}
  /* checkboxes: comfortable tap rows, boxes keep their size */
  .chk{gap:0 1rem}
  .chk label{min-height:44px;align-items:center}
  .chk input{width:22px;height:22px;min-height:0;margin:0;flex:none}
  @media (max-width:900px){.chk{grid-template-columns:1fr 1fr}}
  @media (max-width:640px){.chk{grid-template-columns:1fr}}
  /* photo headers: darker top so breadcrumbs stay readable */
  .page-hero::after{background:linear-gradient(180deg,rgba(14,34,41,.55) 0%,rgba(14,34,41,.72) 45%,rgba(14,34,41,.92) 100%)}
  /* last band sits on the footer even when a script follows it */
  main>section:nth-last-child(2):has(+ script:last-child):is(.band,.dark-band,.req,.annual,.media-cta,.form-band,.join-band,.appointees,.types){margin-bottom:calc(-1*clamp(2.5rem,5vw,4.5rem))}
  /* page-specific fixes */
  @media (max-width:600px){.county .head{grid-template-columns:1fr;gap:.5rem}.county .head a{white-space:normal}}
  .doc .cover{overflow:hidden;min-height:0}.doc .cover img{display:block;object-position:top}
  @media (max-width:860px){.works{column-gap:2rem}.works li,.works li+li{padding-left:0;padding-right:0}.works li+li::before{display:none}}
  @media (min-width:561px) and (max-width:900px){.officers-band .people{grid-template-columns:1fr 1fr}}
  @media (min-width:541px) and (max-width:900px){.nums ul{grid-template-columns:repeat(6,1fr)}.nums li{grid-column:span 2}.nums li:nth-child(-n+2){grid-column:span 3}}
  @media (max-width:540px){.nums li:last-child{grid-column:1/-1}}
  @media (max-width:760px){.people{grid-template-columns:1fr 1fr}}
  @media (max-width:480px){.people{grid-template-columns:1fr}.person{display:grid;grid-template-columns:72px minmax(0,1fr);column-gap:.9rem;align-items:start}.person .photo{grid-row:1/span 4;width:72px;font-size:1.2rem}.person .role{margin-top:0}}
  @media (max-width:540px){.lead-story h3{font-size:1.25rem}.lead-story::after{background:linear-gradient(180deg,rgba(14,34,41,.25) 0%,rgba(14,34,41,.92) 55%)}}
  @media (max-width:540px){.explore-more{grid-template-columns:1fr}.explore-more a{min-height:0}}
  @media (max-width:900px){.dues{grid-template-columns:1fr}}
  .intro-grid{align-items:start}.intro-grid img{max-height:460px}
  .join-band .wrap{border-top:0;padding-top:0}
  @media (max-width:860px){.region img,.mh img{aspect-ratio:21/9;object-fit:cover;object-position:right center}}
  @media (max-width:860px){.svc-cat .lead-img{aspect-ratio:21/9;max-height:240px}}
  @media (max-width:560px){.svc-jump{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin-left:calc(-1*clamp(20px,5vw,96px));margin-right:calc(-1*clamp(20px,5vw,96px));padding-left:clamp(20px,5vw,96px);padding-right:clamp(20px,5vw,96px)}.svc-jump a{white-space:nowrap;min-height:44px;display:inline-flex;align-items:center}}
  @media (max-width:860px){.ta-layout .side-box{order:-1}}
  .lead-row{grid-template-columns:minmax(0,72ch) 340px;justify-content:start;column-gap:clamp(3rem,6vw,6rem)}
  @media (max-width:860px){.lead-row{grid-template-columns:minmax(0,1fr);row-gap:2rem}}
  .content .next,.content .rules{padding-left:0}ul.next li{margin:0}ul.next{max-width:62ch}
  .content{container-type:inline-size}
  @container (max-width:620px){ul.next{grid-template-columns:1fr}}
  @container (min-width:621px){ul.next{grid-template-columns:repeat(3,1fr)}}
  .onpage a{padding:.45rem 0 .45rem 1rem}
  .steps li:last-child{border-bottom:0}.content section:last-child{border-bottom:0;padding-bottom:0;margin-bottom:0}
  @media (max-width:1500px){.aud-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:700px){.aud-grid{grid-template-columns:1fr}}
  .aud-card li{padding:0}.aud-card li a{padding:.6rem 0;min-height:44px}
  .sub form{flex:1 1 340px;max-width:520px}.sub input{flex:1 1 160px;min-width:0}.sub form .btn{flex:none}
  @media (max-width:760px){.gallery{grid-template-columns:1fr 1fr;grid-template-rows:auto}.gallery img:first-child{grid-column:1/-1;grid-row:auto}.gallery img{aspect-ratio:4/3}}
  @media (max-width:860px){.serve img{aspect-ratio:16/9;max-height:340px}}
  .annual article::after{background:linear-gradient(180deg,rgba(14,34,41,.25) 0%,rgba(14,34,41,.6) 35%,rgba(14,34,41,.95) 100%)}
  .annual .t{text-shadow:0 1px 3px rgba(0,0,0,.5)}
  .prose ol.agenda{padding-left:0}
  .agenda li{grid-template-columns:2rem minmax(0,1fr) auto}
  @media (max-width:540px){.agenda li{grid-template-columns:1.75rem minmax(0,1fr)}.agenda li a{grid-column:2;justify-self:start}}
  .art-head{margin-left:0}.art-img-wrap{max-width:1100px;margin:0 0 1rem}
  @media (max-width:640px){.feed li{grid-template-columns:100px minmax(0,1fr)}.feed time{display:none}}
  .clip .outlet{white-space:nowrap}
  @media (max-width:540px){.ifilters select,.ifilters input{flex:1 1 100%;min-width:0}ul.ifilters,ul.filters,ul.ev-filters{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}ul.ifilters li,ul.filters li,ul.ev-filters li{flex:none}}
  @media (max-width:760px){.news-hero{min-height:clamp(220px,55vw,360px)}}
  @media (max-width:860px){.side-box dl{columns:2;column-gap:2rem}.side-box dt{break-after:avoid}.side-box dd{break-inside:avoid}}
  @media (max-width:540px){.side-box dl{columns:1}}

  /* dropdowns that always open downward */
  .dd-sel{position:relative;display:inline-block;vertical-align:top;max-width:100%}
  .dd-btn{display:flex;align-items:center;justify-content:space-between;gap:.75rem;width:100%;min-height:46px;padding:.4rem .9rem;border:1.5px solid var(--line);border-radius:8px;background:#fff;color:var(--ink);font:inherit;text-align:left;cursor:pointer}
  .dd-btn:focus-visible{outline:none;box-shadow:var(--focus)}
  .dd-btn::after{content:"";flex:none;width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-3px) rotate(45deg);transition:transform .15s}
  .dd-btn[aria-expanded="true"]::after{transform:translateY(2px) rotate(-135deg)}
  .dd-btn span{min-width:0;overflow-wrap:anywhere;line-height:1.3}
  .dd-list{position:absolute;top:calc(100% + 4px);left:0;min-width:100%;max-height:min(320px,60vh);overflow:auto;z-index:60;list-style:none;margin:0;padding:.3rem 0;background:#fff;border:1px solid var(--line);border-radius:8px;box-shadow:0 12px 28px rgba(14,34,41,.18)}
  .dd-list[hidden]{display:none}
  .dd-list li{padding:.55rem .9rem;cursor:pointer;color:var(--ink);white-space:nowrap}
  .dd-list li[aria-selected="true"]{font-weight:700;color:var(--night)}
  .dd-list li.on,.dd-list li:hover{background:var(--mist)}
  select.dd-native{position:absolute!important;width:1px!important;height:1px!important;min-width:0!important;min-height:0!important;padding:0!important;border:0!important;opacity:0;pointer-events:none;clip:rect(0 0 0 0)}
  /* ===== batch 3 ===== */
  .scroller{list-style:none;padding-left:0}
  @media (max-width:600px){.showcase{display:block;min-height:0}.showcase img{position:static;aspect-ratio:16/10;height:auto}.showcase::after{display:none}.showcase .t{background:var(--night);padding:1.25rem 1.25rem 1.5rem}}
  @media (min-width:541px) and (max-width:900px){.tgrid>li:last-child:nth-child(odd){grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;gap:0 1.25rem;align-items:start}}
  .tiles{grid-template-columns:repeat(5,minmax(0,1fr))}
  @media (max-width:1180px){.tiles{grid-template-columns:repeat(6,minmax(0,1fr))}.tile-s{grid-column:span 2}.tile-s:nth-child(n+4){grid-column:span 3}}
  @media (max-width:600px){.tiles{grid-template-columns:repeat(2,minmax(0,1fr))}.tile-s,.tile-s:nth-child(n+4){grid-column:auto}.tile-s:last-child:nth-child(odd){grid-column:1/-1}}
  .tile-s .delta svg{width:12px;height:12px;flex:none}.tile-s .val small{white-space:nowrap}
  .ceds li{grid-template-columns:minmax(0,1fr) minmax(0,40%)}.ceds li span{text-align:right}
  @media (max-width:600px){.ceds li{grid-template-columns:1fr;gap:.15rem}.ceds li span{text-align:left}}
  @media (max-width:1000px){.ceds{grid-template-columns:1fr}.pipeline ol{grid-template-columns:1fr 1fr;row-gap:1.5rem}}
  @media (max-width:540px){.pipeline ol{grid-template-columns:1fr}}
  .art-head{max-width:none}.art-head h1{max-width:24ch}.art-head .meta{max-width:72ch}
  @media (min-width:861px){.two-col:has(>.prose){grid-template-columns:minmax(0,1fr) 340px;column-gap:4rem}.two-col>.prose>*{max-width:72ch}}
  .dri-grid{grid-template-columns:minmax(0,72ch) 360px;justify-content:start;column-gap:clamp(3rem,6vw,8rem)}
  @media (max-width:860px){.dri-grid{grid-template-columns:minmax(0,1fr)}}
  :is(p,div):has(> a.btn[style*="margin-left"]){display:flex;flex-wrap:wrap;gap:.75rem;align-items:center}
  a.btn[style*="margin-left"]{margin-left:0!important}
  @media (max-width:700px){.stage::after{background:linear-gradient(180deg,rgba(14,34,41,.5) 0%,rgba(14,34,41,.92) 45%)}}
  @media (max-width:760px){.tbl td:last-child a,.tbl.stack td a{display:inline-block;padding:.6rem .25rem .6rem 0;min-width:44px}}
  .cam h3 a{display:inline}.cam h3 svg{display:inline-block;vertical-align:-1px;margin-left:.3rem;width:14px;height:14px;opacity:.7}
  @media (max-width:600px){.ftools>*,.atools>*,.mm-tools>*{flex:1 1 100%;min-width:0}.ftools>.btn{flex:0 0 auto}.ftools input,.atools input,.mm-tools select{min-width:0;max-width:100%}}
  @media (max-width:860px){.types ul{grid-template-columns:1fr 1fr}.types a{min-height:0}}
  @media (max-width:540px){.types ul{grid-template-columns:1fr}}
  .atable-wrap{overflow-x:auto}
  @media (max-width:760px){
    .atable thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
    .atable tr{display:grid;grid-template-columns:1fr 1fr;gap:.25rem 1rem;padding:.9rem 0;border-bottom:1px solid var(--line)}
    .atable td{border:0;padding:.15rem 0}
    .atable td:nth-child(1),.atable td:nth-child(5){grid-column:1/-1}}
  .mega{max-height:calc(100dvh - 84px);overscroll-behavior:contain}
  @media (max-width:900px){.m-only{display:none}}
  @media (max-width:640px){.m-only{display:block}}
  @media (min-width:861px) and (max-width:1100px){.two-col .form{grid-template-columns:1fr}}
  .form{align-items:end}
  @media (max-width:800px){.swatches{grid-template-columns:repeat(3,1fr)}}
  @media (max-width:560px){.swatches{grid-template-columns:1fr}.swatches li{display:grid;grid-template-columns:88px 1fr}.swatches .c{height:auto;min-height:72px}}
  @media (max-width:520px){.logos{grid-template-columns:1fr}}
  .ftools .btn[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .ph2{padding-bottom:2.5rem}
  @media (max-width:700px){.clip{grid-template-columns:1fr}}
  @media (min-width:701px){.clip{grid-template-columns:110px minmax(0,1fr) max-content}}
  .sitemap-cols{columns:15rem;column-gap:3rem}
  @media (max-width:600px){.art-head .meta>span:nth-child(even){display:none}.art-head .meta{gap:.2rem .9rem}}
  .sitemap-cols>div{margin-bottom:2rem}.sitemap-cols h2{break-after:avoid}.sitemap-cols li{break-inside:avoid}

  /* ===== TEMPLATE SYSTEM: the last word on heading and spacing (see docs/04-page-templates.md) =====
     Every page uses one of three headings (photo, plain, detail) with the same measurements:
     breadcrumb 24px above the title, intro 16px below it, controls 32px below the intro,
     content 48px under a photo heading and 40px under a plain or detail heading,
     and 96px of space before the footer when the page ends on white. */
  :root{--t-h1:clamp(2.2rem,4.5vw,3.6rem);--t-h1-detail:clamp(1.9rem,3.6vw,3.2rem);--t-lede:clamp(1.05rem,1.4vw,1.25rem);--t-gap-photo:3rem;--t-gap:2.5rem;--t-ctl:2rem;--t-end:clamp(4rem,7vw,6rem)}
  /* plain heading (also the base for the listing headings) */
  .ph2 .crumbs{color:var(--ink-2)}.ph2 h1{color:var(--night)}.ph2 p{color:var(--ink-2);max-width:none}
  .page-hero h1,.ph2 h1,.ph h1,.eh h1,.mh h1,.ch h1,.vh h1,.ric-head h1{font-size:var(--t-h1)!important}
  .art-head h1{font-size:var(--t-h1-detail)!important}
  .ph2,.ph,.eh,.mh,.ch,.vh,.ric-head,.art-head{padding-top:3.5rem!important;padding-bottom:0!important}
  main .crumbs{margin:0 0 1.5rem!important;font-size:.9rem!important;line-height:1.5!important}
  .page-hero h1+p,.ph2 h1+p,.ph h1+p,.eh h1+p,.mh h1+p,.ch h1+p,.vh h1+p,.ric-head h1+p{font-size:var(--t-lede)!important;margin:1rem 0 0!important}
  /* one photo heading height */
  .page-hero{min-height:min(48vh,440px)!important}
  /* filters, tabs and figures inside a heading sit the same distance under the intro */
  .ph>h1+p+*,.eh>h1+p+*,.mh>h1+p+*,.ch>h1+p+*,.vh>h1+p+*,.ric-head>h1+p+*,.mh>div>h1+p+*,.vh>div>h1+p+*{margin-top:var(--t-ctl)!important}
  .ch>:last-child,.ric-head>:last-child,.ph>:last-child{margin-bottom:0!important}.fstatus:empty{min-height:0;margin:0}
  /* content starts the same distance under every heading */
  main>.ph2+*,main>.art-head+*,main>.ric-head+*,main>.ch+*,main>.vh+*,main>.mh+*,main>.ph+*,main>.eh+*{margin-top:0!important;padding-top:var(--t-gap)!important}
  main>.ph2+*>:first-child:not(.wrap),main>.ph2+*>.wrap:first-child>:first-child{margin-top:0!important}
  main>.page-hero+*{margin-top:0!important;padding-top:var(--t-gap-photo)!important}
  /* a colored block keeps its own padding and sits below the heading instead */
  main>.ph2+.officers-band,main>.ph2+.mb-roi{margin-top:var(--t-gap)!important;padding-top:2.5rem!important}
  /* the same space before the footer on every page; colored bands run to the footer */
  main{padding-bottom:0!important}
  main>:nth-last-child(1 of :not(script,style)){margin-bottom:0!important}
  main>:nth-last-child(1 of :not(script,style)):not(.email-band,.dark-band,.archive,.annual,.media-cta,.region,.form-band,.events,.how,.types){padding-bottom:var(--t-end)!important;margin-bottom:0!important}
  main>:nth-last-child(1 of :not(script,style)):not(.email-band,.dark-band,.archive,.annual,.media-cta,.region,.form-band,.events,.how,.types)>.wrap:nth-last-child(1 of :not(script,style)){padding-bottom:0!important;margin-bottom:0!important}
  main>:nth-last-child(1 of :not(script,style)):not(.email-band,.dark-band,.archive,.annual,.media-cta,.region,.form-band,.events,.how,.types)>:last-child:not(script,style),.doc-body>.doc-sec:nth-last-child(1 of .doc-sec){margin-bottom:0!important}
  .doc-story .doc-body>.doc-sec:nth-last-child(1 of .doc-sec){padding-bottom:0!important}
  .prose>:last-child,.doc-body>:last-child,.cp-main>:last-child{margin-bottom:0}
  .doc-body>.doc-sec:nth-last-child(1 of .doc-sec)>:last-child,main>:nth-last-child(1 of :not(script,style)):not(.email-band,.dark-band,.archive,.annual,.media-cta,.region,.form-band,.events,.how,.types)>.wrap:nth-last-child(1 of :not(script,style))>:last-child{margin-bottom:0!important}
  main>.two-col:nth-last-child(1 of :not(script,style))>.art-body{padding-bottom:0!important}
  main>.ph2+.two-col>.prose>:first-child,main>.mh+*>.mtools:first-child,main>.page-hero+*>:first-child:not(.wrap){margin-top:0!important}
  .page-hero .crumbs{max-width:none!important}
  .ric-head .chips+.stage{margin-top:var(--t-gap)!important}
  @media (max-width:700px){.page-hero .wrap{padding-top:2rem}}@media (max-height:800px) and (min-width:701px){.page-hero .wrap{padding-top:3rem}}
  .art-head h1:has(>.mdate){display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:.75rem;align-items:start;margin-top:.5rem}
  a[href^="tel:"]{white-space:nowrap}
  /* one heading size inside reading columns */
  .doc-sec>h2,.cp-main h2,.prose h2{font-size:1.75rem}
"""
NARROW_ALL = '\n  .narrow-page .wrap.art-head{max-width:1140px!important;margin-left:auto!important}\n  .narrow-page .wrap{max-width:1140px;width:calc(100% - 2*clamp(20px,5vw,72px));padding-left:0;padding-right:0;margin-left:auto;margin-right:auto;box-sizing:border-box}\n  .narrow-page .page-hero h1,.narrow-page .page-hero p{max-width:none}\n'
def page(title, note, body_css, body, current='', subnav_items=None):
    return link_contacts(wrap_tables(amp_titles(fix_links(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Merriweather:wght@700;900&family=Public+Sans:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
<style>{CSS}{FOOTER_CSS}{body_css}{FIX_CSS}{NARROW_ALL}</style>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
{header(current, subnav_items)}
<main id="main"{"" if ("Homepage" in title or 'class="wrap doc' in body or body.startswith('<!--wide-->')) else ' class="narrow-page"'}>
{body}
</main>
{footer()}
{SCRIPT}
</body>
</html>'''))))

# ============================================================ HOME
HOME_CSS = r'''
  .hero{position:relative;min-height:min(80vh,820px);display:flex;align-items:flex-end;color:#fff;background:var(--night)}
  .hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 40%}
  .hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,.15) 0%,rgba(14,34,41,.25) 45%,rgba(14,34,41,.88) 100%)}
  .hero .wrap{position:relative;z-index:2;padding-top:6rem;padding-bottom:3rem;width:100%}
  @media (max-width:700px){.hero h1{text-wrap:balance!important;white-space:normal!important}.hero h1 br.hb{display:none}}
  .hero p{font-size:clamp(1.1rem,1.5vw,1.3rem);max-width:38em;color:#E6EEF0;margin:1.25rem 0 1.5rem}
  .hero .cta{display:flex;gap:.75rem;flex-wrap:wrap}
  .credit{position:absolute;left:clamp(20px,5vw,96px);bottom:.6rem;font-size:.75rem;color:#B9CDD3;z-index:2}
  .featured{background:var(--night);color:#fff;padding:0 0 3.5rem}
  .featured{padding-top:2.5rem}
  .card{position:relative;border-radius:var(--radius);overflow:hidden;background:var(--night-2);display:flex;flex-direction:column}
  .card img{aspect-ratio:16/9;object-fit:cover;width:100%}
  .card .body{padding:1.1rem 1.2rem 1.3rem}
  .card h3{margin-top:.3rem}
  .card h3 a{color:#fff;text-decoration:none}
  .card h3 a::after{content:"";position:absolute;inset:0}
  .card:hover{background:#1C4150}
  .card:has(a:focus-visible){box-shadow:var(--focus)}
  @media (max-width:860px){.featured .wrap[style]{grid-template-columns:1fr!important}}
  .topics{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .tile{position:relative;border-radius:var(--radius);overflow:hidden;aspect-ratio:4/3;background:var(--night);color:#fff;display:flex;align-items:flex-end}
  .tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
  .tile:hover img{transform:scale(1.04)}
  .tile::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,0) 35%,rgba(14,34,41,.9) 100%)}
  .tile .t{position:relative;z-index:2;padding:1.25rem}
  .tile h3{font-size:1.45rem;font-weight:800;letter-spacing:-.01em}
  .tile h3 a{color:#fff;text-decoration:none}
  .tile h3 a::after{content:"";position:absolute;inset:0}
  .tile p{margin:.35rem 0 0;color:#DCE7EA;font-size:.98rem;line-height:1.45}
  .tile:has(a:focus-visible){box-shadow:var(--focus)}
  @media (max-width:860px){.topics{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.topics{grid-template-columns:1fr}}
  .meet{background:var(--mist)}
  .mcard{background:#fff;border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;display:flex;flex-direction:column}
  .mcard .mimg{position:relative;height:0;padding-top:50%;background:var(--night);overflow:visible}
  .mcard .mimg img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .mcard .mdate{position:absolute;left:.75rem;bottom:-.9rem;min-width:58px;padding:.35rem .5rem;border-radius:6px;text-align:center;line-height:1.05;box-shadow:0 4px 12px rgba(0,0,0,.2)}
  .mcard .mdate small{display:block;font-size:.7rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
  .mcard .mdate b{display:block;font-size:1.5rem;font-weight:800}
  .mcard .mbody{padding:1.4rem 1.2rem 1.1rem;display:flex;flex-direction:column;gap:.35rem;flex:1}
  .mcard .when{font-weight:700;font-size:.9rem;letter-spacing:.01em}
  .mcard h3{font-size:1.08rem}
  .mcard h3 a{color:var(--ink);text-decoration:none}
  .mcard h3 a:hover{text-decoration:underline}
  .mcard .where{color:var(--ink-2);font-size:.95rem;margin-top:auto}
  .meet .scroll-nav{color:var(--night)}
  .news-grid{display:grid;grid-template-columns:1.3fr 1fr;gap:3rem}
  .lead-story{position:relative;border-radius:var(--radius);overflow:hidden;color:#fff;min-height:420px;display:flex;align-items:flex-end;background:var(--night)}
  .lead-story img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .lead-story::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,0) 30%,rgba(14,34,41,.92) 100%)}
  .lead-story .t{position:relative;z-index:2;padding:1.5rem}
  .lead-story h3{font-size:1.6rem;font-weight:800;margin-top:.3rem}
  .lead-story h3 a{color:#fff;text-decoration:none}
  .lead-story h3 a::after{content:"";position:absolute;inset:0}
  .lead-story:has(a:focus-visible){box-shadow:var(--focus)}
  .news-list{list-style:none;margin:0;padding:0}
  .news-list li{border-top:1px solid var(--line);padding-top:.95rem;padding-bottom:.95rem}
  .news-list li:last-child{border-bottom:1px solid var(--line)}
  .news-list time{font-size:.9rem;color:var(--ink-2)}
  .news-list h3{font-size:1.05rem;margin-top:.2rem}
  .news-list h3 a{color:var(--ink);text-decoration:none}
  .news-list h3 a:hover{text-decoration:underline}
  @media (max-width:860px){.news-grid{grid-template-columns:1fr}.lead-story{min-height:320px}}
  .region{background:var(--night);color:#fff}
  .region h2{color:#fff}
  .region .wrap{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
  .region p{color:#D5E4E8}
  .region ul{list-style:none;margin:1rem 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:.4rem 1.5rem;font-weight:600}
  .region li{border-bottom:1px solid rgba(255,255,255,.18);padding-top:.4rem;padding-bottom:.4rem}
  .region img{border-radius:var(--radius);width:100%}
  .region a.btn{margin-top:1.5rem}
  @media (max-width:860px){.region .wrap{grid-template-columns:1fr}}
'''

HOME_MEETINGS=[('Dec','3','Thursday, December 3 at 1:00 p.m.','Tampa Bay Coastal Master Plan Joint Workgroup','Online (Zoom)'),('Dec','10','Thursday, December 10 at 9:00 a.m.','Agency on Bay and Coastal Management','Council Chambers and Online (Zoom)'),('Dec','10','Thursday, December 10 at 3:00 p.m.','Nominating Committee','Online (Zoom)'),('Dec','14','Monday, December 14 at 9:00 a.m.','Executive Budget Committee','Council Chambers and Online (Zoom)'),('Dec','14','Monday, December 14 at 10:00 a.m.','Council Meeting','Council Chambers and Online (Zoom)'),('Dec','15','Tuesday, December 15 at 10:00 a.m.','LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance','Virtual Workshop (Zoom)')]
def mcard(mon,day,when,title,where):
    bg,fg,img=ev_style(title)
    return f'<li class="mcard"><div class="mimg"><img src="img/{img}" alt="" width="700" height="438" loading="lazy"><span class="mdate" style="background:{bg};color:{fg}"><small>{mon}</small><b>{day}</b></span></div><div class="mbody"><div class="when" style="color:{bg}">{when}</div><h3><a href="event.html">{title}</a></h3><div class="where">{where}</div></div></li>'
HOME = f'''
  <section class="hero" aria-labelledby="hero-h">
    <img src="img/hero-skyway.jpg" alt="" width="1800" height="624" fetchpriority="high">
    <div class="wrap wide">
      <h1 id="hero-h" style="font-size:clamp(2.6rem,4.2vw,4.1rem);text-wrap:nowrap">Convening the Tampa&nbsp;Bay<br class="hb"> Region Since 1962</h1>
      <p>The Tampa Bay Regional Planning Council coordinates planning among the region's local governments on storms, sea level rise, the economy, and the natural environment.</p>
      <div class="cta"><a class="btn btn-sun" href="#topics">What We Do</a><a class="btn btn-ghost" href="events.html">Upcoming Meetings</a></div>
    </div>
  </section>

  <section class="featured" aria-labelledby="feat-h">
    <div class="wrap wide">
      <div class="sec-head" style="margin-bottom:1.25rem;align-items:baseline"><h2 id="feat-h" style="color:#fff;font-size:1.5rem">Recently Published</h2><a href="recent.html" style="color:#fff;font-weight:600">All Recent Updates</a></div>
    </div>
    <div class="wrap wide" style="display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem">
      <article class="card"><img src="img/summit.jpg" alt="A full conference room at the Regional Resiliency Summit" width="1000" height="667"><div class="body"><span class="kind">Event</span><h3><a href="#">Registration Is Open for the 2027 Regional Resiliency Summit</a></h3></div></article>
      <article class="card"><img src="img/oaks.jpg" alt="A road shaded by a canopy of live oaks" width="900" height="594"><div class="body"><span class="kind">Report</span><h3><a href="#">Tampa Bay's Regional Tree Canopy: Current Management and Opportunities for Growth</a></h3></div></article>
      <article class="card"><img src="img/flooding.jpg" alt="A flooded neighborhood street after a storm" width="900" height="594"><div class="body"><span class="kind">Resource</span><h3><a href="#">Hurricane Preparedness and Recovery Resources for Residents and Local Governments</a></h3></div></article>
    </div>
  </section>

  <section class="band" id="topics" aria-labelledby="topics-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="topics-h">What We Do</h2><a href="services.html">Member Services</a></div>
      <ul class="topics">
        <li class="tile"><img src="img/resiliency.jpg" alt="" width="900" height="311"><div class="t"><h3><a href="program-resiliency.html">Resiliency Planning</a></h3><p>Regional planning for sea level rise, flooding, and heat.</p></div></li>
        <li class="tile"><img src="img/hurricane.jpg" alt="" width="900" height="594"><div class="t"><h3><a href="program-emergency.html">Emergency Management</a></h3><p>Hurricane planning, hazardous materials safety, and recovery.</p></div></li>
        <li class="tile"><img src="img/mangrove.jpg" alt="" width="900" height="311"><div class="t"><h3><a href="program-environment.html">Environmental Planning</a></h3><p>Tampa Bay, its watershed, and air quality.</p></div></li>
        <li class="tile"><img src="img/skyline.jpg" alt="" width="900" height="311"><div class="t"><h3><a href="program-economy.html">Economic Development</a></h3><p>The region's economic strategy and fiscal impact analysis.</p></div></li>
        <li class="tile"><img src="img/map.jpg" alt="" width="1200" height="453"><div class="t"><h3><a href="program-data.html">Data &amp; Technology</a></h3><p>Regional GIS data, 3D visualization, and StoryMaps.</p></div></li>
      </ul>
    </div>
  </section>

  <section class="band meet" aria-labelledby="meet-h">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="meet-h">Upcoming Meetings</h2><p>Open to the public, in the Council Chambers and online (Zoom).</p></div>
        <div class="scroll-nav" data-scroll-for="scroller"><button type="button" data-dir="-1" aria-label="Scroll meetings left"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button type="button" data-dir="1" aria-label="Scroll meetings right"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></div>
      <ul class="scroller" id="scroller" data-scroller tabindex="0" aria-label="Upcoming meetings, scrollable">
        {''.join(mcard(*m) for m in HOME_MEETINGS)}
      </ul>
      <p style="margin:0"><a href="events.html">Full Calendar</a> or <a href="videos.html">Meeting Recordings</a></p>
    </div>
  </section>

  <section class="band" aria-labelledby="news-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="news-h">News</h2><a href="news.html">All News</a></div>
      <div class="news-grid">
        <article class="lead-story"><img src="img/img9079.jpg" alt="" width="700" height="462"><div class="t"><span class="kind">Award</span><h3><a href="#">TBRPC Honored With 2026 Impact Award From the National Association of Development Organizations</a></h3></div></article>
        <ul class="news-list">
          <li><time datetime="2026-11-19">November 19, 2026</time><h3><a href="#">Award of Merit for the Economic Analysis of Multi-Use Trails in Hillsborough County</a></h3></li>
          <li><time datetime="2026-11-04">November 4, 2026</time><h3><a href="#">Council Newsletter, October 2026</a></h3></li>
          <li><time datetime="2026-10-19">October 19, 2026</time><h3><a href="#">Economic Analysis of Multi-Use Trails in Hillsborough County</a></h3></li>
          <li><time datetime="2026-10-12">October 12, 2026</time><h3><a href="#">Debrief on the Dengue Fever Outbreak</a></h3></li>
          <li><time datetime="2026-09-29">September 29, 2026</time><h3><a href="#">Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps</a></h3></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="band region" aria-labelledby="region-h">
    <div class="wrap">
      <div>
        <h2 id="region-h">Who We Serve</h2>
        <p style="margin-top:1rem">Created in 1962, the Council is a public agency governed by elected officials and gubernatorial appointees from its member counties and cities.</p>
        <ul><li>Citrus County</li><li>Manatee County</li><li>Hernando County</li><li>Pasco County</li><li>Hillsborough County</li><li>Pinellas County</li></ul>
        <a class="btn btn-sun" href="get-involved.html">Get Involved</a>
      </div>
      <img src="img/map.jpg" alt="Map of the Tampa Bay region showing the member counties along the Gulf coast" width="1200" height="453">
    </div>
  </section>
'''

# ============================================================ INFORMATION CENTER
RIC_CSS = r'''
  body{background:var(--night);color:#fff}
  h2{color:#fff}
  a{color:#fff}
  .ric-head{padding-top:3.5rem;padding-bottom:1.5rem}
  .ric-head h1{font-size:clamp(2.2rem,4.5vw,3.4rem)}
  .ric-head p{color:#C9D9DE;max-width:60em;font-size:1.1rem;margin:1rem 0 1.5rem}
  .chips{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0;padding:0}
  .chips button{min-height:44px;padding:.4rem 1.1rem;border-radius:999px;border:1.5px solid rgba(255,255,255,.4);background:transparent;color:#fff;font:600 .95rem var(--sans);cursor:pointer}
  .chips button:hover{border-color:#fff}
  .chips button[aria-pressed="true"]{background:#fff;color:var(--night);border-color:#fff}
  .stage{position:relative;border-radius:12px;overflow:hidden;min-height:440px;display:flex;align-items:flex-end;background:var(--night-2);margin:1rem 0 0}
  .stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .stage::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,34,41,.95) 0%,rgba(14,34,41,.6) 50%,rgba(14,34,41,.15) 100%)}
  .stage .t{position:relative;z-index:2;padding:2.5rem;max-width:620px}
  .stage h2{font-size:clamp(1.6rem,3vw,2.4rem);margin-top:.4rem}
  .stage p{color:#D5E4E8;margin:.75rem 0 1.25rem}
  .play{display:inline-flex;align-items:center;gap:.6rem}
  .play .disc{width:28px;height:28px;border-radius:50%;background:var(--ink);color:var(--sun);display:inline-grid;place-items:center}
  .play .disc svg{width:12px;height:12px;margin-left:2px}
  .ric-head .live,.stage .live{display:inline-block;font-size:.72rem;font-weight:800;letter-spacing:.08em;padding:.15rem .5rem;border-radius:3px;background:#D8402B;color:#fff;vertical-align:middle;margin-left:.5rem}
  .live.soon{background:transparent;border:1.5px solid var(--sun);color:var(--sun)}
  .row{padding-top:2.25rem;padding-bottom:.5rem}
  .row .sec-head{margin-bottom:1rem;align-items:center}
  .row .sec-head p{color:#B9CDD3}
  .row h2{font-size:1.5rem}
  .row .scroll-nav{color:#fff}
  .vcard{position:relative;background:transparent;border-radius:8px}
  .vcard .thumb{position:relative;border-radius:8px;overflow:hidden;aspect-ratio:16/9;background:var(--night-2)}
  .vcard .thumb img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
  .vcard .thumb iframe,.vcard .thumb video,.vcard .thumb .tchart,.vcard .thumb img.live-img,.stage iframe,.stage video{position:absolute;inset:0;width:100%;height:100%;border:0;pointer-events:none;object-fit:cover}
  .vcard .thumb iframe.map{width:200%;height:200%;transform:scale(.5);transform-origin:0 0}
  .vcard .thumb img.live-img{object-fit:contain;background:#fff}
  .vcard .thumb .open,.stage .open{position:absolute;inset:0;z-index:3}
  .vcard .thumb:has(.open):hover{outline:3px solid var(--sun);outline-offset:-3px}
  .stage>.open{z-index:1}.stage .t{z-index:2}
  .fstatus{margin:.75rem 0 0;color:#C7D7DC;font-size:.95rem;min-height:1.4em}.fstatus a{color:#fff;font-weight:700}
  .vcard:hover .thumb img{transform:scale(1.04)}
  .vcard .dur{position:absolute;right:.5rem;bottom:.5rem;background:rgba(0,0,0,.75);color:#fff;font-size:.75rem;font-weight:700;padding:.15rem .45rem;border-radius:3px}
  .vcard .pl{position:absolute;left:.6rem;bottom:.6rem;width:34px;height:34px;border-radius:50%;background:rgba(255,255,255,.92);color:var(--night);display:grid;place-items:center}
  .vcard .pl svg{width:13px;height:13px;margin-left:2px}
  .vcard.doc .thumb{aspect-ratio:16/9}
  .vcard .kind{margin-top:.7rem}
  .vcard h3{font-size:1rem;margin-top:.25rem;line-height:1.35}
  .vcard h3 a{text-decoration:none}
  .vcard h3 a::after{content:"";position:absolute;inset:0}
  .vcard:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .vcard .meta{display:block;font-size:.82rem;color:#B9CDD3;margin-top:.3rem}
  .vcard[hidden]{display:none}
  .row[data-empty="true"]{display:none}
  .bodies{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:.75rem}
  .bodies a{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:1rem 1.1rem;border:1px solid rgba(255,255,255,.2);border-radius:8px;text-decoration:none;font-weight:600;color:#fff;line-height:1.3}
  .bodies a:hover{border-color:var(--sun);color:var(--sun)}
  .bodies svg{width:16px;height:16px;flex:none}
  .bodies small{display:block;font-weight:400;color:#B9CDD3;font-size:.85rem;margin-top:.25rem}
  @media (max-width:860px){.bodies{grid-template-columns:1fr}.stage .t{padding:1.5rem}}
  .vitals{padding-top:2.5rem;padding-bottom:1rem}
  .vitals .sec-head p{color:#B9CDD3}
  .tiles{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:1rem}
  .tile-s{background:var(--night-2);border-radius:8px;padding:1.1rem 1.2rem 1rem;display:flex;flex-direction:column;gap:.2rem;min-height:170px}
  .tile-s .lbl{font-size:.9rem;color:#C9D9DE}
  .tile-s .val{font-size:2rem;font-weight:700;line-height:1.1;letter-spacing:-.02em;color:#fff}
  .tile-s .val small{font-size:.95rem;font-weight:500;color:#C9D9DE;margin-left:.25rem;letter-spacing:0}
  .tile-s .delta{font-size:.85rem;color:#C9D9DE;display:flex;align-items:center;gap:.35rem}
  .tile-s .delta svg{width:12px;height:12px}
  .tile-s svg.spark{width:100%;height:36px;margin-top:auto}
  .tile-s .src{font-size:.75rem;color:#8EA6AE}
  @media (max-width:1000px){.tiles{grid-template-columns:repeat(3,1fr)}}
  @media (max-width:600px){.tiles{grid-template-columns:1fr 1fr}}
  .req{border-top:1px solid rgba(255,255,255,.15);margin-top:3rem;padding-top:2.5rem;padding-bottom:3.5rem}
  .req .wrap{display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center}
  .req p{margin:0;color:#C9D9DE;max-width:46em}
'''

CAMS=[
 # (image, title, caption, filter, operator, source page, embed) ; embed: ('iframe', url) | ('yt', id) | ('hls', url) | None
 ('safety-harbor.jpg','Gulfport Casino and Beach','Boca Ciega Bay, Gulfport Beach, and the historic Casino Ballroom','beaches','The Gabber Newspaper','https://thegabber.com',('iframe','https://relay.ozolio.com/pub.api?cmd=embed&oid=EMB_FXEW00001411')),
 ('skyline.jpg','Downtown Tampa Skyline','Skyline and Hyde Park from the Epicurean Hotel','cities','EarthCam','https://www.earthcam.com/usa/florida/tampa/skyline/',('hls','https://videos-3.earthcam.com/fecnetwork/31181.flv/playlist.m3u8')),
 ('pier.jpg','Anna Maria City Pier','Looking east over the bay','beaches','FOX 13 Tampa Bay','https://www.fox13news.com/anna-maria-city-pier-live-webcam',('iframe','https://api.wetmet.net/widgets/stream/frame.php?uid=8e5b631f94c4ba1c2ed1670e3968d108')),
 ('seagrass.jpg','USF College of Marine Science Waterfront','Bayboro Harbor, St. Petersburg','bay','FOX 13 Tampa Bay','https://www.fox13news.com/st-petersburg-webcam-usf',('iframe','https://api.wetmet.net/widgets/stream/frame.php?uid=176b1371c833942f3baaa99cb9c30a80')),
 ('plant-park.jpg','Tampa SkyTower East','Looking east toward downtown along Kennedy Boulevard','cities','FOX 13 Tampa Bay','https://www.fox13news.com/tampa-webcam-skytower-east-view',('iframe','https://api.wetmet.net/widgets/stream/frame.php?uid=b1f4ba01a3999d77cb210412e735e063')),
 ('clearwater.jpg','St. Pete Beach, Sirata Beach Resort','Gulf beach at St. Pete Beach','beaches','FOX 13 Tampa Bay','https://www.fox13news.com/st-pete-beach-webcam',('iframe','https://api.wetmet.net/widgets/stream/frame.php?uid=4a2a875dbed14bd766440541030da0d9')),
 ('palms-wind.jpg','Hudson Beach','Pasco County\u2019s Gulf shoreline from the Inn on the Gulf','beaches','FOX 13 Tampa Bay','https://www.fox13news.com/hudson-webcam',('iframe','https://media.foxtv.com/wtvt/weather/webcam-pages/pasco-beach.html')),
 ('river.jpg','Hillsborough River and Riverfront','From the University of Tampa','cities','SkylineWebcams','https://www.skylinewebcams.com/webcam/united-states/florida/tampa/tampa-hillsborough-river.html',('yt','QvNWCIOaB4Y')),
 ('heron.jpg','Homosassa Springs Manatees','Ellie Schiller Homosassa Springs Wildlife State Park','rivers','Explore.org with Save the Manatee Club','https://explore.org/livecams/manatees',('yt','Fp7l8XASb9Y')),
 ('oaks.jpg','Crystal River','Live river cam','rivers','Discover Crystal River','https://discovercrystalriverfl.com/live-river-cam',('yt','R_L7_r0lXw4')),
 ('mangrove.jpg','Homosassa River at MacRae\u2019s','Boat ramp on the Homosassa River','rivers','Discover Crystal River','https://discovercrystalriverfl.com/live-river-cam',('yt','YGD4JppXDD8')),
 ('summit-collage.jpg','Bradenton Beach','Gulf beach on Anna Maria Island','beaches','EarthCam','https://www.earthcam.com/usa/florida/annamariaisland/',('hls','https://videos-3.earthcam.com/fecnetwork/14561.flv/playlist.m3u8')),
 ('cover-coast.jpg','St. Joseph Sound, Dunedin','Toward Honeymoon and Caladesi islands','bay','EarthCam','https://www.earthcam.com/usa/florida/dunedin/stjosephsound/',('hls','https://videos-3.earthcam.com/fecnetwork/31179.flv/playlist.m3u8')),
 ('pines.jpg','Werner-Boyce Salt Springs, Port Richey','Inlets and bayous of the state park','bay','EarthCam','https://www.earthcam.com/usa/florida/portrichey',('hls','https://videos-3.earthcam.com/fecnetwork/16680.flv/playlist.m3u8')),
 ('hero-skyway.jpg','Sunshine Skyway Bridge','I-275 at the main span','bridges','FDOT via FL511','https://fl511.com/map/Cctv/3862',None),
 ('img9079.jpg','Howard Frankland and Gandy Bridges','I-275 and US 92 across Old Tampa Bay','bridges','FDOT via FL511','https://fl511.com',None),
 ('standing-water.jpg','Anclote River Near Elfers','USGS water camera, operated with Pasco County','rivers','USGS','https://fl.water.usgs.gov/watercam/anclote_river_nr_elfers_time-lapse-video.html',None),
 ('datacenter.jpg','Port Tampa Bay Cruise Terminal','Ships arriving and departing','transport','Port Tampa Bay','https://www.porttb.com',None),
 ('cover-reach.jpg','Fort De Soto Historic Fort','Wildlife camera trap at the fort','bay','Eckerd College','https://desotocams.eckerd.edu/historic-fort-camera-8',None),
]
# Only feeds that play: EarthCam streams return 403/404 and still-only tiles have no live view (checked Dec 2026).
CAMS = [c for c in CAMS if c[6] and c[6][0] != 'hls']
def cam_embed(emb, img, title):
    still=f'<img src="img/{img}" alt="" width="700" height="438" loading="lazy">'
    if not emb: return still
    kind,v=emb
    src = f'https://www.youtube-nocookie.com/embed/{v}?autoplay=1&mute=1&controls=0&rel=0&playsinline=1&loop=1&playlist={v}' if kind=='yt' else v
    return still+f'<span class="embed" data-kind="{kind}" data-src="{src}" data-title="{title}"></span>'
def vcard(kind, img, title, meta, dur=None, typ='recording', play=True, live=None):
    pl = f'<span class="pl" aria-hidden="true"><svg viewBox="0 0 12 12"><path d="M2 1l9 5-9 5z" fill="currentColor"/></svg></span>' if play else ''
    d = f'<span class="dur">{dur}</span>' if dur else ''
    src_url = EXTFIX.get(title)
    if live or src_url:
        lv = f'<span class="embed" data-kind="{live[0]}" data-src="{live[1]}" data-title="{title}"></span>' if live else ''
        ov = f'<a class="open" href="{src_url}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"></a>' if src_url else ''
        return f'<li class="vcard" data-type="{typ}"><div class="thumb"><img src="img/{img}" alt="" width="700" height="438">{lv}{ov}{pl}{d}</div><span class="kind">{kind}</span><h3><a href="{src_url or "#"}">{title}</a></h3><span class="meta">{meta}</span></li>'
    return f'<li class="vcard" data-type="{typ}"><div class="thumb"><img src="img/{img}" alt="" width="700" height="438">{pl}{d}</div><span class="kind">{kind}</span><h3><a href="#">{title}</a></h3><span class="meta">{meta}</span></li>'

def camcard(c):
    img, t, d, f, src, u, emb = c
    return f'<li class="vcard" data-type="cam"><div class="thumb">{cam_embed(emb, img, t)}<a class="open" href="{u}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"></a></div><span class="kind">Camera · Live</span><h3><a href="{u}">{t}</a></h3><span class="meta">{src}</span></li>'
def row(rid, title, desc, cards):
    return f'''<section class="row" aria-labelledby="{rid}-h" data-row>
      <div class="wrap">
        <div class="sec-head"><div><h2 id="{rid}-h">{title}</h2><p>{desc}</p></div>
          <div class="scroll-nav" data-scroll-for="{rid}"><button type="button" data-dir="-1" aria-label="Scroll {title} left"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button type="button" data-dir="1" aria-label="Scroll {title} right"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></div>
        <ul class="scroller" id="{rid}" data-scroller tabindex="0" aria-label="{title}, scrollable">{''.join(cards)}</ul>
      </div>
    </section>'''

R, D, M, H = 'recording', 'report', 'map', 'hub'

def spark(points):
    # 12-point sparkline, de-emphasis hue with the current point in the accent
    w,h=200,36; mn,mx=min(points),max(points); rng=(mx-mn) or 1
    xs=[i*(w-8)/(len(points)-1)+4 for i in range(len(points))]
    ys=[h-4-(p-mn)/rng*(h-8) for p in points]
    d=' '.join(f'{"M" if i==0 else "L"}{x:.1f} {y:.1f}' for i,(x,y) in enumerate(zip(xs,ys)))
    return f'<svg class="spark" viewBox="0 0 {w} {h}" aria-hidden="true" preserveAspectRatio="none"><path d="{d}" fill="none" stroke="#5C9DA5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/><circle cx="{xs[-1]:.1f}" cy="{ys[-1]:.1f}" r="4" fill="#E3A538"/></svg>'

def tile(label, value, unit, delta_dir, delta_text, points, src):
    arrow={'up':'<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 10V2M2 6l4-4 4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>','down':'<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 2v8M2 6l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>','flat':'<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 6h8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'}[delta_dir]
    return f'<li class="tile-s vcard" data-type="ind"><span class="lbl">{label}</span><span class="val">{value}<small>{unit}</small></span><span class="delta">{arrow}{delta_text}</span>{spark(points)}<span class="src">{src}</span></li>'

VITALS = f"""
  <section class="vitals" aria-labelledby="vit-h" data-row>
    <div class="wrap">
      <div class="sec-head"><div><h2 id="vit-h">Regional Indicators</h2><p>Population, sea level, seagrass, heat, and jobs. Illustrative values for this prototype; final indicators and sources to be chosen with staff.</p></div><a href="vital-signs.html">All Indicators</a></div>
      <ul class="tiles">
        {tile('Regional population','3.9','M','up','+1.2% vs 2025',[3.42,3.47,3.51,3.56,3.60,3.65,3.70,3.74,3.78,3.82,3.86,3.90],'Sample: U.S. Census estimates')}
        {tile('Sea level trend, St. Petersburg','+3.0','mm/yr','up','Rising; +9 in since 1947',[2.3,2.4,2.4,2.5,2.6,2.6,2.7,2.8,2.8,2.9,2.9,3.0],'Sample: NOAA tide gauge')}
        {tile('Tampa Bay seagrass','30.1','K acres','down','−6% vs 2022 survey',[25.1,26.3,28.0,29.6,32.9,40.6,41.7,40.6,39.0,34.3,32.0,30.1],'Sample: SWFWMD mapping')}
        {tile('Days above 90°F, Tampa','118','days','up','+11 vs 30-year average',[92,97,101,99,104,108,106,112,115,111,116,118],'Sample: NWS Tampa Bay')}
        {tile('Regional jobs','1.9','M','up','+2.1% vs 2025',[1.52,1.55,1.58,1.62,1.57,1.64,1.70,1.75,1.79,1.83,1.86,1.90],'Sample: FloridaCommerce')}
      </ul>
    </div>
  </section>
"""
RIC = f'''
  <div class="wrap ric-head">
    <p class="crumbs"><a href="index.html">Home</a> <span class="sep" aria-hidden="true">›</span> <a href="information-center.html">Regional Information Center</a> <span class="sep" aria-hidden="true">›</span> Live Data</p>
    <h1 style="text-wrap:pretty;max-width:none">Live Data&nbsp;<span class="live" style="vertical-align:middle;font-size:.85rem;background:#E3A538;border-color:#E3A538;color:#15262C;margin-left:.25rem;white-space:nowrap">Live</span></h1>
    <p>Live data about the Tampa Bay region: indicators pulled from source APIs, cameras on the region's landmarks, weather, tides, traffic, the economy, and disaster recovery.</p>
    <ul class="chips" aria-label="Filter by type">
      <li><button type="button" aria-pressed="true" data-filter="all">All</button></li>
            <li><button type="button" aria-pressed="false" data-filter="ind">Regional Indicators</button></li>
      <li><button type="button" aria-pressed="false" data-filter="map">Live Data and Maps</button></li>
      <li><button type="button" aria-pressed="false" data-filter="cam">Cameras</button></li>
      <li><button type="button" aria-pressed="false" data-filter="hub">Live Hubs</button></li>
    </ul>
    <p class="fstatus" aria-live="polite"></p>
  </div>
  {VITALS}

  {row('cams','Live Cameras','Landmarks across the region, streamed by the cities, agencies, and partners that run the cameras.',[
    *[camcard(c) for c in CAMS[:7]],
    vcard('All Cameras','mangrove.jpg','Browse All Regional Cameras','Beaches, bridges, downtowns, rivers, the bay',None,'cam',False)])}

  {row('weather','Weather, Tides and Water','Current weather, tides, river levels, air quality, and red tide status.',[
    vcard('NOAA · Live','palms-wind.jpg','Tampa Bay Forecast and Alerts','Live radar, National Weather Service Tampa Bay',None,M,False,('img','https://radar.weather.gov/ridge/standard/KTBW_loop.gif')),
    vcard('NOAA · Live','seagrass.jpg','Tides and Water Levels, St. Petersburg','Last 24 hours, NOAA station 8726520',None,M,False,('tides','8726520')),
    vcard('NHC · Live','hurricane-sat.jpg','Tropical Outlook','National Hurricane Center, updated every 6 hours in season',None,M,False,('img','https://www.nhc.noaa.gov/xgtwo/two_atl_7d0.png')),
    vcard('SWFWMD · Live','river.jpg','River Levels and Rainfall','Southwest Florida Water Management District gauges',None,M,False),
    vcard('EPA · Live','heron.jpg','Air Quality Index','EPA AirNow, by county',None,M,False,('map','https://gispub.epa.gov/airnow/?xmin=-9300000&xmax=-8950000&ymin=3150000&ymax=3350000')),
    vcard('FWC · Live','tarpon.jpg','Red Tide Status','Florida Fish and Wildlife sampling map',None,M,False)])}

  {row('move','Traffic, Transit and Ports','Roads, transit, flights, and ships.',[
    vcard('FDOT · Live','hero-skyway.jpg','Traffic and Incidents','FL511 feed for I-4, I-75, and I-275',None,M,False),
    vcard('Live','skyline.jpg','Transit Vehicles in Motion','HART, PSTA, and MCAT GTFS-realtime',None,M,False),
    vcard('Live','datacenter.jpg','Tampa International Airport Flights','Arrivals, departures, delays',None,M,False),
    vcard('Live','pier.jpg','Port Tampa Bay Vessels','AIS ship positions',None,M,False)])}

  {row('econ','Economy and Growth, Live','Indicators that update as their sources publish, with the methodology behind each.',[
    vcard('Indicators','skyline.jpg','Regional GDP, Jobs and Income','BEA, BLS, and Census via API',None,M,False),
    vcard('State of the Region','cover-region.jpg','Peer Region Benchmarks','Tampa Bay Partnership methodology, 2026',None,M,False),
    vcard('Live','datacenter.jpg','Building Permits by County','Census Building Permits Survey',None,M,False),
    vcard('Live','cover-trails.jpg','Visitor Spending and Tourism','Visit Tampa Bay and county TDC feeds',None,M,False)])}

  {row('recover','Disaster Recovery, Live','How recovery money is moving after the 2024 season.',[
    vcard('OpenFEMA · Live','flooding.jpg','Public Assistance Obligations','By county and declaration',None,M,False),
    vcard('OpenFEMA · Live','standing-water.jpg','Individual Assistance Approved','Households and dollars',None,M,False),
    vcard('Live Hub','palms-wind.jpg','Hurricane Resource Hub','Shelters, evacuation zones, sandbags',None,H,False),
    vcard('Live Hub','pines.jpg','Disaster Recovery Hub','Grants, deadlines, contacts',None,H,False)])}

  <section class="req">
    <div class="wrap">
      <p>Plans, reports, and other documents are in <a href="documents.html">Plans, Documents and Reports</a> under Resources. Older recordings are available on request under Florida's public records law.</p>
      <a class="btn btn-sun" href="#">Request a Record</a>
    </div>
  </section>
'''

# ============================================================ GET INVOLVED
GI_CSS = r'''
  .intro{padding-top:3rem;padding-bottom:1rem}
  .intro p{font-size:1.15rem;max-width:44em;color:var(--ink-2)}
  .ways{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1.25rem}
  .way{position:relative;border-radius:var(--radius);overflow:hidden;background:var(--mist);display:flex;flex-direction:column}
  .way img{aspect-ratio:4/3;object-fit:cover;width:100%}
  .way .body{padding:1.1rem 1.2rem 1.3rem;display:flex;flex-direction:column;gap:.4rem}
  .way h3{font-size:1.15rem}
  .way h3 a{color:var(--night);text-decoration:none}
  .way h3 a::after{content:"";position:absolute;inset:0}
  .way p{margin:0;color:var(--ink-2);font-size:.97rem;line-height:1.5}
  .way:hover{background:#E3EDF0}
  .way:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .way:has(a:focus-visible){box-shadow:var(--focus)}
  @media (max-width:1000px){.ways{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.ways{grid-template-columns:1fr}}
  .aud-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1.5rem}
  .aud-card{background:var(--mist);border-radius:var(--radius);overflow:hidden}
  .aud-card img{width:100%;aspect-ratio:16/9;object-fit:cover}
  .aud-card .body{padding:1.25rem 1.35rem 1.1rem}
  @media (max-width:1200px){.aud-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
  .aud-card h3{font-size:1.35rem;font-weight:800;color:var(--night);padding-bottom:.25rem;border-bottom:3px solid var(--sun);display:inline-block;margin-bottom:.75rem;line-height:1.2}
  .aud-card ul{list-style:none;margin:0;padding:0}
  .aud-card li:last-child{border-bottom:0}
  .aud-card li{border-bottom:1px solid var(--line);padding-top:.6rem;padding-bottom:.6rem}
  .aud-card li a{line-height:1.4;display:flex;justify-content:space-between;align-items:center;gap:1rem;color:var(--ink);text-decoration:none;font-weight:500}
  .aud-card li a:hover{color:var(--teal);text-decoration:underline}
  .aud-card li svg{width:16px;height:16px;flex:none;color:var(--teal)}
  @media (max-width:700px){.aud-grid{grid-template-columns:1fr}}
  .serve{background:var(--night);color:#fff}
  .serve h2{color:#fff}
  .serve .wrap{display:grid;grid-template-columns:1.1fr 1fr;gap:3rem;align-items:center}
  .serve p{color:#D5E4E8}
  .serve img{border-radius:var(--radius);width:100%;aspect-ratio:4/3;object-fit:cover}
  .serve .cta{display:flex;gap:.75rem;flex-wrap:wrap;margin-top:1.25rem}
  @media (max-width:860px){.serve .wrap{grid-template-columns:1fr}}
  .sub{padding-top:3rem;padding-bottom:3rem}
  .sub .wrap{display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center}
  .sub form{display:flex;gap:.5rem;flex-wrap:wrap}
  .sub input{min-height:48px;min-width:260px;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:999px;font:inherit}
'''

def way(img, title, text, href='#'):
    return f'<li class="way"><img src="img/{img}" alt="" width="700" height="525"><div class="body"><h3><a href="{href}">{title}</a></h3><p>{text}</p></div></li>'

def aud(img, title, items):
    lis = ''.join(f'<li><a href="{h}">{t}{SVG_ARROW}</a></li>' for t,h in items)
    return f'<div class="aud-card"><img src="img/{img}" alt="" width="700" height="438" loading="lazy"><div class="body"><h3>{title}</h3><ul>{lis}</ul></div></div>'

GI = f'''
  <section class="page-hero" aria-labelledby="gi-h">
    <img src="img/summit.jpg" alt="" width="1000" height="667">
    <div class="wrap">
      <p class="crumbs"><a href="index.html">Home</a> <span class="sep" aria-hidden="true">›</span> <a href="about.html">About</a> <span class="sep" aria-hidden="true">›</span> Get Involved</p>
      <h1 id="gi-h">Get Involved</h1>
      <p>Council and committee meetings are open to the public. Attend, comment, join a committee, or work with the Council on a project.</p>
    </div>
  </section>

  <section class="band" aria-labelledby="ways-h" style="padding-top:3rem">
    <div class="wrap">
      <div class="sec-head"><h2 id="ways-h">Ways to Get Involved</h2></div>
      <div class="aud-grid">
        {aud('council.jpg','For Residents',[('Attend a Council meeting','attend.html'),('Speak during public comment','attend.html'),('Watch a meeting recording','videos.html'),('Get ready for hurricane season','hub-hurricane.html'),('Read Bay Soundings','newsletters.html'),('Take part in Stormwater Stewardship Month','program-environment.html')])}
        {aud('resiliency.jpg','For Local Governments',[('Request technical assistance','request-assistance.html'),('Join the Regional Resiliency Coalition','committee-coalition.html'),('Appoint representatives to Council committees','committee-council.html'),('Apply for stormwater education funding','committee-stormwater.html'),('Run a Project Phoenix hurricane exercise','project.html'),('Reserve the Council Chambers','meeting-space.html')])}
        {aud('summit.jpg','For Partners and Businesses',[('Sponsor the Regional Resiliency Summit','summit.html'),('Respond to a request for proposals','rfps.html'),('Join the Local Emergency Planning Committee','committee-lepc.html'),('Nominate a project for the Future of the Region Awards','awards.html'),('Partner on research or a pilot project','contact.html')])}
        {aud('plant-park.jpg','For Students and Educators',[('Apply for an internship or a job','careers.html'),('Use regional data for a class project','vital-signs.html'),('Explore the GeoHub and open data','program-data.html'),('Request a speaker for your classroom','contact.html')])}
      </div>
    </div>
  </section>

  <section class="band serve" aria-labelledby="serve-h">
    <div class="wrap">
      <div>
        <h2 id="serve-h">Serve on the Council</h2>
        <p style="margin-top:1rem">The Council's members are elected officials appointed by the member counties and cities, plus citizen members appointed by the Governor of Florida. Gubernatorial appointees serve three-year terms and represent the public at large.</p>
        <p>If you live in the region and want to serve, apply through the Governor's Office of Appointments. If you are an elected official, your county or city appoints its representatives.</p>
        <div class="cta"><a class="btn btn-sun" href="#">Apply for a Gubernatorial Appointment</a><a class="btn btn-ghost" href="leadership.html">Current Members</a></div>
      </div>
      <img src="img/council.jpg" alt="Council members standing together in the Council Chambers" width="900" height="594">
    </div>
  </section>

  <section class="sub" aria-labelledby="sub-h">
    <div class="wrap">
      <div><h2 id="sub-h">Email Updates</h2><p style="margin:.5rem 0 0;color:var(--ink-2)">Council news and meeting notices, about twice a month.</p></div>
      <form onsubmit="event.preventDefault()"><label class="visually-hidden" for="em">Email address</label><input id="em" type="email" autocomplete="email" placeholder="you@example.gov"><button class="btn btn-dark" type="submit">Subscribe</button></form>
    </div>
  </section>
'''

RIC_SCRIPT = r'''  <script src="https://cdnjs.cloudflare.com/ajax/libs/hls.js/1.5.17/hls.min.js"></script>
  <script>
  (function(){
    // Type filter: hides every section that does not match, says what is showing, and moves to it
    const chips=[...document.querySelectorAll('.chips button')], status=document.querySelector('.fstatus');
    chips.forEach(c=>c.addEventListener('click',()=>{
      chips.forEach(x=>x.setAttribute('aria-pressed',String(x===c)));
      const f=c.dataset.filter;
      document.querySelectorAll('.vcard').forEach(v=>{ v.hidden=!(f==='all'||v.dataset.type===f); });
      document.querySelectorAll('[data-row]').forEach(r=>{ r.dataset.empty=String(![...r.querySelectorAll('.vcard')].some(v=>!v.hidden)); r.hidden=r.dataset.empty==='true'; });
      const n=[...document.querySelectorAll('.vcard')].filter(v=>!v.hidden).length;
      if(!status) return;
      status.textContent=f==='all'?'':'Showing '+n+' '+c.textContent.trim()+' · ';
      if(f!=='all'){ const a=document.createElement('a'); a.href='#'; a.textContent='Show all'; a.addEventListener('click',e=>{e.preventDefault();chips[0].click();}); status.appendChild(a);
        const first=[...document.querySelectorAll('.stage,[data-row]')].find(x=>!x.hidden); if(first) first.scrollIntoView({behavior:'smooth',block:'start'}); }
    }));
    // Live previews: cameras, radar and outlook images, the AirNow map, and a NOAA tide chart. The Claude preview blocks these, so it keeps the stills.
    if(/claude|anthropic|usercontent/i.test(location.hostname)) return;
    function tides(ph){ const id=ph.dataset.src, host=ph.parentElement;
      const base='https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station='+id+'&datum=MLLW&time_zone=lst_ldt&units=english&format=json&application=TBRPC';
      Promise.all([fetch(base+'&product=water_level&range=24').then(r=>r.json()),fetch(base+'&product=predictions&interval=6&begin_date='+new Date(Date.now()-864e5).toISOString().slice(0,10).replace(/-/g,'')+'&range=48').then(r=>r.json())]).then(([o,pr])=>{
        const obs=(o.data||[]).map(d=>[Date.parse(d.t.replace(' ','T')),+d.v]).filter(d=>!isNaN(d[1])), pre=(pr.predictions||[]).map(d=>[Date.parse(d.t.replace(' ','T')),+d.v]);
        if(!obs.length) return; const t0=obs[0][0], t1=t0+36*36e5, vs=obs.concat(pre).filter(d=>d[0]>=t0&&d[0]<=t1).map(d=>d[1]), lo=Math.min(...vs)-.3, hi=Math.max(...vs)+.3;
        const X=t=>((t-t0)/(t1-t0)*700).toFixed(1), Y=v=>(400-(v-lo)/(hi-lo)*330-30).toFixed(1), path=a=>a.filter(d=>d[0]>=t0&&d[0]<=t1).map((d,i)=>(i?'L':'M')+X(d[0])+' '+Y(d[1])).join('');
        const last=obs[obs.length-1], tm=new Date(last[0]).toLocaleTimeString([], {hour:'numeric',minute:'2-digit'});
        host.insertAdjacentHTML('beforeend','<svg class="tchart" viewBox="0 0 700 400" role="img" aria-label="Water level '+last[1].toFixed(1)+' feet at '+tm+'"><rect width="700" height="400" fill="#0E2229"/><path d="'+path(pre)+'" fill="none" stroke="#5C9DA5" stroke-width="3" stroke-dasharray="8 8"/><path d="'+path(obs)+'" fill="none" stroke="#E3A538" stroke-width="5"/><circle cx="'+X(last[0])+'" cy="'+Y(last[1])+'" r="9" fill="#E3A538"/><text x="24" y="52" fill="#fff" font-size="40" font-weight="800" font-family="Public Sans,sans-serif">'+last[1].toFixed(1)+' ft</text><text x="24" y="86" fill="#A9CBD1" font-size="22" font-family="Public Sans,sans-serif">'+tm+' · observed (gold), predicted (dashed)</text></svg>');
      }).catch(()=>{}); }
    function mount(ph){ if(ph.dataset.done) return; ph.dataset.done='1'; const k=ph.dataset.kind, src=ph.dataset.src, t=ph.dataset.title; let el;
      if(k==='tides'){ tides(ph); return; }
      if(k==='img'){ const im=new Image(); im.alt=''; im.className='live-img'; im.onload=()=>ph.parentElement.appendChild(im); im.src=src+(src.includes('?')?'&':'?')+'t='+Math.floor(Date.now()/6e5); return; }
      if(k==='hls'){ el=document.createElement('video'); el.muted=true; el.playsInline=true; el.autoplay=true; el.loop=true; el.setAttribute('tabindex','-1'); const fail=()=>el.remove(); const tm=setTimeout(fail,10000); el.addEventListener('playing',()=>clearTimeout(tm),{once:true}); el.addEventListener('error',fail);
        if(el.canPlayType('application/vnd.apple.mpegurl')) el.src=src; else if(window.Hls&&Hls.isSupported()){ const h=new Hls({maxBufferLength:10}); h.on(Hls.Events.ERROR,(e,d)=>{ if(d.fatal){ h.destroy(); fail(); } }); h.loadSource(src); h.attachMedia(el); } else fail(); el.play().catch(()=>{}); }
      else { el=document.createElement('iframe'); el.src=src; el.title=t+(k==='map'?' map':' live camera'); el.allow='autoplay; encrypted-media'; el.setAttribute('tabindex','-1'); el.referrerPolicy='strict-origin-when-cross-origin'; el.loading='lazy'; if(k==='map') el.className='map'; }
      ph.replaceWith(el); }
    const io=new IntersectionObserver(es=>es.forEach(e=>{ if(e.isIntersecting){ mount(e.target); io.unobserve(e.target); } }),{rootMargin:'300px'});
    document.querySelectorAll('.thumb .embed, .stage .embed').forEach(ph=>io.observe(ph));
  })();
  </script>
'''

NOTE_B = 'Concept B prototype: 136 linked pages. Content comes from tbrpc.org and the 2025–2029 Initiatives Plan; items marked "to be confirmed" or "illustrative" need staff input.'
NOTE_RIC = 'Concept B, Live Data: the live-data part of the Regional Information Center, modeled on NASA+. Cameras and feeds shown are the intended sources; values are placeholders.'
NOTE_GI = 'Concept B, Get Involved page: modeled on nasa.gov/get-involved. Programs named are real; details such as term lengths should be checked before publishing.'

(OUT/'index.html').write_text(page('Concept B: Explore | TBRPC Homepage', NOTE_B, HOME_CSS, HOME))
RIC_SUB=[('Overview','information-center.html',False),('Live Data','live-data.html',False),('Indicators','vital-signs.html',False),('Cameras','webcams.html',False),('Census Data','information-center.html#census',False),('Maps and GIS','program-data-geohub.html',False),('Plans and Reports','documents.html',False),('DRI Records','dri.html',False),('Ask the RIC','information-center.html#ask',False)]
def ric_sub(cur): return [(t,h,t==cur) for t,h,_ in RIC_SUB]
(OUT/'live-data.html').write_text(page('Live Data | Regional Information Center | TBRPC Concept B', NOTE_RIC, RIC_CSS, RIC+RIC_SCRIPT, 'ric', ric_sub('Live Data')))
ABOUT_SUB = [('Who We Are','about.html'),('What Guides Us','guides.html'),('Staff Directory','staff.html'),('Careers','careers.html'),('Requests for Proposals','rfps.html'),('Get Involved','get-involved.html'),('Meeting Space','meeting-space.html'),('Brand Center','brand.html'),('Contact','contact.html')]
def about_sub(cur):
    return [(t,h,t==cur) for t,h in ABOUT_SUB]
GOV_SUB = [('Governance','governance.html'),('Leadership','leadership.html'),('Our Members','members.html'),('Membership Benefits','membership.html'),('Council Meetings','committee-council.html'),('Agendas & Materials','meeting-materials.html'),('How to Attend','attend.html'),('Budget','budget.html'),('Civil Rights','civil-rights.html')]
def gov_sub(cur):
    return [(t,h,t==cur) for t,h in GOV_SUB]
(OUT/'get-involved.html').write_text(page('Get Involved | TBRPC Concept B', NOTE_GI, GI_CSS, GI, '', about_sub('Get Involved')))

# ============================================================ NEWS AND EVENTS
CRUMB_SECTIONS={'About':'about.html','What We Do':'services.html','News and Events':'news.html','Resources':'tools.html','Live Data':'live-data.html','Regional Information Center':'information-center.html','Projects':'projects.html'}
def crumbs(*parts):
    parts=[(t,h if h or i==len(parts)-1 else CRUMB_SECTIONS.get(t)) for i,(t,h) in enumerate(parts)]
    inner=' <span class="sep" aria-hidden="true">›</span> '.join(f'<a href="{h}" style="color:var(--teal)">{t}</a>' if h else t for t,h in parts)
    return f'<p class="crumbs" style="color:var(--ink-2)">{inner}</p>'

NEWS_CSS = r"""
  .news-hero{position:relative;min-height:min(60vh,560px);display:flex;align-items:center;color:#fff;background:var(--night)}
  .news-hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .news-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,34,41,.75) 0%,rgba(14,34,41,.2) 60%)}
  .news-hero .wrap{position:relative;z-index:2;width:100%}
  .news-hero h1{font-size:clamp(2.6rem,6vw,4.6rem)}
  .lead{display:grid;grid-template-columns:1.4fr 1fr;gap:2.5rem;align-items:start}
  .lead-big{position:relative}
  .lead-big img{border-radius:var(--radius);aspect-ratio:16/9;object-fit:cover;width:100%;display:block}
  .lead-big .kind{display:block;margin-top:1.1rem}
  .lead-big h2{font-size:clamp(1.5rem,2.6vw,2.1rem);margin-top:1rem}
  .lead-big h2 a{color:var(--night);text-decoration:none}
  .lead-big h2 a::after{content:"";position:absolute;inset:0}
  .lead-big:hover h2 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .lead-big p{color:var(--ink-2);margin:.5rem 0 0}
  .kind.dark{color:var(--teal)}
  .side{list-style:none;margin:0;padding:0}
  .side li{display:grid;grid-template-columns:120px 1fr;gap:1rem;padding-top:1rem;padding-bottom:1rem;border-top:1px solid var(--line);position:relative}
  .side li:last-child{border-bottom:1px solid var(--line)}
  .side img{border-radius:6px;aspect-ratio:4/3;object-fit:cover;width:100%}
  .side h3{font-size:1rem;margin-top:.2rem}
  .side h3 a{color:var(--ink);text-decoration:none}
  .side h3 a::after{content:"";position:absolute;inset:0}
  .side li:hover h3 a{text-decoration:underline}
  .side .meta{display:block;font-size:.85rem;color:var(--ink-2);margin-top:.3rem}
  @media (max-width:860px){.lead{grid-template-columns:1fr}}
  .grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1.5rem}
  .grid li{position:relative}
  .grid img{border-radius:6px;aspect-ratio:16/10;object-fit:cover;width:100%}
  .grid h3{font-size:1.02rem;margin-top:.5rem;line-height:1.35}
  .grid h3 a{color:var(--ink);text-decoration:none}
  .grid h3 a::after{content:"";position:absolute;inset:0}
  .grid li:hover h3 a{text-decoration:underline}
  .grid .meta{display:block;font-size:.85rem;color:var(--ink-2);margin-top:.3rem}
  @media (max-width:1000px){.grid{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.grid{grid-template-columns:1fr}}
  .filters{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0 0 1.5rem;padding:0}
  .filters button{min-height:40px;padding:.3rem 1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .9rem var(--sans);cursor:pointer}
  .filters button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .events{background:var(--mist)}
  .evlist{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .ev{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:1.1rem 1.2rem;display:flex;gap:1rem;align-items:flex-start;position:relative}
  .tagnote{margin:.75rem 0 1rem;font-weight:600;color:var(--night)}
  .ev .d{flex:none;text-align:center;background:var(--night);color:#fff;border-radius:6px;padding:.5rem .7rem;min-width:64px;line-height:1.1}
  .ev .d b{display:block;font-size:1.5rem;font-weight:800}
  .ev .d span{font-size:.75rem;font-weight:700;letter-spacing:.04em}
  .ev h3{font-size:1.05rem}
  .ev h3 a{color:var(--ink);text-decoration:none}
  .ev h3 a::after{content:"";position:absolute;inset:0}
  .ev:hover h3 a{text-decoration:underline}
  .ev p{margin:.3rem 0 0;color:var(--ink-2);font-size:.92rem}
  @media (max-width:900px){.evlist{grid-template-columns:1fr}}
"""

def gi(img, kind, title, meta):
    return f'<li><img src="img/{img}" alt="" width="700" height="438"><span class="kind dark">{kind}</span><h3><a href="#">{title}</a></h3><span class="meta">{meta}</span></li>'

def ev(mon, day, title, where):
    bg,fg,img=ev_style(title)
    return f'<li class="ev"><div class="d" style="background:{bg};color:{fg}"><span>{mon}</span><b>{day}</b></div><div><h3><a href="#">{title}</a></h3><p>{where}</p></div></li>'

NEWS = f"""
  <section class="page-hero" aria-labelledby="news-h">
    <img src="img/pines.jpg" alt="" width="900" height="312">
    <div class="wrap">{crumbs(("Home","index.html"),("News and Events",None))}<h1 id="news-h">News and Events</h1><p>News releases, the events calendar, meeting recordings, and newsletters from the Council.</p></div>
  </section>

  <section class="band" aria-label="Top stories" style="padding-top:3rem">
    <div class="wrap lead">
      <article class="lead-big"><img src="img/img9079.jpg" alt="" width="700" height="462"><span class="kind dark">Award · November 23, 2026</span><h2><a href="#">TBRPC Honored With 2026 Impact Award From the National Association of Development Organizations</a></h2><p>The award recognizes the Council's Data Center Resource Hub, built with and for the region's local governments.</p></article>
      <ul class="side">
        <li><img src="img/summit.jpg" alt="" width="700" height="438"><div><span class="kind dark">Event</span><h3><a href="#">Registration Is Open for the 2027 Regional Resiliency Summit</a></h3><span class="meta">November 19, 2026</span></div></li>
        <li><img src="img/cover-trails.jpg" alt="" width="700" height="438"><div><span class="kind dark">Award</span><h3><a href="#">Award of Merit for the Economic Analysis of Multi-Use Trails in Hillsborough County</a></h3><span class="meta">November 19, 2026</span></div></li>
        <li><img src="img/council.jpg" alt="" width="700" height="438"><div><span class="kind dark">Newsletter</span><h3><a href="#">Council Newsletter, October 2026</a></h3><span class="meta">November 4, 2026</span></div></li>
        <li><img src="img/oaks.jpg" alt="" width="700" height="438"><div><span class="kind dark">Report</span><h3><a href="#">Tampa Bay's Regional Tree Canopy: Current Management and Opportunities for Growth</a></h3><span class="meta">October 12, 2026</span></div></li>
      </ul>
    </div>
  </section>

  <section class="band" aria-labelledby="latest-h" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head"><h2 id="latest-h">Latest</h2></div>
      <ul class="filters" aria-label="Filter news by type">
        <li><button type="button" aria-pressed="true">All</button></li><li><button type="button" aria-pressed="false">Press Releases</button></li><li><button type="button" aria-pressed="false">Projects</button></li><li><button type="button" aria-pressed="false">Awards</button></li><li><button type="button" aria-pressed="false">Newsletters</button></li><li><button type="button" aria-pressed="false">Resiliency</button></li><li><button type="button" aria-pressed="false">Emergency Preparedness</button></li><li><button type="button" aria-pressed="false">Economic Development</button></li>
      </ul>
      <ul class="grid">
        {gi('cover-trails.jpg','Project','Economic Analysis of Multi-Use Trails in Hillsborough County','October 19, 2026')}
        {gi('hurricane-sat.jpg','Press Release','TBRPC Releases a Debrief on the Dengue Fever Outbreak','October 12, 2026')}
        {gi('cover-hub.jpg','Project','Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps','September 29, 2026')}
        {gi('clearwater.jpg','Project','Visualizing Downtown Clearwater: 3D Flythrough and Augmented Reality','September 29, 2026')}
        {gi('cover-roadmap.jpg','Project','Resilience Roadmap','September 14, 2026')}
        {gi('flooding.jpg','Resource','Hurricane Preparedness Resources','September 3, 2026')}
        {gi('datacenter.jpg','Press Release','TBRPC Launches New Data Center Hub to Support Local Governments','August 6, 2026')}
        {gi('pier.jpg','Project','Port Richey Waterfront Parks: Workshop Findings and Conceptual Planning','April 9, 2026')}
      </ul>
      <p style="margin-top:1.5rem"><a class="btn btn-outline" href="#">Load More News</a></p>
    </div>
  </section>

  <section class="band events" aria-labelledby="ev-h">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="ev-h">Upcoming Events and Meetings</h2><p>Public meetings, workshops, and annual events.</p></div><a href="#">Full Calendar</a></div>
      <ul class="evlist">
        {ev('Dec','3','Tampa Bay Coastal Master Plan Joint Workgroup','Thursday, 1:00 p.m. · Online (Zoom)')}
        {ev('Dec','10','Agency on Bay and Coastal Management','Thursday, 9:00 a.m. · Council Chambers and Online (Zoom)')}
        {ev('Dec','14','Council Meeting','Monday, December 14, 10:00 a.m. · Council Chambers and Online (Zoom)')}
        {ev('Dec','15','LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance','Tuesday · Virtual Workshop')}
        {ev('Jan','12','Future of the Region Awards: Nominations Open','Submit Through February 27')}
        {ev('Mar','18','2027 Regional Resiliency Summit','Two days · Registration open')}
      </ul>
    </div>
  </section>
"""

# ============================================================ PLANNING TOOLS
TOOLS_CSS = r"""
  .tools-head{padding-top:3.5rem;padding-bottom:2rem;display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
  .tools-head h1{font-size:clamp(3rem,7vw,5.5rem);color:var(--night);line-height:1}
  .spot{border-top:1px solid var(--line);padding-top:1rem}
  .spot .kind{color:var(--teal)}
  .spot-body{display:grid;grid-template-columns:1fr 110px;gap:1.5rem;align-items:center;margin-top:.5rem}
  .spot img{width:110px;height:110px;border-radius:50%;object-fit:cover}
  .spot p{margin:0;font-size:1.05rem}
  .spot .scroll-nav{margin-top:1rem;color:var(--night)}
  @media (max-width:860px){.tools-head{grid-template-columns:1fr}}
  .showcase{position:relative;border-radius:12px;overflow:hidden;min-height:520px;display:flex;align-items:flex-end;color:#fff;background:var(--night)}
  .showcase img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .showcase::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,0) 15%,rgba(14,34,41,.72) 50%,rgba(14,34,41,.94) 100%)}
  .showcase .t{position:relative;z-index:2;padding:2rem;max-width:640px}
  .showcase h2{color:#fff;margin-top:.4rem}
  .showcase p{color:#D5E4E8;margin:.6rem 0 1rem}
  .tgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem}
  .tcard{position:relative}
  .tcard .thumb{position:relative;border-radius:8px;overflow:hidden;aspect-ratio:16/10;background:var(--night)}
  .tcard img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
  .tcard:hover img{transform:scale(1.04)}
  .tcard .badge{position:absolute;left:.6rem;top:.6rem;background:rgba(255,255,255,.92);color:var(--night);font-size:.75rem;font-weight:800;padding:.2rem .5rem;border-radius:3px;letter-spacing:.03em;display:inline-flex;align-items:center;line-height:1;padding:.38rem .55rem .32rem;box-shadow:0 1px 2px rgba(14,34,41,.28),0 3px 10px rgba(14,34,41,.22)}
  .tcard h3{font-size:1.1rem;margin-top:.7rem}
  .tcard h3 a{color:var(--ink);text-decoration:none}
  .tcard h3 a::after{content:"";position:absolute;inset:0}
  .tcard:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .tcard p{margin:.3rem 0 0;color:var(--ink-2);font-size:.95rem}
  @media (max-width:900px){.tgrid{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.tgrid{grid-template-columns:1fr}}
  .types{background:var(--night);color:#fff}
  .types h2{color:#fff}
  .types ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
  .types a{display:block;padding:1.25rem;border:1px solid rgba(255,255,255,.2);border-radius:8px;color:#fff;text-decoration:none;min-height:130px}
  .types a:hover{border-color:var(--sun)}
  .types strong{display:block;font-size:1.15rem;font-weight:800;margin-bottom:.35rem;line-height:1.25}
  .types span{color:#C9D9DE;font-size:.95rem}
  @media (max-width:860px){.types ul{grid-template-columns:1fr}}
"""

def tcard(img, badge, title, text):
    return f'<li class="tcard"><div class="thumb"><img src="img/{img}" alt="" width="700" height="438"><span class="badge">{badge}</span></div><h3><a href="#">{title}</a></h3><p>{text}</p></li>'

TOOLS = f"""
  <div class="wrap ph2">{crumbs(("Home","index.html"),("Resources",None))}<h1>Resources</h1><p>Plans, maps, apps, videos, and photos the Council publishes for the region.</p></div>
  <div class="wrap">
    <article class="showcase">
      <img src="img/phoenix.jpg" alt="" width="700" height="462">
      <div class="t"><span class="kind">Hurricane Simulation</span><h2>Project Phoenix 2.0</h2><p>A simulated Category 4 landfall on Tampa Bay, built from real storm data, used by local governments to rehearse evacuation, shelter, and recovery decisions before the season starts.</p><a class="btn btn-sun" href="#">Explore the Simulation</a></div>
    </article>
  </div>

  <section class="band" aria-labelledby="maps-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="maps-h">Maps and Apps</h2><a href="#">All Maps and Apps</a></div>
      <ul class="tgrid">
        {tcard('map.jpg','GIS','Regional GeoHub','Authoritative layers for all six counties: land use, hazards, infrastructure, environment.')}
        {tcard('cover-roadmap.jpg','Map','Resilience Roadmap','Adaptation projects across the region, filterable by county, hazard, and status.')}
        {tcard('cover-ready.jpg','Map','Resilient Ready Tampa Bay','Flood and heat exposure by neighborhood, with the actions that reduce it.')}
      </ul>
    </div>
  </section>

  <section class="band" aria-labelledby="ar-h" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head"><h2 id="ar-h">3D and Augmented Reality</h2><a href="#">All 3D Projects</a></div>
      <ul class="tgrid">
        {tcard('clearwater.jpg','3D · AR','Visualizing Downtown Clearwater','Flythrough and on-site augmented reality for the downtown redevelopment plan.')}
        {tcard('pier.jpg','3D','Port Richey Waterfront Parks','Conceptual designs from the 2026 workshop, modeled in three dimensions.')}
        {tcard('skyline.jpg','3D','Sea Level Rise Street View','Projected water levels rendered on real Tampa streets for 2040, 2070, and 2100.')}
      </ul>
    </div>
  </section>

  <section class="band" aria-labelledby="story-h" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head"><h2 id="story-h">StoryMaps and Dashboards</h2><a href="#">All StoryMaps</a></div>
      <ul class="tgrid">
        {tcard('cover-hub.jpg','StoryMap','Southwest Florida Resiliency Hub','StoryMaps and open data for the Southwest Florida Regional Planning Council.')}
        {tcard('oaks.jpg','StoryMap','The Regional Tree Canopy','Where tree canopy is growing or thinning, and the effect on heat.')}
        {tcard('datacenter.jpg','Dashboard','Data Center Tracker','Proposed and permitted data centers, their power and water demand, by county.')}
      </ul>
    </div>
  </section>

  <section class="band types" aria-labelledby="types-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="types-h">Browse by Type</h2></div>
      <ul>
        <li><a href="#"><strong>Maps and Apps</strong><span>Interactive GIS maps and web applications.</span></a></li>
        <li><a href="#"><strong>3D and Augmented Reality</strong><span>Flythroughs, models, and on-site AR.</span></a></li>
        <li><a href="#"><strong>StoryMaps</strong><span>Narrative reports built from maps and media.</span></a></li>
        <li><a href="#"><strong>Dashboards and Data</strong><span>Live indicators and downloadable datasets.</span></a></li>
        <li><a href="documents.html"><strong>Plans, Documents and Reports</strong><span>Adopted plans, studies, and reports, searchable.</span></a></li>
        <li><a href="media.html"><strong>Photo Library</strong><span>Regional photography free for member governments to use.</span></a></li>
      </ul>
    </div>
  </section>
"""

NOTE_NEWS = 'Concept B, News and Events page: the nasa.gov/news pattern with a section sub-navigation under the header. Stories are from the live site; filters are illustrative.'
NOTE_TOOLS = 'Concept B, Resources: a planning-flavored take on nasa.gov/multimedia. Some projects shown are illustrative, not yet published.'
NEWS_SUB = [('News Releases','news.html',True),('Recently Published','recent.html',False),('In the News','in-the-news.html',False),('Council Newsletter','newsletters.html',False),('Events Calendar','events.html',False),('Meeting Recordings','videos.html',False),('Resiliency Summit','summit.html',False),('Future of the Region Awards','awards.html',False),('Media Resources','media.html',False),('Subscribe','subscribe.html',False)]
TOOLS_SUB = [('Plans, Documents and Reports','documents.html',False),('Maps and Apps','tools.html',True),('3D and Augmented Reality','tools.html#ar-h',False),('StoryMaps and Dashboards','tools.html#story-h',False),('Videos','videos.html',False),('Photo Library','media.html',False),('Newsletters','newsletters.html',False)]
(OUT/'news.html').write_text(page('News and Events | TBRPC Concept B', NOTE_NEWS, NEWS_CSS, NEWS, 'news', NEWS_SUB))
(OUT/'tools.html').write_text(page('Resources | TBRPC Concept B', NOTE_TOOLS, TOOLS_CSS, TOOLS, 'tools', TOOLS_SUB))
print('built news + tools')

# ============================================================ PROJECTS
PROJ_CSS = r"""
  .ph{padding-top:3.5rem;padding-bottom:1.5rem}
  .ph h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .ph p{color:var(--ink-2);max-width:44em;font-size:1.1rem;margin:.75rem 0 1.5rem}
  .toolbar{display:grid;grid-template-columns:1.6fr repeat(3,1fr);gap:.75rem;margin-bottom:1.5rem}
  .toolbar label{display:block;font-size:.85rem;font-weight:700;color:var(--ink-2);margin-bottom:.3rem}
  .toolbar input,.toolbar select{width:100%;min-height:48px;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff;color:var(--ink)}
  .toolbar input:focus,.toolbar select:focus{outline:none;box-shadow:var(--focus)}
  @media (max-width:900px){.toolbar{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.toolbar{grid-template-columns:1fr}}
  .status-tabs{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0 0 1.5rem;padding:0}
  .status-tabs button{min-height:44px;padding:.4rem 1.1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .95rem var(--sans);cursor:pointer}
  .status-tabs button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .count{color:var(--ink-2);margin:0 0 1rem;font-size:.95rem}
  .pgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem}
  .pcard{position:relative;border:1px solid var(--line);border-radius:8px;overflow:hidden;display:flex;flex-direction:column;background:#fff}
  .pcard[hidden]{display:none}
  .pcard .thumb{position:relative;aspect-ratio:16/9;background:var(--night)}
  .pcard img{width:100%;height:100%;object-fit:cover}
  .pcard .st{position:absolute;left:.6rem;top:.6rem;font-size:.72rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;padding:.2rem .5rem;border-radius:3px;background:#fff;color:var(--night);display:inline-flex;align-items:center;line-height:1;padding:.38rem .55rem .32rem;box-shadow:0 1px 2px rgba(14,34,41,.28),0 3px 10px rgba(14,34,41,.22)}
  .pcard .st.active{background:var(--sun);color:var(--ink)}
  .pcard .body{padding:1rem 1.1rem 1.2rem;display:flex;flex-direction:column;gap:.3rem;flex:1}
  .pcard .kind{color:var(--teal)}
  .pcard h3{font-size:1.08rem}
  .pcard h3 a{color:var(--ink);text-decoration:none}
  .pcard h3 a::after{content:"";position:absolute;inset:0}
  .pcard:hover{border-color:var(--teal)}
  .pcard:hover h3 a{text-decoration:underline}
  .pcard .where{color:var(--ink-2);font-size:.9rem;margin-top:auto;padding-top:.5rem}
  @media (max-width:900px){.pgrid{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.pgrid{grid-template-columns:1fr}}
  .empty{display:none;padding:2rem;border:1px dashed var(--line);border-radius:8px;color:var(--ink-2)}
  .pgrid:has(.pcard:not([hidden])) + .empty{display:none}
  .pgrid:not(:has(.pcard:not([hidden]))) + .empty{display:block}
"""

PROJECTS_DATA = [
 ('cover-trails.jpg','completed','Economic Development','Hillsborough','2026','Economic Analysis of Multi-Use Trails in Hillsborough County','Technical assistance for the Hillsborough Transportation Planning Organization.'),
 ('cover-hub.jpg','completed','Data & Technology','Regional','2026','Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps','StoryMaps and open data for the Southwest Florida Regional Planning Council.'),
 ('clearwater.jpg','completed','Data & Technology','Pinellas','2026','Visualizing Downtown Clearwater: 3D Flythrough and Augmented Reality','Downtown redevelopment plan at full scale, on site.'),
 ('cover-roadmap.jpg','active','Resiliency Planning','Regional','2026','Resilience Roadmap','Adaptation projects across the region, mapped and tracked.'),
 ('datacenter.jpg','active','Economic Development','Regional','2026','Data Center Resource Hub','Guidance for local governments weighing data center proposals.'),
 ('safety-harbor.jpg','completed','Resiliency Planning','Hernando','2025','2025 Hernando County Vulnerability Assessment','Flood exposure of critical assets under current and future conditions.'),
 ('pier.jpg','completed','Resiliency Planning','Citrus','2025','2025 Citrus County Vulnerability Assessment','Statewide Resilient Florida standard, applied county-wide.'),
 ('river.jpg','completed','Data & Technology','Pasco','2026','Port Richey Waterfront Parks: Workshop Findings and Conceptual Planning','Community workshop, concepts, and 3D models for two waterfront parks.'),
 ('seagrass.jpg','active','Environmental Planning','Regional','2026','Tampa Bay Coastal Master Plan','A shared plan for the bay’s shoreline, developed with a joint workgroup.'),
 ('oaks.jpg','completed','Environmental Planning','Regional','2026','Tampa Bay Regional Tree Canopy Study','Current management practices and opportunities for growth.'),
 ('phoenix.jpg','active','Emergency Management','Regional','2026','Project Phoenix 2.0 Hurricane Simulation','A simulated Category 4 landfall used to rehearse decisions.'),
 ('heron.jpg','completed','Environmental Planning','Regional','2025','Clean Air Tampa Bay Climate Action Plan','Regional greenhouse gas inventory and action planning.'),
 ('cover-coast.jpg','completed','Economic Development','Regional','2017','Coast to Coast Trail Economic Impact','Spending and jobs supported by the cross-state trail.'),
 ('hurricane-sat.jpg','completed','Emergency Management','Regional','2025','Debby, Helene, Milton Post-Hurricanes Session','Lessons from the 2024 season, captured with local emergency managers.'),
 ('skyline.jpg','upcoming','Resiliency Planning','Hillsborough','2027','Sea Level Rise Street View','Projected water levels rendered on real streets for 2040, 2070, and 2100.'),
 ('map.jpg','active','Data & Technology','Regional','2026','Regional GeoHub Refresh','Updated authoritative layers for all six counties.'),
]

def pcard(img, status, program, county, year, title, blurb):
    lab={'active':'Active','completed':'Completed','upcoming':'Upcoming'}[status]
    return f'<li class="pcard" data-status="{status}" data-program="{program}" data-county="{county}" data-year="{year}"><div class="thumb"><img src="img/{img}" alt="" width="700" height="438" loading="lazy"><span class="st {status}">{lab}</span></div><div class="body"><span class="kind">{program} · {year}</span><h3><a href="#">{title}</a></h3><p style="margin:0;color:var(--ink-2);font-size:.95rem">{blurb}</p><span class="where">{county if county!="Regional" else "Region-wide"}</span></div></li>'

PROJECTS = f"""
  <div class="wrap ph">
    <p class="crumbs" style="color:var(--ink-2)"><a href="index.html" style="color:var(--teal)">Home</a> <span class="sep" aria-hidden="true">›</span> Projects</p>
    <h1>Projects</h1>
    <p>Council projects, studies, and plans for member governments. Search by name or filter by status, program, and county.</p>
    <ul class="status-tabs" aria-label="Filter by status">
      <li><button type="button" aria-pressed="true" data-status="all">All Projects</button></li>
      <li><button type="button" aria-pressed="false" data-status="active">Active</button></li>
      <li><button type="button" aria-pressed="false" data-status="completed">Completed</button></li>
      <li><button type="button" aria-pressed="false" data-status="upcoming">Upcoming</button></li>
    </ul>
    <div class="toolbar">
      <div><label for="ps">Search projects</label><input id="ps" type="search" placeholder="Trails, vulnerability, Clearwater…"></div>
      <div><label for="pp">Program</label><select id="pp"><option value="">All programs</option><option>Resiliency Planning</option><option>Emergency Management</option><option>Environmental Planning</option><option>Economic Development</option><option>Data &amp; Technology</option></select></div>
      <div><label for="pc">County</label><select id="pc"><option value="">All counties</option><option>Regional</option><option>Citrus</option><option>Hernando</option><option>Hillsborough</option><option>Manatee</option><option>Pasco</option><option>Pinellas</option></select></div>
      <div><label for="py">Year</label><select id="py"><option value="">All years</option>{"".join(f"<option>{y}</option>" for y in sorted({d[4] for d in PROJECTS_DATA}, reverse=True))}</select></div>
    </div>
    <p class="count" aria-live="polite"><span id="pcount">{len(PROJECTS_DATA)}</span> projects</p>
    <ul class="pgrid" id="pgrid">{''.join(pcard(*d) for d in PROJECTS_DATA)}</ul>
    <div class="empty">No projects match those filters. Clear a filter or try a different search.</div>
  </div>
  <section class="band" aria-label="Request help" style="padding-top:3rem">
    <div class="wrap" style="display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center;border-top:1px solid var(--line);padding-top:2.5rem">
      <p style="margin:0;max-width:46em;color:var(--ink-2)">Member governments can contract directly with the Council for planning support without a procurement process.</p>
      <a class="btn btn-dark" href="request-assistance.html">Request Technical Assistance</a>
    </div>
  </section>
"""
PROJ_SCRIPT = r"""<script>
  const cards=[...document.querySelectorAll('.pcard')], q=document.getElementById('ps'), sp=document.getElementById('pp'), scn=document.getElementById('pc'), sy=document.getElementById('py'), tabs2=[...document.querySelectorAll('.status-tabs button')];
  let status='all';
  function apply(){
    const t=q.value.trim().toLowerCase(); let n=0;
    cards.forEach(c=>{ const ok=(status==='all'||c.dataset.status===status)&&(!sp.value||c.dataset.program===sp.value)&&(!scn.value||c.dataset.county===scn.value)&&(!sy.value||c.dataset.year===sy.value)&&(!t||c.textContent.toLowerCase().includes(t)); c.hidden=!ok; if(ok) n++; });
    document.getElementById('pcount').textContent=n;
  }
  tabs2.forEach(b=>b.addEventListener('click',()=>{ tabs2.forEach(x=>x.setAttribute('aria-pressed',String(x===b))); status=b.dataset.status; apply(); }));
  [q,sp,scn,sy].forEach(el=>el.addEventListener('input',apply));
</script>"""

# ============================================================ EVENTS
EV_CSS = r"""
  .eh{padding-top:3.5rem;padding-bottom:1rem}
  .eh h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .eh p{color:var(--ink-2);max-width:44em;font-size:1.1rem;margin:.75rem 0 1.25rem}
  .ev-tabs{display:flex;gap:0;list-style:none;margin:0 0 1.5rem;padding:0;border-bottom:2px solid var(--line)}
  .ev-tabs button{background:none;border:0;border-bottom:3px solid transparent;margin-bottom:-2px;padding:.8rem 1.1rem;font:700 1.05rem var(--sans);color:var(--ink-2);cursor:pointer}
  .ev-tabs button[aria-selected="true"]{color:var(--night);border-bottom-color:var(--sun)}
  .ev-filters{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0 0 1.5rem;padding:0}
  .ev-filters button{min-height:40px;padding:.3rem 1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .9rem var(--sans);cursor:pointer}
  .ev-filters button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .month{font-size:1.1rem;font-weight:800;color:var(--night);margin:2rem 0 .5rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)}
  .evrow{display:grid;grid-template-columns:90px 1fr auto 180px;gap:1.5rem;align-items:center;padding-top:1.1rem;padding-bottom:1.1rem;border-bottom:1px solid var(--line);position:relative}
  .evrow[hidden]{display:none}
  .evrow .ethumb{aspect-ratio:16/9;border-radius:6px;overflow:hidden;background:var(--night)}
  .evrow .ethumb img{width:100%;height:100%;object-fit:cover}
  @media (max-width:900px){.evrow{grid-template-columns:70px 1fr}.evrow .ethumb{display:none}}
  .evrow .d{text-align:center;background:var(--night);color:#fff;border-radius:6px;padding:.5rem .4rem;line-height:1.1}
  .evrow .d b{display:block;font-size:1.6rem;font-weight:800}
  .evrow .d span{font-size:.75rem;font-weight:700;letter-spacing:.04em}
  .evrow .d.past{background:var(--mist);color:var(--night)}
  .evrow h3{font-size:1.15rem}
  .evrow h3 a{color:var(--ink);text-decoration:none}
  .evrow h3 a::after{content:"";position:absolute;inset:0}
  .evrow:hover h3 a{text-decoration:underline}
  .evrow .meta{color:var(--ink-2);font-size:.95rem;margin:.25rem 0 0}
  .evrow .type{display:inline-block;font-size:.78rem;font-weight:700;color:var(--teal);background:var(--mist);padding:.1rem .5rem;border-radius:3px;margin-bottom:.35rem}
  .evrow .acts{display:flex;gap:.5rem;flex-wrap:wrap;justify-content:flex-end;position:relative;z-index:2}
  .evrow .acts a{font-size:.9rem;font-weight:600;color:var(--teal);text-decoration:none;border:1.5px solid var(--line);border-radius:999px;padding:.35rem .8rem}
  .evrow .acts a:hover{border-color:var(--teal)}
  .evsec[hidden]{display:none}
  @media (max-width:900px){.evrow .acts{grid-column:2;justify-content:flex-start}}
  .annual{background:var(--night);color:#fff}
  .annual h2{color:#fff}
  .annual .two{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem}
  .annual article{position:relative;border-radius:8px;overflow:hidden;min-height:300px;display:flex;align-items:flex-end;background:var(--night-2)}
  .annual img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .annual article::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,0) 30%,rgba(14,34,41,.92) 100%)}
  .annual .t{position:relative;z-index:2;padding:1.5rem}
  .annual h3{font-size:1.5rem;font-weight:800}
  .annual h3 a{color:#fff;text-decoration:none}
  .annual h3 a::after{content:"";position:absolute;inset:0}
  .annual p{color:#D5E4E8;margin:.4rem 0 0}
  @media (max-width:760px){.annual .two{grid-template-columns:1fr}}
"""

def evrow(mon, day, typ, title, meta, acts, past=False):
    a=''.join(f'<a href="{h}">{t}</a>' for t,h in acts)
    bg,fg,img=ev_style(title,typ)
    st=f'style="background:{bg};color:{fg}"'
    return f'<li class="evrow" data-type="{typ}" data-tags="{' '.join(ev_tags(title))}"><div class="d" {st}><span>{mon}</span><b>{day}</b></div><div><span class="type" style="background:{bg}22;color:var(--night)">{typ}</span><h3><a href="event.html">{title}</a></h3><p class="meta">{meta}</p></div><div class="acts">{a}</div><div class="ethumb"><img src="img/{img}" alt="" width="700" height="438" loading="lazy"></div></li>'

EVENTS = f"""
  <div class="wrap eh">
    <p class="crumbs" style="color:var(--ink-2)"><a href="index.html" style="color:var(--teal)">Home</a> <span class="sep" aria-hidden="true">›</span> <a href="news.html" style="color:var(--teal)">News and Events</a> <span class="sep" aria-hidden="true">›</span> Events</p>
    <h1>Events and Meetings</h1>
    <p>Public meetings of the Council and its committees, workshops, and annual events. Recordings and materials are posted for past events.</p>
    <ul class="ev-tabs" role="tablist" aria-label="Upcoming or past">
      <li role="presentation"><button type="button" role="tab" aria-selected="true" data-sec="upcoming">Upcoming</button></li>
      <li role="presentation"><button type="button" role="tab" aria-selected="false" data-sec="past">Past</button></li>
    </ul>
    <ul class="ev-filters" aria-label="Filter by type">
      <li><button type="button" aria-pressed="true" data-type="all">All</button></li><li><button type="button" aria-pressed="false" data-type="Council Meeting">Council Meetings</button></li><li><button type="button" aria-pressed="false" data-type="Committee">Committees</button></li><li><button type="button" aria-pressed="false" data-type="Work Group">Work Groups</button></li><li><button type="button" aria-pressed="false" data-type="Workshop">Workshops</button></li><li><button type="button" aria-pressed="false" data-type="Summit">Summit</button></li><li><button type="button" aria-pressed="false" data-type="Awards">Awards</button></li>
    </ul>
    <div class="evsec" id="sec-upcoming">
      <h2 class="month">December 2026</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Dec','3','Work Group','Tampa Bay Coastal Master Plan Joint Workgroup','Thursday, December 3, 1:00 to 3:00 p.m. · Online (Zoom)',[('Join Online','#'),('Agenda','#')])}
        {evrow('Dec','10','Committee','Agency on Bay and Coastal Management','Thursday, December 10, 9:00 a.m. to noon · Council Chambers and Online (Zoom)',[('Agenda and Materials','#'),('Join Online','#')])}
        {evrow('Dec','10','Committee','Nominating Committee','Thursday, December 10, 3:00 to 3:30 p.m. · Online (Zoom)',[('Agenda','#')])}
        {evrow('Dec','14','Committee','Executive Budget Committee','Monday, December 14, 9:00 a.m. · Council Chambers and Online (Zoom)',[('Agenda','#')])}
        {evrow('Dec','14','Council Meeting','Council Meeting','Monday, December 14, 10:00 a.m. · Council Chambers and Online (Zoom) · Public comment at the start',[('Agenda and Materials','#'),('Join Online','#')])}
        {evrow('Dec','15','Workshop','LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance','Tuesday, December 15, 10:00 a.m. to noon · Virtual Workshop for Facilities (Zoom)',[('Register','#')])}
      </ul>
      <h2 class="month">January 2027</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Jan','12','Awards','Future of the Region Awards: Nominations Open','Submit Through February 27',[('Nominate','#')])}
        {evrow('Jan','21','Committee','Tampa Bay Local Emergency Planning Committee','Thursday, January 21, 10:00 a.m. · Council Chambers and Online (Zoom)',[('Agenda','#')])}
      </ul>
      <h2 class="month">February 2027</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Feb','8','Council Meeting','Council Meeting','Monday, February 8, 10:00 a.m. · Council Chambers and Online (Zoom)',[('Agenda posts Feb 1','#')])}
      </ul>
      <h2 class="month">March 2027</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Mar','18','Summit','2027 Regional Resiliency Leadership Summit','Two days · Tampa · Registration open',[('Register','#'),('Call for Speakers','#')])}
      </ul>
    </div>
    <div class="evsec" id="sec-past" hidden>
      <h2 class="month">November 2026</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Nov','18','Committee','Tampa Bay Local Emergency Planning Committee','Thursday · Council Chambers and Online (Zoom)',[('Recording','recording.html'),('Materials','#')],True)}
        {evrow('Nov','18','Work Group','Resilient Infrastructure and Stormwater Work Group','Wednesday · Online (Zoom)',[('Recording','recording.html'),('Materials','#')],True)}
        {evrow('Nov','12','Committee','Agency on Bay and Coastal Management','Thursday · Council Chambers and Online (Zoom)',[('Recording','recording.html'),('Materials','#')],True)}
      </ul>
      <h2 class="month">October 2026</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Oct','27','Committee','Stormwater Education and Training Committee','Tuesday · Online (Zoom)',[('Recording','recording.html'),('Materials','#')],True)}
        {evrow('Oct','15','Committee','Regional Resiliency Coalition Quarterly Meeting','Thursday · Council Chambers and Online (Zoom)',[('Recording','recording.html'),('Materials','#')],True)}
        {evrow('Oct','12','Council Meeting','Council Meeting','Monday · Council Chambers and Online (Zoom)',[('Recording','recording.html'),('Minutes','#'),('Materials','#')],True)}
      </ul>
      <h2 class="month">Earlier in 2026</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Jun','5','Awards','32nd Future of the Region Awards','Luncheon · Tampa',[('Winners','#'),('Photos','#')],True)}
        {evrow('Apr','8','Workshop','Project Phoenix 2.0 Hurricane Simulation Exercise','Regional Exercise for Emergency Managers',[('Recording','recording.html'),('Report','#')],True)}
        {evrow('Mar','19','Summit','2026 Regional Resiliency Leadership Summit','Two Days · St. Petersburg',[('Session Recordings','videos.html'),('Presentations','#'),('Photos','#')],True)}
      </ul>
    </div>
  </div>
  <section class="band annual" aria-labelledby="annual-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="annual-h">Annual Events</h2></div>
      <div class="two">
        <article><img src="img/summit.jpg" alt="" width="1000" height="667"><div class="t"><h3><a href="#">Regional Resiliency Leadership Summit</a></h3><p>A two-day summit every spring on Tampa Bay's response to flooding, heat, and storms. Past summits, recordings, and presentations.</p></div></article>
        <article><img src="img/summit-collage.jpg" alt="" width="700" height="438"><div class="t"><h3><a href="#">Future of the Region Awards</a></h3><p>Every June since 1993. Nominations, past winners, and the awards luncheon.</p></div></article>
      </div>
    </div>
  </section>
"""
EV_SCRIPT = r"""<script>
  // ?tag=<section> from the Explore menu: show only that section's meetings
  (function(){ const tag=new URLSearchParams(location.search).get('tag'); if(!tag) return;
    const names={council:'Governance',committees:'Committee',resiliency:'Resiliency Planning',emergency:'Emergency Management',environment:'Environmental Planning',economy:'Economic Development',data:'Data & Technology',about:'About'};
    document.querySelectorAll('.evrow').forEach(r=>{ if(!(r.dataset.tags||'').split(' ').includes(tag)) r.hidden=true; });
    const box=document.querySelector('.ev-filters'); if(box){ const p=document.createElement('p'); p.className='tagnote'; p.innerHTML='Showing '+(names[tag]||'tagged')+' meetings · <a href="events.html">Show all meetings</a>'; box.after(p); }
  })();
  const secTabs=[...document.querySelectorAll('.ev-tabs button')], secs={upcoming:document.getElementById('sec-upcoming'),past:document.getElementById('sec-past')};
  secTabs.forEach(b=>b.addEventListener('click',()=>{ secTabs.forEach(x=>x.setAttribute('aria-selected',String(x===b))); Object.entries(secs).forEach(([k,el])=>el.hidden=k!==b.dataset.sec); }));
  const tf=[...document.querySelectorAll('.ev-filters button')];
  tf.forEach(b=>b.addEventListener('click',()=>{ tf.forEach(x=>x.setAttribute('aria-pressed',String(x===b))); const t=b.dataset.type; document.querySelectorAll('.evrow').forEach(r=>r.hidden=!(t==='all'||r.dataset.type===t)); document.querySelectorAll('.month').forEach(m=>{ const list=m.nextElementSibling; m.hidden=![...list.children].some(r=>!r.hidden); }); }));
</script>"""

NOTE_PROJ = 'Concept B, Projects page: modeled on nasa.gov/missions. Filters and search work on the sample set; one upcoming project is illustrative.'
NOTE_EV = 'Concept B, Events page: modeled on nasa.gov/events with upcoming and past tabs. Dates are from the live calendar; some past-event details are placeholders.'
PROJ_SUB = [('Projects','projects.html',True),('Technical Assistance','request-assistance.html',False),('Reports and Plans','documents.html',False),('Maps and Apps','tools.html',False),('Request Help','request-assistance.html',False)]
EV_SUB = [(t,h,t=='Events Calendar') for t,h,_ in NEWS_SUB]
(OUT/'projects.html').write_text(page('Projects | TBRPC Concept B', NOTE_PROJ, PROJ_CSS, PROJECTS+PROJ_SCRIPT, '', PROJ_SUB))
(OUT/'events.html').write_text(page('Events and Meetings | TBRPC Concept B', NOTE_EV, EV_CSS, EVENTS+EV_SCRIPT, 'news', EV_SUB))
print('built projects + events')



# ============================================================ SHARED ABOUT SUBNAV
EXT = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3H3v10h10v-3M9 3h4v4M13 3L7 9" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PAGE_HEAD_CSS = r"""
  .ph2{padding-top:3.5rem;padding-bottom:1.5rem}
  .ph2 .crumbs{margin-bottom:1.25rem;color:var(--ink-2)}
  .ph2 h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .ph2 p{color:var(--ink-2);max-width:46em;font-size:1.1rem;margin:.75rem 0 0}
"""
def page_head(title, lede, *crumb):
    return f'<div class="wrap ph2">{crumbs(("Home","index.html"),*crumb)}<h1>{title}</h1><p>{lede}</p></div>'

# ---------- doc layout: On This Page nav, centered content, optional aside
DOC_SCRIPT = r"""<script>(()=>{
  const nav=document.querySelector('.doc-toc'); if(!nav) return;
  const links=[...nav.querySelectorAll('ul a')], secs=links.map(a=>document.getElementById(a.getAttribute('href').slice(1)));
  const btn=nav.querySelector('.doc-toc-btn'); nav.classList.add('js');
  btn.addEventListener('click',()=>btn.setAttribute('aria-expanded',String(btn.getAttribute('aria-expanded')!=='true')));
  // a clicked link stays current until the reader scrolls on their own
  let pin=-1; const unpin=()=>{ pin=-1; };
  links.forEach((a,j)=>a.addEventListener('click',()=>{ pin=j; set(j); if(getComputedStyle(btn).display!=='none') btn.setAttribute('aria-expanded','false'); }));
  ['wheel','touchmove','keydown','mousedown'].forEach(t=>addEventListener(t,e=>{ if(!nav.contains(e.target)) unpin(); },{passive:true}));
  const set=i=>links.forEach((l,j)=>{ if(j===i) l.setAttribute('aria-current','location'); else l.removeAttribute('aria-current'); });
  // the line a heading must pass moves from 30% of the window to its bottom over the last screen of scrolling,
  // so short sections near the end still become current in turn
  const upd=()=>{ if(!nav.isConnected){ removeEventListener('scroll',upd); return; } if(pin>=0){ set(pin); return; }
    const h=innerHeight, max=document.documentElement.scrollHeight-h, left=max-scrollY, f=Math.max(0,Math.min(1,1-left/Math.max(1,Math.min(h,max)))), line=h*0.3+f*(h*0.7-2);
    let i=0; secs.forEach((s,j)=>{ if(s&&s.getBoundingClientRect().top<=line) i=j; }); set(i); };
  const hs=links.findIndex(a=>a.getAttribute('href')===location.hash); if(hs>=0) pin=hs;
  const sync=()=>{ if(!nav.isConnected) return; pin=links.findIndex(a=>a.getAttribute('href')===location.hash); upd(); };
  addEventListener('popstate',sync); addEventListener('hashchange',sync);
  addEventListener('scroll',upd,{passive:true}); addEventListener('resize',upd); addEventListener('load',upd); upd();
})();</script>"""
def doc_layout(sections, aside='', intro='', cls=''):
    """sections: list of (id, heading, html). aside: inner HTML for the right-hand box."""
    toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in sections)
    body = ''.join(f'<section class="doc-sec" id="{i}" aria-labelledby="{i}-h"><h2 id="{i}-h">{t}</h2>{h}</section>' for i, t, h in sections)
    side = f'<aside class="doc-aside">{aside}</aside>' if aside else ''
    intro = f'<div class="doc-intro">{intro}</div>' if intro else ''
    return (f'<div class="wrap doc{(" " + cls) if cls else ""}"><nav class="doc-toc" aria-label="On this page"><p class="doc-toc-h">On This Page</p>'
            f'<button type="button" class="doc-toc-btn" aria-expanded="false" aria-controls="doc-toc-list">On This Page</button>'
            f'<ul id="doc-toc-list">{toc}</ul></nav><div class="doc-body">{intro}{body}</div>{side}</div>{DOC_SCRIPT}')
def _doc_slug(t):
    return _re.sub(r'[^a-z0-9]+', '-', _re.sub(r'&[a-z]+;', ' ', t.lower())).strip('-')
def h2_sections(html):
    """Split HTML on its <h2> headings into (id, heading, html) sections."""
    parts = _re.split(r'<h2[^>]*>(.*?)</h2>', html)
    return [(_doc_slug(_re.sub(r'<[^>]+>', '', parts[k])), parts[k], parts[k + 1]) for k in range(1, len(parts), 2)]
def onpage_to_doc(html):
    """Convert the older On This Page markup (nav.onpage + div.content sections) to the doc layout."""
    secs = _re.findall(r'<section id="[^"]*-s" aria-labelledby="([^"]+)"><h2 id="[^"]+">(.*?)</h2>(.*?)</section>', html, _re.S)
    start = html.index('<div class="wrap layout">')
    return html[:start] + doc_layout(secs) + '\n'
def doc_links(items):
    """items: list of (title, href, description)."""
    return '<ul class="doc-links">' + ''.join(f'<li><a href="{h}"><b>{t}</b><span>{d}</span>{SVG_ARROW}</a></li>' for t, h, d in items) + '</ul>'

# ============================================================ OUR MEMBERS
MEM_CSS = PAGE_HEAD_CSS + r"""
  .mh{padding-top:3.5rem;padding-bottom:1.5rem;display:grid;grid-template-columns:1fr;gap:2rem}
  .mh h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .mh p{color:var(--ink-2);max-width:40em;font-size:1.1rem;margin:.75rem 0 0}
  .mh img{border-radius:8px;width:100%;aspect-ratio:4/1;object-fit:cover;object-position:center}
  .facts{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin:1.5rem 0 0;list-style:none;padding:0}
  .facts li{border-top:3px solid var(--sun);padding-top:.6rem}
  .facts b{display:block;font-size:2rem;font-weight:700;color:var(--night);line-height:1.1;letter-spacing:-.02em}
  .facts span{font-size:.92rem;color:var(--ink-2)}
  @media (max-width:860px){.mh{grid-template-columns:1fr}}
  .mtools{display:flex;gap:.75rem;flex-wrap:wrap;align-items:center;margin:1.5rem 0 0}
  .mtools input{min-height:48px;min-width:280px;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit}
  .jump{display:flex;gap:.4rem;flex-wrap:wrap;list-style:none;margin:0;padding:0}
  .jump a{display:inline-block;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:999px;color:var(--night);text-decoration:none;font-weight:600;font-size:.92rem}
  .jump a:hover{border-color:var(--night)}
  .county{border-top:1px solid var(--line);padding-top:2.5rem;padding-bottom:2.5rem}
  .county[hidden]{display:none}
  .county .head{display:grid;grid-template-columns:1fr auto;gap:1rem;align-items:start;margin-bottom:1.5rem}
  .county h2{font-size:1.8rem}
  .county .seat{color:var(--ink-2);margin:.25rem 0 0}
  .county .head a{font-weight:600;white-space:nowrap;display:inline-flex;align-items:center;gap:.4rem}
  .county .head svg{width:14px;height:14px}
  .cgrid2{display:grid;grid-template-columns:1fr 1.4fr;gap:2.5rem}
  .reps{list-style:none;margin:0;padding:0}
  .reps li{display:grid;grid-template-columns:52px 1fr;gap:.9rem;align-items:center;padding-top:.6rem;padding-bottom:.6rem;border-bottom:1px solid var(--line)}
  .reps .av{width:52px;height:52px;border-radius:50%;background:var(--mist);color:var(--teal);display:grid;place-items:center;font-weight:800;font-size:1rem}
  .reps img.av{object-fit:cover}
  .cities .none{color:var(--ink-2);font-style:italic}
  .reps b{display:block;color:var(--night)}
  .reps span{font-size:.9rem;color:var(--ink-2)}
  .reps .gov{font-size:.72rem;font-weight:700;color:var(--ink);background:var(--sun);padding:.1rem .45rem;border-radius:3px;margin-left:.4rem;vertical-align:middle}
  h3.sub{font-size:.95rem;font-weight:700;color:var(--ink-2);margin:0 0 .6rem}
  .cities{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:.5rem .75rem}
  .cities a{display:flex;justify-content:space-between;align-items:center;gap:.5rem;padding:.6rem .8rem;border:1px solid var(--line);border-radius:6px;text-decoration:none;color:var(--ink);font-weight:500;font-size:.95rem}
  .cities a:hover{border-color:var(--teal);color:var(--teal)}
  .cities svg{width:14px;height:14px;flex:none;color:var(--teal-light)}
  .cities li[hidden]{display:none}
  @media (max-width:860px){.cgrid2{grid-template-columns:1fr}}
  @media (max-width:540px){.cities{grid-template-columns:1fr}.facts{grid-template-columns:1fr}}
  .appointees{background:var(--night);color:#fff}
  .appointees h2{color:#fff}
  .appointees p{color:#D5E4E8;max-width:46em}
  .appointees .reps li{border-bottom-color:rgba(255,255,255,.18)}
  .appointees .reps b{color:#fff}
  .appointees .reps span{color:#C9D9DE}
  .appointees .reps .av{background:#1F3A45;color:#fff}
  .appointees .reps{columns:2;column-gap:3rem}
  .appointees .reps li{break-inside:avoid}
  @media (max-width:760px){.appointees .reps{columns:1}}
  .join-band{padding-top:3rem;padding-bottom:3rem}
  .join-band .wrap{display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center;border-top:1px solid var(--line);padding-top:2.5rem}
"""
# 2026 roster from tbrpc.org/about/council-leadership (officers also listed so county filters are complete)
_ROSTER = [('Peter Altman','Councilman','City of New Port Richey','Pasco'),('Ryan Amsler','Commissioner','Hernando County','Hernando'),('Thomas Barnhorn','Councilor','City of Seminole','Pinellas'),
 ('Rebecca Bays','Commissioner','Citrus County','Citrus'),('Scott Black','Mayor','City of Dade City','Pasco'),('Sandra Bradbury','Mayor','City of Pinellas Park','Pinellas'),
 ('Anne-Marie Brooks','Mayor','City of Madeira Beach','Pinellas'),('Woody Brown','Mayor','City of Largo','Pinellas'),('Vacant','Seat open','City of Tampa','Hillsborough'),
 ('Al Causey','Commissioner','City of St. Pete Beach','Pinellas'),('Harry Cohen','Commissioner','Hillsborough County','Hillsborough'),('Jacob Cremer','Gubernatorial Appointee','Hillsborough County','Hillsborough'),
 ('Arden Dickey','Commissioner','City of Treasure Island','Pinellas'),('Alison Fernandez','Council Member','City of Temple Terrace','Hillsborough'),('Ren\u00e9 Flowers','Commissioner','Pinellas County','Pinellas'),
 ('Maureen \u201cMoe\u201d Freaney','Mayor','City of Dunedin','Pinellas'),('Brandi Gabbard','Councilwoman','City of St. Petersburg','Pinellas'),('Lisa Gonzalez Moore','Councilwoman','City of Bradenton','Manatee'),
 ('John Eric Hoover','Mayor','City of Port Richey','Pasco'),('Jason Jones','Vice Mayor','City of Plant City','Hillsborough'),('John Koulianos','Mayor','City of Tarpon Springs','Pinellas'),
 ('Jack Mariano','Commissioner','Pasco County','Pasco'),('Joe Meek','Mayor','City of Crystal River','Citrus'),('Frank Rygiel','Gubernatorial Appointee','Pasco County','Pasco'),
 ('Steven Sandbergen','Commissioner','City of Dunedin','Pinellas'),('Tal Siddique','Commissioner','Manatee County','Manatee'),('Andy Steingold','Commissioner','City of Safety Harbor','Pinellas'),
 ('Valerie Tatarzewski','Council Member','City of Oldsmar','Pinellas'),('Lina Teixeira','Councilwoman','City of Clearwater','Pinellas'),('Lynda Thompson','Commissioner','City of South Pasadena','Pinellas'),
 ('Barbara Sheen Todd','Gubernatorial Appointee','Pinellas County','Pinellas'),('Jennifer Webb','Councilmember','City of Gulfport','Pinellas'),('Brian Williams','Commissioner','City of Palmetto','Manatee')]
COUNTIES = [
 ('citrus','Citrus County','Inverness',[('County Commissioner','Citrus County')],['Crystal River','Inverness']),
 ('hernando','Hernando County','Brooksville',[('County Commissioner','Hernando County'),('City Council Member','City of Brooksville')],['Brooksville','Weeki Wachee']),
 ('hillsborough','Hillsborough County','Tampa',[('County Commissioner','Hillsborough County'),('County Commissioner','Hillsborough County'),('City Council Member','City of Tampa'),('City Commissioner','City of Plant City'),('City Council Member','City of Temple Terrace')],['Tampa','Plant City','Temple Terrace']),
 ('manatee','Manatee County','Bradenton',[('County Commissioner','Manatee County'),('City Council Member','City of Bradenton')],['Anna Maria','Bradenton','Bradenton Beach','Holmes Beach','Longboat Key','Palmetto']),
 ('pasco','Pasco County','Dade City',[('County Commissioner','Pasco County'),('City Council Member','City of New Port Richey')],['Dade City','New Port Richey','Port Richey','San Antonio','St. Leo','Zephyrhills']),
 ('pinellas','Pinellas County','Clearwater',[('County Commissioner','Pinellas County'),('County Commissioner','Pinellas County'),('City Council Member','City of St. Petersburg'),('City Council Member','City of Clearwater'),('City Commissioner','City of Largo'),('City Council Member','City of Pinellas Park')],['Belleair','Belleair Beach','Belleair Bluffs','Clearwater','Dunedin','Gulfport','Indian Rocks Beach','Kenneth City','Largo','Madeira Beach','Oldsmar','Pinellas Park','Redington Beach','Safety Harbor','Seminole','South Pasadena','St. Pete Beach','St. Petersburg','Tarpon Springs','Treasure Island']),
]
def _roster_cities(cn):
    return sorted({g.replace('City of ', '') for n, t, g, c in _ROSTER if c == cn and g.startswith('City of ')})
def _av(name):
    ph = staff_photo(name) if name != 'Vacant' else None
    if ph: return f'<img class="av" src="{ph}" alt="" width="48" height="48">'
    ini = ''.join(w[0] for w in name.replace('\u201c', '').split()[:2]) if name != 'Vacant' else '\u2014'
    return f'<span class="av" aria-hidden="true">{ini}</span>'
def county_block(key, name, seat, reps, cities):
    cn = name.replace(' County', '')
    members = [(n, t, g) for n, t, g, c in _ROSTER if c == cn and 'Gubernatorial' not in t]
    members.sort(key=lambda m: (0 if m[2].endswith('County') else 1, m[2], m[0]))
    rl = ''.join(f'<li>{_av(n)}<div><b>{n}</b><span>{t}, {g}</span></div></li>' if n != 'Vacant' else f'<li>{_av(n)}<div><b>Vacant</b><span>{g}</span></div></li>' for n, t, g in members)
    cities = _roster_cities(cn)
    cl = ''.join(f'<li data-name="{c.lower()}"><a href="#">{c}{EXT}</a></li>' for c in cities) if cities else '<li class="none">No member municipalities yet</li>'
    return (f'<section class="county" id="{key}" data-county aria-labelledby="{key}-h"><div class="wrap">'
            f'<div class="head"><div><h2 id="{key}-h">{name}</h2><p class="seat">County seat: {seat}</p></div><a href="#">{name} website {EXT}</a></div>'
            f'<div class="cgrid2"><div><h3 class="sub">Representatives on the Council</h3><ul class="reps">{rl}</ul></div>'
            f'<div><h3 class="sub">Member Cities and Towns</h3><ul class="cities">{cl}</ul></div></div></div></section>')
JUMPS=''.join(f'<li><a href="#{k}">{n.replace(" County","")}</a></li>' for k,n,*_ in COUNTIES)
APPTS=''.join(f'<li>{_av(n)}<div><b>{n}</b><span>Gubernatorial appointee · {g}</span></div></li>' for n, t, g, c in _ROSTER if 'Gubernatorial' in t)
EXOFF=''.join(f'<li>{_av(n)}<div><b>{n}</b><span>Ex officio · {g}</span></div></li>' for n, g in [('Kelly Boatwright','Florida Department of Environmental Protection'),('Waddah Farah','Florida Department of Transportation'),('Vacant','Southwest Florida Water Management District')])
MEMBERS = f"""
  <div class="wrap mh">
    <div>
      {crumbs(("Home","index.html"),("Governance","governance.html"),("Our Members",None))}
      <h1>Our Members</h1>
      <p>The Council's members are six counties and 23 municipalities, whose elected officials sit on the Council, plus three citizen members appointed by the Governor and three ex officio members from state and regional agencies. Representatives are from the 2026 Council roster.</p>
      <ul class="facts"><li><b>6</b><span>Member counties</span></li><li><b>23</b><span>Member municipalities</span></li><li><b>3 + 3</b><span>Gubernatorial appointees and ex officio members</span></li></ul>
    </div>
    <img src="img/map.jpg" alt="Map of the Tampa Bay region showing Citrus, Hernando, Pasco, Hillsborough, Pinellas and Manatee counties" width="1200" height="453">
  </div>
  <div class="wrap"><div class="mtools"><label class="visually-hidden" for="ms">Find a member government</label><input id="ms" type="search" placeholder="Find a city or county"><ul class="jump" aria-label="Jump to county">{JUMPS}</ul></div></div>
  <div style="margin-top:1.5rem">{''.join(county_block(*c) for c in COUNTIES)}</div>
  <section class="band appointees" aria-labelledby="gov-h">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="gov-h">Gubernatorial Appointees</h2><p>Three citizen members appointed by the Governor of Florida to represent the public at large.</p></div><a href="get-involved.html" style="color:#fff">How to Apply</a></div>
      <ul class="reps">{APPTS}</ul>
      <div class="sec-head" style="margin-top:2.5rem"><div><h2 id="exo-h">Ex Officio Members</h2><p>Non-voting members representing state and regional agencies.</p></div></div>
      <ul class="reps">{EXOFF}</ul>
    </div>
  </section>
  <section class="join-band" aria-label="Membership">
    <div class="wrap">
      <p style="margin:0;max-width:46em;color:var(--ink-2)">Cities and towns in the six counties can join the Council by resolution of their governing body. Members receive technical assistance at member rates and representation on the Council.</p>
      <a class="btn btn-dark" href="membership.html">Membership Benefits</a>
    </div>
  </section>
"""
MEM_SCRIPT = r"""<script>
  const ms=document.getElementById('ms');
  ms.addEventListener('input',()=>{ const t=ms.value.trim().toLowerCase();
    document.querySelectorAll('[data-county]').forEach(c=>{ const cname=c.querySelector('h2').textContent.toLowerCase(); let any=false;
      c.querySelectorAll('.cities li').forEach(li=>{ const ok=!t||(li.dataset.name||'').includes(t)||cname.includes(t); li.hidden=!ok; if(ok) any=true; });
      c.hidden=!(any||cname.includes(t)||!t); }); });
</script>"""
(OUT/'members.html').write_text(page('Our Members | TBRPC Concept B', 'Concept B, Our Members page: modeled on ABAG’s member directory. Representative names and the city membership roster are placeholders to be confirmed with staff.', MEM_CSS, MEMBERS+MEM_SCRIPT, '', gov_sub('Our Members')))

# ============================================================ WHAT GUIDES US
GUIDE_CSS = PAGE_HEAD_CSS + r"""
  .mvv{display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem;list-style:none;margin:0;padding:0}
  .mvv li{background:var(--night);color:#fff;border-radius:8px;padding:1.6rem}
  .mvv h2{color:#fff;font-size:1.1rem;margin-bottom:.6rem}
  .mvv p{margin:0;color:#D5E4E8;font-size:1.02rem;line-height:1.55}
  .mvv li:first-child{background:var(--sun)}
  .mvv li:first-child h2,.mvv li:first-child p{color:var(--ink)}
  @media (max-width:860px){.mvv{grid-template-columns:1fr}}
  .values{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1.25rem}
  .values li{border-top:3px solid var(--sun);padding-top:.75rem}
  .values b{display:block;color:var(--night);font-size:1.05rem;margin-bottom:.25rem}
  .values span{color:var(--ink-2);font-size:.95rem}
  @media (max-width:860px){.values{grid-template-columns:1fr 1fr}}
  .docs{background:var(--mist)}
  .doclist{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .doc{position:relative;background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden;display:flex;flex-direction:column}
  .doc .cover{aspect-ratio:16/9;background:var(--night)}
  .doc .cover img{width:100%;height:100%;object-fit:cover}
  .doc .body{padding:1rem 1.1rem 1.2rem;display:flex;flex-direction:column;gap:.3rem;flex:1}
  .doc .kind{color:var(--teal)}
  .doc h3{font-size:1.05rem}
  .doc h3 a{color:var(--ink);text-decoration:none}
  .doc h3 a::after{content:"";position:absolute;inset:0}
  .doc:hover{border-color:var(--teal)}
  .doc:hover h3 a{text-decoration:underline}
  .doc p{margin:0;color:var(--ink-2);font-size:.93rem}
  .doc .meta{margin-top:auto;padding-top:.6rem;font-size:.85rem;color:var(--ink-2)}
  @media (max-width:900px){.doclist{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.doclist{grid-template-columns:1fr}}
  .law{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:start}
  .law ul{list-style:none;margin:0;padding:0}
  .law li{border-bottom:1px solid var(--line);padding-top:.7rem;padding-bottom:.7rem}
  .law li a{display:flex;justify-content:space-between;gap:1rem;color:var(--ink);text-decoration:none;font-weight:500}
  .law li a:hover{color:var(--teal);text-decoration:underline}
  .law svg{width:16px;height:16px;flex:none;color:var(--teal)}
  @media (max-width:760px){.law{grid-template-columns:1fr}}
"""
def doc(img, kind, title, text, meta):
    return f'<li class="doc"><div class="cover"><img src="img/{img}" alt="" width="700" height="438" loading="lazy"></div><div class="body"><span class="kind">{kind}</span><h3><a href="#">{title}</a></h3><p>{text}</p><span class="meta">{meta}</span></div></li>'
GUIDES = f"""
  {page_head('What Guides Us',"The Council's work is shaped by Florida law, by the plans its members adopt, and by a small set of commitments about how it operates.",("About",None),("What Guides Us",None))}
  <section class="band" style="padding-top:0" aria-label="Mission, vision, and role"><div class="wrap">
    <ul class="mvv">
      <li><h2>Our Mission</h2><p>To serve our citizens and member governments by providing a forum to foster communication, coordination, and collaboration in identifying and addressing issues and needs regionally.</p></li>
      <li><h2>Our Vision</h2><p>To establish ourselves as the foremost leader in regional collaboration, dedicated to igniting local actions that expand opportunities and enhance quality of life in the Tampa Bay region. We achieve this through creative problem-solving, innovative service delivery, and value-driven support for our local government members.</p></li>
      <li><h2>Our Role</h2><p>One of Florida's ten regional planning councils, created under Chapter 186 of the Florida Statutes and governed by the region's local governments since 1962.</p></li>
    </ul>
    <p style="margin:1rem 0 0;font-size:.9rem;color:var(--ink-2)">From the 2025–2029 Initiatives Plan, adopted April 14, 2025.</p>
  </div></section>
  <section class="band" style="padding-top:0" aria-labelledby="val-h"><div class="wrap">
    <div class="sec-head"><h2 id="val-h">How We Work</h2></div>
    <ul class="values">
      <li><b>Regional Scope</b><span>The Council works on issues that cross county lines.</span></li>
      <li><b>Member-Driven</b><span>Elected officials set the direction. Staff carry it out.</span></li>
      <li><b>Open Government</b><span>Meetings, records, and data are public.</span></li>
      <li><b>Evidence-Based</b><span>Decisions rest on data, maps, and analysis open to the public.</span></li>
    </ul>
  </div></section>
  <section class="band docs" aria-labelledby="docs-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="docs-h">Guiding Documents</h2><p>The plans and policies the Council has adopted. Each links to the current version in the Information Center.</p></div></div>
    <ul class="doclist">
      {doc('cover-initiatives.jpg','Strategic Plan','TBRPC Initiatives Plan 2025–2029','Five-year priorities, programs, and measures of success.','Adopted April 2025')}
      {doc('cover-region.jpg','Statutory Plan','Strategic Regional Policy Plan','The long-range plan required of every regional planning council under Chapter 186.','Current edition')}
      {doc('skyline.jpg','Economic Strategy','Comprehensive Economic Development Strategy','The region’s federally recognized economic plan, updated every five years.','January 2026')}
      {doc('cover-ready.jpg','Resiliency','Regional Resiliency Action Plan','Shared goals and actions for sea level rise, flooding, and heat, adopted by Coalition members.','Second edition')}
      {doc('phoenix.jpg','Emergency Planning','Hazardous Materials Emergency Plan','The LEPC’s plan for hazardous materials incidents across the region.','July 2025')}
      {doc('council.jpg','Governance','Bylaws and Interlocal Agreement','How the Council is constituted, who its members are, and how it makes decisions.','Amended 2024')}
      {doc('datacenter.jpg','Budget','Annual Budget and Work Program','What the Council will do this fiscal year and how it is funded.','FY 2026–2027')}
      {doc('img9079.jpg','Accountability','Annual Report','What the Council accomplished last year.','2025')}
      {doc('pines.jpg','Policy','Public Participation and Non-Discrimination Plans','How the public can take part and the Council’s civil rights commitments.','Updated 2026')}
    </ul>
  </div></section>
  <section class="band" aria-labelledby="law-h"><div class="wrap law">
    <div><h2 id="law-h">Governing Law</h2><p style="color:var(--ink-2);margin-top:.75rem">Regional planning councils are created by state law. These statutes define what the Council must do and how.</p></div>
    <ul>
      <li><a href="#">Chapter 186, Florida Statutes: State and Regional Planning {SVG_ARROW}</a></li>
      <li><a href="#">Chapter 286, Florida Statutes: Public Meetings (Sunshine Law) {SVG_ARROW}</a></li>
      <li><a href="#">Chapter 119, Florida Statutes: Public Records {SVG_ARROW}</a></li>
      <li><a href="#">Chapter 252, Florida Statutes: Emergency Management {SVG_ARROW}</a></li>
      <li><a href="#">Chapter 380, Florida Statutes: Developments of Regional Impact {SVG_ARROW}</a></li>
      <li><a href="#">Emergency Planning and Community Right-to-Know Act (EPCRA) {SVG_ARROW}</a></li>
      <li><a href="#">Public Works and Economic Development Act: Economic Development Districts {SVG_ARROW}</a></li>
    </ul>
  </div></section>
"""
(OUT/'guides.html').write_text(page('What Guides Us | TBRPC Concept B', 'Concept B, What Guides Us page: modeled on tbep.org/about-tbep/what-guides-us. Mission, vision, and document list to be confirmed against adopted versions.', GUIDE_CSS, GUIDES, '', about_sub('What Guides Us')))

# ============================================================ LEADERSHIP
LEAD_CSS = PAGE_HEAD_CSS + r"""
  .lfilters{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0;padding:0}
  .lfilters button{min-height:44px;padding:.4rem 1.1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .95rem var(--sans);cursor:pointer}
  .lfilters button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .people{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:2.5rem 2.25rem}
  .person{position:relative}
  .person[hidden]{display:none}
  .person .photo{aspect-ratio:1;border-radius:8px;background:var(--mist);display:grid;place-items:center;color:var(--teal);font-weight:800;font-size:2.2rem;overflow:hidden}
  .person .photo img{width:100%;height:100%;object-fit:cover}
  .person .role{display:block;font-size:.78rem;font-weight:700;color:var(--teal);letter-spacing:.04em;text-transform:uppercase;margin-top:.7rem}
  .person h3{font-size:1.05rem;margin-top:.2rem}
  .person h3 a{color:var(--ink);text-decoration:none}
  .person h3 a::after{content:"";position:absolute;inset:0}
  .person:hover h3 a{text-decoration:underline}
  .person .org{display:block;color:var(--ink-2);font-size:.92rem;margin-top:.2rem}
  .officers-band{background:var(--mist);padding-top:2.5rem;padding-bottom:2.5rem}
  .officers-band .person .photo{background:#fff}
  @media (max-width:900px){.people{grid-template-columns:repeat(3,1fr)}}
  @media (max-width:560px){.people{grid-template-columns:1fr 1fr}}
"""
def person(role, name, org, county, kind):
    return f'<li class="person" data-county="{county}" data-kind="{kind}"><div class="photo">{(f'<img src="{staff_photo(name)}" alt="" width="480" height="480" loading="lazy">' if staff_photo(name) else f'<span aria-hidden="true">{"".join(w[0] for w in name.replace("\u201c","").split()[:2]) if name != "Vacant" else "\u2014"}</span>')}</div><span class="role">{role}</span><h3>{name}</h3><span class="org">{org}</span></li>'
LEADERS = [('Chair','Ren\u00e9 Flowers','Commissioner, Pinellas County','Pinellas','elected'),
 ('Vice Chair','Rebecca Bays','Commissioner, Citrus County','Citrus','elected'),
 ('Secretary / Treasurer','Lisa Gonzalez Moore','Councilwoman, City of Bradenton','Manatee','elected'),
 ('Immediate Past Chair','Maureen \u201cMoe\u201d Freaney','Mayor, City of Dunedin','Pinellas','elected'),
 ('Executive Director','Wren Krahl, CP-PHR','Leads the Council staff','Staff','staff')]
MEMBERS_LIST = [(t, n, g, c, 'appointee' if 'Gubernatorial' in t else 'elected') for n, t, g, c in _ROSTER]
MEMBERS_LIST += [('Ex Officio','Kelly Boatwright','Florida Department of Environmental Protection','Regional','exofficio'),
 ('Ex Officio','Waddah Farah','Florida Department of Transportation','Regional','exofficio'),
 ('Ex Officio','Vacant','Southwest Florida Water Management District','Regional','exofficio')]
CFILT=''.join(f'<li><button type="button" aria-pressed="false" data-f="county:{c}">{c}</button></li>' for c in ['Citrus','Hernando','Hillsborough','Manatee','Pasco','Pinellas'])
LEADERSHIP = f"""
  {page_head('Leadership',"The Council's officers, members, and executive leadership. Members are elected officials appointed by their county or city, citizen members appointed by the Governor, and ex officio representatives of state and regional agencies.",("Governance","governance.html"),("Leadership",None))}
  <section class="officers-band" aria-labelledby="off-h"><div class="wrap">
    <div class="sec-head"><h2 id="off-h">Officers and Executive Director</h2></div>
    <ul class="people">{''.join(person(*l) for l in LEADERS)}</ul>
  </div></section>
  <section class="band" aria-labelledby="mem-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="mem-h">Council Members</h2><p>Filter by county or by how a member was appointed.</p></div></div>
    <ul class="lfilters" aria-label="Filter members"><li><button type="button" aria-pressed="true" data-f="all">All</button></li>{CFILT}<li><button type="button" aria-pressed="false" data-f="kind:elected">Elected Officials</button></li><li><button type="button" aria-pressed="false" data-f="kind:appointee">Governor’s Appointees</button></li><li><button type="button" aria-pressed="false" data-f="kind:exofficio">Ex Officio</button></li></ul>
    <ul class="people" id="mgrid" style="margin-top:1.5rem">{''.join(person(*m) for m in MEMBERS_LIST)}</ul>
    <p style="margin:2rem 0 0"><a class="btn btn-outline" href="members.html">See Members by County</a></p>
  </div></section>
"""
LEAD_SCRIPT = r"""<script>
  const lf=[...document.querySelectorAll('.lfilters button')];
  lf.forEach(b=>b.addEventListener('click',()=>{ lf.forEach(x=>x.setAttribute('aria-pressed',String(x===b))); const [k,v]=b.dataset.f.split(':'); document.querySelectorAll('#mgrid .person').forEach(p=>{ p.hidden=!(k==='all'||p.dataset[k]===v); }); }));
</script>"""
(OUT/'leadership.html').write_text(page('Leadership | TBRPC Concept B', 'Concept B, Leadership page: 2026 officers and Council members from tbrpc.org/about/council-leadership.', LEAD_CSS, LEADERSHIP+LEAD_SCRIPT, '', gov_sub('Leadership')))

# ============================================================ IN THE NEWS
ITN_CSS = PAGE_HEAD_CSS + r"""
  .ifilters{display:flex;gap:.75rem;flex-wrap:wrap;align-items:center;margin:1.5rem 0 0}
  .ifilters select,.ifilters input{min-height:44px;padding:.4rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff}
  .ifilters input{min-width:260px}
  .year{font-size:1.2rem;font-weight:800;color:var(--night);margin:2.5rem 0 .25rem;padding-bottom:.4rem;border-bottom:2px solid var(--night)}
  .clips{list-style:none;margin:0;padding:0}
  .clip{display:grid;grid-template-columns:110px 1fr 200px;gap:1.5rem;align-items:start;padding-top:1rem;padding-bottom:1rem;border-bottom:1px solid var(--line)}
  .clip[hidden]{display:none}
  .clip time{font-size:.92rem;color:var(--ink-2);padding-top:.15rem}
  .clip h3{font-size:1.08rem}
  .clip h3 a{color:var(--ink);text-decoration:none}
  .clip h3 a:hover{text-decoration:underline}
  .clip .sum{margin:.25rem 0 0;color:var(--ink-2);font-size:.95rem}
  .clip .outlet{font-weight:600;color:var(--night);display:flex;align-items:center;gap:.4rem;justify-content:flex-end;text-align:right}
  .clip .outlet svg{width:14px;height:14px;color:var(--teal-light);flex:none}
  .clip .tag{display:inline-block;font-size:.75rem;font-weight:700;color:var(--teal);background:var(--mist);padding:.1rem .45rem;border-radius:3px;margin-top:.4rem}
  @media (max-width:700px){.clip{grid-template-columns:1fr}.clip .outlet{justify-content:flex-start;text-align:left}}
  .media-cta{background:var(--mist);padding-top:2.5rem;padding-bottom:2.5rem;margin-top:3rem}
  .media-cta .wrap{display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center}
"""
CLIPS = [
 ('2026-11-24','Tampa Bay Times','Regional planning council wins national award for data center guidance','Coverage of the NADO Impact Award for the Data Center Resource Hub.','Awards'),
 ('2026-11-20','WUSF','Registration opens for 2027 Tampa Bay resiliency summit','Interview with Council staff about the summit agenda.','Resiliency'),
 ('2026-10-14','Bay News 9','Study: Tampa Bay’s tree canopy is shrinking in its fastest-growing suburbs','The regional canopy report, with maps.','Environment'),
 ('2026-10-13','Tampa Bay Business Journal','What the dengue outbreak taught Tampa Bay emergency managers','Debrief findings and recommendations.','Emergency Management'),
 ('2026-09-30','St. Pete Catalyst','Clearwater’s downtown plan, now in augmented reality','The 3D flythrough and on-site AR model.','Data & Technology'),
 ('2026-08-07','Florida Politics','Tampa Bay planners launch hub to help cities weigh data center proposals','Launch of the Data Center Resource Hub.','Economic Development'),
 ('2026-06-06','Tampa Bay Times','Future of the Region Awards honor 20 projects across six counties','Coverage of the 32nd awards luncheon.','Awards'),
 ('2026-04-09','WFLA','Hurricane simulation puts Tampa Bay officials through a Category 4 landfall','Project Phoenix 2.0 exercise.','Emergency Management'),
 ('2026-03-20','WUSF','At resiliency summit, Tampa Bay leaders compare notes after a brutal hurricane season','2026 summit coverage.','Resiliency'),
 ('2025-12-11','Tampa Bay Times','Hernando County gets its first sea level rise vulnerability assessment','County vulnerability assessment release.','Resiliency'),
 ('2025-07-11','Bay News 9','New hazardous materials plan covers 800 facilities across Tampa Bay','The LEPC’s updated emergency plan.','Emergency Management'),
 ('2025-04-18','Tampa Bay Business Journal','Regional planning council sets five-year priorities','Adoption of the Initiatives Plan 2025–2029.','Council'),
]
import datetime as _dt
def clip(d, outlet, title, summary, tag):
    dt=_dt.date.fromisoformat(d).strftime('%b %d, %Y').replace(' 0',' ')
    return f'<li class="clip" data-year="{d[:4]}" data-tag="{tag}"><time datetime="{d}">{dt}</time><div><h3><a href="#">{title}</a></h3><p class="sum">{summary}</p><span class="tag">{tag}</span></div><span class="outlet">{outlet} {EXT}</span></li>'
def year_groups():
    out=''; cur=None
    for c in CLIPS:
        y=c[0][:4]
        if y!=cur:
            if cur: out+='</ul>'
            out+=f'<h2 class="year">{y}</h2><ul class="clips">'; cur=y
        out+=clip(*c)
    return out+'</ul>'
ITN = f"""
  {page_head('In the News',"Coverage of the Council's work by newspapers, broadcasters, and trade press. Links go to the outlet's site. For our own announcements, see <a href='news.html'>News Releases</a>.",("News and Events","news.html"),("In the News",None))}
  <div class="wrap"><div class="ifilters" style="margin-top:0">
    <label class="visually-hidden" for="iy">Year</label><select id="iy"><option value="">All years</option><option>2026</option><option>2025</option></select>
    <label class="visually-hidden" for="it">Topic</label><select id="it"><option value="">All topics</option><option>Awards</option><option>Resiliency</option><option>Environment</option><option>Emergency Management</option><option>Data &amp; Technology</option><option>Economic Development</option><option>Council</option></select>
    <label class="visually-hidden" for="iq">Search coverage</label><input id="iq" type="search" placeholder="Search headlines or outlets">
  </div></div>
  <div class="wrap">{year_groups()}</div>
  <section class="media-cta" aria-label="Media contact"><div class="wrap">
    <div><h2 style="font-size:1.4rem">Media Inquiries</h2><p style="margin:.4rem 0 0;color:var(--ink-2)">Our communications team can connect you with staff, data, and images.</p></div>
    <a class="btn btn-dark" href="#">Media Contacts and Resources</a>
  </div></section>
"""
ITN_SCRIPT = r"""<script>
  const iy=document.getElementById('iy'), it=document.getElementById('it'), iq=document.getElementById('iq');
  function fi(){ const t=iq.value.trim().toLowerCase(); document.querySelectorAll('.clip').forEach(c=>{ c.hidden=!((!iy.value||c.dataset.year===iy.value)&&(!it.value||c.dataset.tag===it.value)&&(!t||c.textContent.toLowerCase().includes(t))); }); document.querySelectorAll('.year').forEach(h=>{ h.hidden=![...h.nextElementSibling.children].some(c=>!c.hidden); }); }
  [iy,it,iq].forEach(el=>el.addEventListener('input',fi));
</script>"""
ITN_SUB = [(t,h,t=='In the News') for t,h,_ in NEWS_SUB]
(OUT/'in-the-news.html').write_text(page('In the News | TBRPC Concept B', 'Concept B, In the News page: modeled on tbep.org/in-the-news. Headlines, outlets, and dates are illustrative placeholders.', ITN_CSS, ITN+ITN_SCRIPT, 'news', ITN_SUB))

# ============================================================ HOW TO ATTEND A MEETING
ATT_CSS = PAGE_HEAD_CSS + r"""
  .layout{display:grid;grid-template-columns:260px minmax(0,1fr);gap:4rem;align-items:start}
  .onpage{position:sticky;top:100px}
  .onpage h2{font-size:.85rem;font-weight:700;color:var(--ink-2);letter-spacing:.04em;text-transform:uppercase;margin-bottom:.5rem}
  .onpage ul{list-style:none;margin:0;padding:0;border-left:2px solid var(--line)}
  .onpage a{display:block;padding:.45rem 1rem;color:var(--ink);text-decoration:none;font-weight:500;margin-left:-2px;border-left:2px solid transparent}
  .onpage a:hover,.onpage a[aria-current="true"]{border-left-color:var(--sun);color:var(--night);font-weight:700}
  .content h2{font-size:1.6rem;margin:0 0 .75rem}
  .content section{padding:0 0 2.5rem;margin-bottom:2.5rem;border-bottom:1px solid var(--line)}
  .content section:last-child{border-bottom:0}
  .content p,.content li{max-width:62ch}
  .content ul{padding-left:1.2rem}
  .content li{margin:.35rem 0}
  .callout{background:var(--mist);border-left:4px solid var(--sun);padding:1rem 1.25rem;border-radius:0 8px 8px 0;margin:1rem 0;max-width:62ch}
  .callout b{display:block;color:var(--night);margin-bottom:.25rem}
  ul.next{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1rem;list-style:none;padding:0}
  ul.next li{background:#fff;border:1px solid var(--line);border-radius:8px;padding:1rem 1.1rem;max-width:none}
  ul.next b{display:block;color:var(--night)}
  ul.next span{color:var(--ink-2);font-size:.92rem}
  .steps{list-style:none;counter-reset:s;padding:0;margin:0}
  .steps li{counter-increment:s;display:grid;grid-template-columns:40px 1fr;gap:1rem;padding-top:.75rem;padding-bottom:.75rem;border-bottom:1px solid var(--line);max-width:none}
  .steps li::before{content:counter(s);width:36px;height:36px;border-radius:50%;background:var(--night);color:#fff;display:grid;place-items:center;font-weight:800}
  .steps b{display:block;color:var(--night)}
  .rules{list-style:none;padding:0;margin:0;display:grid;gap:.5rem}
  .rules li{display:grid;grid-template-columns:28px 1fr;gap:.75rem;align-items:start;max-width:none}
  .rules svg{width:24px;height:24px;color:var(--teal)}
  @media (max-width:860px){.layout{grid-template-columns:1fr}.onpage{position:static}ul.next{grid-template-columns:1fr}}
"""
CHECK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/></svg>'
RULES=[("Speak only when recognized by the Chair and from the podium or the online queue."),("Address the issue, not the person. Personal attacks, profanity, and threats are out of order."),("Signs and props are welcome in the lobby but not in the chambers, so everyone can see."),("Applause and outbursts delay the meeting. The Chair may recess or clear the room if order cannot be kept."),("Meetings are recorded. By speaking, you consent to appearing in the public recording.")]
ATTEND = f"""
  {page_head('How to Attend a Meeting',"Every meeting of the Council and its committees is open to the public under Florida's Sunshine Law. Here is where they are, how to join in person or online, how to speak, and what to expect.",("Governance","governance.html"),("How to Attend a Meeting",None))}
  <div class="wrap layout">
    <nav class="onpage" aria-label="On this page"><h2>On This Page</h2><ul>
      <li><a href="#when">When and Where</a></li><li><a href="#person">Attend in Person</a></li><li><a href="#online">Attend Online</a></li><li><a href="#comment">Public Comment</a></li><li><a href="#rules">Rules and Decorum</a></li><li><a href="#access">Accessibility and Language</a></li><li><a href="#materials">Agendas, Minutes and Recordings</a></li><li><a href="#records">Public Records</a></li>
    </ul></nav>
    <div class="content">
      <section id="when-s" aria-labelledby="when"><h2 id="when">When and Where</h2>
        <p>The Council meets on the second Monday of February, April, June, August, October, and December at 10:00 a.m. Committees and coalitions keep their own schedules. Most meetings are held at the Council offices and streamed online. Some committee and work group meetings are online only, and each listing says where.</p>
        <div class="callout"><b>Council Chambers</b>4000 Gateway Centre Blvd., Suite 100, Pinellas Park, Florida 33782. Free parking in front of the building.</div>
        <ul class="next"><li><b>Dec 10 · 9:00 a.m.</b><span>Agency on Bay and Coastal Management</span></li><li><b>Dec 14 · 10:00 a.m.</b><span>Council Meeting</span></li><li><b>Feb 8 · 10:00 a.m.</b><span>Council Meeting</span></li></ul>
        <p style="margin-top:1rem"><a href="events.html">Full calendar of meetings</a></p></section>
      <section id="person-s" aria-labelledby="person"><h2 id="person">Attend in Person</h2>
        <ol class="steps">
          <li><div><b>Arrive a few minutes early.</b>Doors open 30 minutes before the meeting. No registration or ID is required.</div></li>
          <li><div><b>Sign in at the lobby.</b>Sign-in is optional, but it helps us keep attendance records and follow up with you.</div></li>
          <li><div><b>Pick up an agenda.</b>Printed agendas are at the door. The full packet is online a week ahead.</div></li>
          <li><div><b>Fill out a speaker card if you want to comment.</b>Hand it to the clerk before the meeting starts.</div></li>
        </ol></section>
      <section id="online-s" aria-labelledby="online"><h2 id="online">Attend Online</h2>
        <p>Meetings stream live and the join link is on each event page. You can watch without registering. To speak during public comment online, register through the link on the event page at least one hour before the meeting so the clerk can call on you.</p>
        <p>If the stream fails, the meeting continues in person. Recordings are posted under <a href="videos.html">Videos and Recordings</a> after the meeting.</p></section>
      <section id="comment-s" aria-labelledby="comment"><h2 id="comment">Public Comment</h2>
        <p>The Council takes public comment near the start of every meeting on any item within its authority and again before voting on individual agenda items.</p>
        <ul><li>Each speaker has three minutes. The Chair may adjust the time when many people wish to speak.</li><li>State your name and, if you wish, the city or organization you represent.</li><li>Written comments can be emailed to the clerk until noon the day before the meeting and are entered into the record.</li><li>Comments are directed to the Chair, not to individual members or staff.</li></ul></section>
      <section id="rules-s" aria-labelledby="rules"><h2 id="rules">Rules and Decorum</h2>
        <p>Meetings run under the Council's bylaws and Robert's Rules of Order.</p>
        <ul class="rules">{''.join(f'<li>{CHECK}<span>{r}</span></li>' for r in RULES)}</ul>
        <p style="margin-top:1rem;font-size:.9rem;color:var(--ink-2)">Rules to be confirmed against the adopted bylaws and public participation plan.</p></section>
      <section id="access-s" aria-labelledby="access"><h2 id="access">Accessibility and Language</h2>
        <p>The Council Chambers are wheelchair accessible, with accessible parking and restrooms. Assistive listening devices are available at the clerk's desk.</p>
        <div class="callout"><b>Need an accommodation?</b>Contact the Council at least three business days before the meeting for sign language interpretation, materials in alternative formats, or other accommodations under the Americans with Disabilities Act. Call 727-570-5151 or email info@tbrpc.org. Florida Relay: 711.</div>
        <p>Spanish interpretation is available on request with the same notice. Agendas can be translated through the language selector on this site.</p>
        <p style="margin-top:1rem;font-size:.9rem;color:var(--ink-2)">Notice period, relay, and language details to be confirmed with the Council.</p></section>
      <section id="materials-s" aria-labelledby="materials"><h2 id="materials">Agendas, Minutes and Recordings</h2>
        <ul><li><b>Agendas and packets</b> post at least seven days before each meeting in the <a href="#">Meeting Materials Library</a>.</li><li><b>Minutes</b> are approved at the following meeting and posted the same week.</li><li><b>Recordings</b> post within two business days under <a href="videos.html">Videos and Recordings</a>, with captions.</li></ul>
        <p style="margin-top:1rem;font-size:.9rem;color:var(--ink-2)">Posting times and captioning to be confirmed with staff.</p></section>
      <section id="records-s" aria-labelledby="records"><h2 id="records">Public Records</h2>
        <p>The Council's records are public under Chapter 119, Florida Statutes. Most are online. For anything else, submit a request to the Records Custodian; there is no fee for routine requests, and extensive requests are charged at the statutory rate.</p>
        <p><a class="btn btn-outline" href="#">Request a Public Record</a></p></section>
    </div>
  </div>
"""
ATTEND = onpage_to_doc(ATTEND)
ATT_SCRIPT = r"""<script>
  const links=[...document.querySelectorAll('.onpage a')], secs=links.map(a=>document.getElementById(a.getAttribute('href').slice(1)+'-s'));
  const io=new IntersectionObserver(es=>{ es.forEach(e=>{ if(e.isIntersecting){ const i=secs.indexOf(e.target); links.forEach((l,j)=>l.setAttribute('aria-current',j===i?'true':'false')); } }); },{rootMargin:'-20% 0px -70% 0px'});
  secs.forEach(s=>s&&io.observe(s));
</script>"""
(OUT/'attend.html').write_text(page('How to Attend a Meeting | TBRPC Concept B', 'Concept B, How to Attend a Meeting: modeled on suncoasttpa.org/how-to-attend-a-meeting. Times, notice periods, and rules are drafts to be confirmed against the bylaws.', ATT_CSS, ATTEND, '', gov_sub('How to Attend')))
print('built members + guides + leadership + in-the-news + attend')

# ============================================================ MEETING SPACE
MS_CSS = PAGE_HEAD_CSS + r"""
  .gallery{display:grid;grid-template-columns:2fr 1fr;grid-template-rows:1fr 1fr;gap:.75rem;margin-top:1.5rem}
  .gallery img{width:100%;height:100%;object-fit:cover;border-radius:8px}
  .gallery img:first-child{grid-row:1/3}
  @media (max-width:760px){.gallery{grid-template-columns:1fr;grid-template-rows:auto}.gallery img:first-child{grid-row:auto}}
  .specs{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;list-style:none;margin:2rem 0 0;padding:0}
  .specs li{border-top:3px solid var(--sun);padding-top:.6rem}
  .specs b{display:block;font-size:1.6rem;font-weight:700;color:var(--night);line-height:1.1}
  .specs span{font-size:.92rem;color:var(--ink-2)}
  @media (max-width:760px){.specs{grid-template-columns:1fr 1fr}}
  .incl{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:start}
  .incl ul{list-style:none;margin:0;padding:0}
  .incl li{display:grid;grid-template-columns:24px 1fr;gap:.6rem;padding-top:.45rem;padding-bottom:.45rem;align-items:start}
  .incl svg{width:22px;height:22px;color:var(--teal)}
  @media (max-width:760px){.incl{grid-template-columns:1fr}}
  .rates{width:100%;border-collapse:collapse;margin-top:1rem;font-size:.97rem}
  .rates th,.rates td{text-align:left;padding:.7rem .5rem;border-bottom:1px solid var(--line)}
  .rates th{font-size:.85rem;color:var(--ink-2);font-weight:700}
  .rates td:last-child,.rates th:last-child{text-align:right}
  .form-band{background:var(--mist)}
  .reqform{display:grid;grid-template-columns:1fr 1fr;gap:1rem 1.25rem;max-width:860px}
  .reqform .full{grid-column:1/-1}
  .reqform label{display:block;font-weight:600;font-size:.95rem;margin-bottom:.3rem;color:var(--night)}
  .reqform input,.reqform select,.reqform textarea{width:100%;min-height:48px;padding:.6rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff;color:var(--ink)}
  .reqform textarea{min-height:120px}
  .reqform input:focus,.reqform select:focus,.reqform textarea:focus{outline:none;box-shadow:var(--focus)}
  .reqform fieldset{border:0;padding:0;margin:0;grid-column:1/-1}
  .reqform legend{font-weight:600;margin-bottom:.4rem;color:var(--night)}
  .chk{display:grid;grid-template-columns:repeat(3,1fr);gap:.4rem 1rem}
  .chk label{display:flex;gap:.5rem;align-items:center;font-weight:500;margin:0}
  .chk input{width:20px;height:20px;min-height:0;margin:0}
  .hint{font-size:.85rem;color:var(--ink-2);margin:.25rem 0 0}
  .ok{display:none;background:var(--night);color:#fff;padding:1.25rem 1.5rem;border-radius:8px;max-width:860px}
  .ok[data-show="true"]{display:block}
  @media (max-width:640px){.reqform{grid-template-columns:1fr}.chk{grid-template-columns:1fr}}
"""
INCL=['Seating for up to 75, in theater, classroom, boardroom, or banquet layouts','Two 85-inch displays and a projector with HDMI and wireless casting','Hybrid meeting system with ceiling microphones and a room camera, ready for Teams or Zoom','Podium with microphone and a wireless handheld','High-speed Wi-Fi for all attendees','Catering prep area with refrigerator and counter space','Free parking directly in front of the building','Staff on site to set up and troubleshoot']
MEETING = f"""
  {page_head('Reserve the Council Chambers','A meeting room in Pinellas Park, equipped for public meetings and hybrid events. Available to member governments, public agencies, and nonprofits at low cost and to other organizations at a standard rate.',("About",None),("Meeting Space",None))}
  <div class="wrap">
    <div class="gallery"><img src="img/summit.jpg" alt="The Council chambers set up with round tables for a large meeting" width="1000" height="667"><img src="img/council.jpg" alt="A group photo in the Council Chambers" width="900" height="594"><img src="img/img9079.jpg" alt="A staffed information table with displays" width="700" height="462"></div>
    <ul class="specs"><li><b>75</b><span>Seats, theater style</span></li><li><b>40</b><span>Seats, classroom style</span></li><li><b>24</b><span>Seats, boardroom style</span></li><li><b>1,800</b><span>Square feet (to be confirmed)</span></li></ul>
  </div>
  <section class="band" aria-labelledby="incl-h"><div class="wrap incl">
    <div><h2 id="incl-h">What's Included</h2><p style="color:var(--ink-2);margin-top:.75rem">Equipment, on-site services, and parking.</p></div>
    <ul>{''.join(f'<li>{CHECK}<span>{i}</span></li>' for i in INCL)}</ul>
  </div></section>
  <section class="band" style="padding-top:0" aria-labelledby="rates-h"><div class="wrap">
    <h2 id="rates-h">Rates and Availability</h2>
    <table class="rates"><thead><tr><th>Who</th><th>Half day (up to 4 hrs)</th><th>Full day</th></tr></thead><tbody>
      <tr><td>Member governments and Council committees</td><td>No charge</td><td>No charge</td></tr>
      <tr><td>Public agencies and nonprofits</td><td>$150</td><td>$250</td></tr>
      <tr><td>Businesses and other organizations</td><td>$300</td><td>$500</td></tr>
    </tbody></table>
    <p class="hint">Rates shown are placeholders for the prototype. Available weekdays 8:00 a.m. to 5:00 p.m.; evenings and weekends by arrangement. Council and committee meetings take priority on their scheduled dates.</p>
  </div></section>
  <section class="band form-band" aria-labelledby="form-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="form-h">Request a Reservation</h2><p>Tell us about your meeting and we will confirm availability within two business days. Nothing is booked until you hear from us.</p></div></div>
    <form class="reqform" id="msform" novalidate>
      <div><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div><label for="f-org">Organization</label><input id="f-org" name="org" autocomplete="organization" required></div>
      <div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div><label for="f-type">Organization type</label><select id="f-type" name="type"><option>Member government</option><option>Public agency</option><option>Nonprofit</option><option>Business or other</option></select></div>
      <div><label for="f-att">Expected attendance</label><input id="f-att" name="attendance" type="number" min="1" max="75"></div>
      <div><label for="f-date">Preferred date</label><input id="f-date" name="date" type="date" required></div>
      <div><label for="f-time">Time</label><select id="f-time" name="time"><option>Morning (8 a.m. to noon)</option><option>Afternoon (1 to 5 p.m.)</option><option>Full day</option><option>Evening (by arrangement)</option></select></div>
      <div><label for="f-alt">Alternate date</label><input id="f-alt" name="alt" type="date"></div>
      <div><label for="f-layout">Room layout</label><select id="f-layout" name="layout"><option>Theater</option><option>Classroom</option><option>Boardroom</option><option>Banquet rounds</option><option>Not sure yet</option></select></div>
      <fieldset><legend>What will you need?</legend><div class="chk">
        <label><input type="checkbox" name="need" value="hybrid">Hybrid streaming</label><label><input type="checkbox" name="need" value="display">Displays and projector</label><label><input type="checkbox" name="need" value="podium">Podium and microphones</label><label><input type="checkbox" name="need" value="catering">Catering prep area</label><label><input type="checkbox" name="need" value="recording">Meeting recording</label><label><input type="checkbox" name="need" value="access">Accessibility accommodations</label>
      </div></fieldset>
      <div class="full"><label for="f-about">Tell us about the meeting</label><textarea id="f-about" name="about" placeholder="Purpose, agenda, whether it is open to the public, anything else we should know"></textarea></div>
      <div class="full"><button class="btn btn-dark" type="submit">Send Reservation Request</button><p class="hint">We reply within two business days. By submitting, you agree to the room use guidelines, which we will send with your confirmation.</p></div>
    </form>
    <div class="ok" id="msok" role="status" aria-live="polite"><b>Request received.</b> We will check the calendar and email you within two business days. If you need an answer sooner, call 727-570-5151.</div>
  </div></section>
"""
MS_SCRIPT = r"""<script>
  const f=document.getElementById('msform'); f.addEventListener('submit',e=>{ e.preventDefault(); if(!f.reportValidity()) return; f.hidden=true; document.getElementById('msok').dataset.show='true'; document.getElementById('msok').focus(); });
</script>"""
(OUT/'meeting-space.html').write_text(page('Reserve the Council Chambers | TBRPC Concept B', 'Concept B, Meeting Space page: modeled on migcom.com/meeting-space. Capacity, equipment, and rates are placeholders; the form is a working prototype that would connect to Gravity Forms.', MS_CSS, MEETING+MS_SCRIPT, '', about_sub('Meeting Space')))

# ============================================================ MEMBERSHIP BENEFITS
MB_CSS = PAGE_HEAD_CSS + r"""
  .mb-roi{background:var(--night);color:#fff;padding:3.5rem 0}
  .mb-roi .wrap{display:grid;gap:2rem}
  .mb-stats{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1.5rem 2rem}
  .mb-stats li{border-top:2px solid rgba(255,255,255,.25);padding-top:.8rem}
  .mb-stats b{display:block;font-size:clamp(1.8rem,3vw,2.4rem);font-weight:800;letter-spacing:-.02em;color:#fff;line-height:1.1}
  .mb-stats span{display:block;margin-top:.35rem;color:#C9D9DE;font-size:.95rem;line-height:1.45}
  .mb-roi .mb-note{grid-column:1/-1;font-size:.85rem;color:#A9C0C7;margin:0}
  .mb-unlock{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:3.5rem;align-items:start}
  .mb-unlock h2{margin:0 0 .75rem}
  .mb-unlock>div>p{color:var(--ink-2);font-size:1.05rem;line-height:1.6}
  .mb-checks{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:1.1rem 2rem}
  .mb-checks li{display:grid;grid-template-columns:28px minmax(0,1fr);gap:.75rem;align-items:start;line-height:1.5}
  .mb-checks svg{width:24px;height:24px;color:var(--teal);margin-top:.1rem}
  .mb-checks b{color:var(--night)}
  .mb-value{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:3.5rem;align-items:start}
  .mb-value h2{margin:0 0 .75rem}
  .mb-value>div>p{color:var(--ink-2);font-size:1.05rem;line-height:1.6}
  .mb-tbl{width:100%;border-collapse:collapse;font-size:.97rem;background:#fff}
  .mb-tbl th,.mb-tbl td{text-align:left;padding:.75rem .6rem;border-bottom:1px solid var(--line);vertical-align:top}
  .mb-tbl th{font-size:.82rem;color:var(--ink-2);background:#F7FAFB}
  .mb-tbl td:nth-child(2),.mb-tbl td:nth-child(3),.mb-tbl th:nth-child(2),.mb-tbl th:nth-child(3){text-align:right;white-space:nowrap}
  .mb-tbl td:nth-child(3){font-weight:700;color:var(--teal)}
  .mb-tbl tfoot td{font-weight:800;color:var(--night);border-bottom:0;border-top:2px solid var(--night)}
  .mb-progs-head{padding-top:3.5rem;padding-bottom:1.5rem}
  .mb-progs-head h2{margin:0 0 .5rem}
  .mb-progs-head p{color:var(--ink-2);font-size:1.05rem;margin:0 0 1.25rem}
  .mb-jump{display:flex;flex-wrap:wrap;gap:.5rem;list-style:none;margin:0;padding:0}
  .mb-jump a{display:inline-block;padding:.5rem .95rem;border-radius:999px;border:1.5px solid var(--line);text-decoration:none;font-weight:600;font-size:.92rem;color:var(--night)}
  .mb-jump a:hover{border-color:var(--night)}
  .mb-prog{padding:3.5rem 0}
  .mb-prog .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:3.5rem;align-items:start}
  .mb-eyebrow{font-weight:800;font-size:.9rem;letter-spacing:.06em;text-transform:uppercase;margin:0 0 .6rem}
  .mb-prog h3{font-family:var(--serif);font-weight:700;font-size:clamp(1.7rem,3vw,2.5rem);line-height:1.15;margin:0 0 1.1rem;color:inherit}
  .mb-prog .txt p{color:var(--ink);font-size:1.05rem;line-height:1.65;margin:0 0 1rem}
  .mb-prog details{margin-top:1.25rem}
  .mb-prog summary{display:inline-flex;align-items:center;gap:.6rem;padding:.75rem 1.3rem;color:#fff;font-weight:700;cursor:pointer;list-style:none;border-radius:2px;box-shadow:0 2px 6px rgba(0,0,0,.15)}
  .mb-prog summary::-webkit-details-marker{display:none}
  .mb-prog summary:focus-visible{outline:3px solid var(--sun);outline-offset:3px}
  .mb-prog summary::after{content:"+" / "";font-size:1.4rem;line-height:1;font-weight:400}
  .mb-prog details[open] summary::after{content:"\2212" / ""}
  .mb-prog details ul{margin:1.1rem 0 0;padding-left:1.2rem}
  .mb-prog details li{margin:.45rem 0;line-height:1.55}
  .mb-prog figure{margin:0}
  .mb-prog figure img{width:100%;aspect-ratio:3/2;object-fit:cover;display:block}
  .mb-prog figcaption{font-style:italic;font-size:.92rem;color:var(--ink-2);margin-top:.75rem;line-height:1.5}
  .mb-prog figcaption a{font-style:normal;font-weight:700}
  .quote{background:var(--night);color:#fff}
  .quote blockquote{margin:0;font-size:clamp(1.3rem,2.2vw,1.8rem);font-weight:600;line-height:1.4;max-width:none;letter-spacing:-.01em}
  .quote cite{display:block;font-style:normal;color:#C9D9DE;margin-top:1rem;font-size:1rem}
  .dues{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:start}
  .dues table{width:100%;border-collapse:collapse;font-size:.97rem}
  .dues th,.dues td{text-align:left;padding:.65rem .5rem;border-bottom:1px solid var(--line)}
  .dues th{font-size:.85rem;color:var(--ink-2)}
  .dues td:last-child{text-align:right;font-weight:600}
  .steps2{list-style:none;counter-reset:s;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .steps2 li{counter-increment:s;border-top:3px solid var(--sun);padding-top:.75rem}
  .steps2 li::before{content:"Step " counter(s);display:block;font-size:.8rem;font-weight:700;color:var(--teal);letter-spacing:.04em;text-transform:uppercase}
  .steps2 b{display:block;color:var(--night);font-size:1.05rem;margin:.25rem 0}
  .steps2 span{color:var(--ink-2);font-size:.95rem}
  .mb-who{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.25rem}
  .mb-who>div{background:var(--mist);border-radius:8px;padding:1.5rem 1.6rem}
  .mb-who h3{font-size:1.2rem;color:var(--night);margin:0 0 .5rem}
  .mb-who p{margin:0;color:var(--ink);line-height:1.6}
  .mb-svc{list-style:none;margin:1.25rem 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.1rem 2rem;border-top:1px solid var(--line)}
  .mb-svc li{padding:.65rem 0;border-bottom:1px solid var(--line);font-weight:600;color:var(--night)}
  .mb-unlock>div>p.mb-more,.mb-more{font-family:var(--serif);font-weight:700;font-size:clamp(1.2rem,1.8vw,1.45rem);color:var(--teal);margin:0 0 1rem;line-height:1.4}
  .mb-connect{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.25rem}
  .mb-connect>div{border:1px solid var(--line);border-radius:8px;padding:1.5rem 1.6rem;display:flex;flex-direction:column;gap:.6rem}
  .mb-connect h2{font-size:1.35rem;margin:0}
  .mb-connect p{margin:0;color:var(--ink-2);line-height:1.6}
  .mb-connect .btn{align-self:flex-start;margin-top:.4rem}
  @media (max-width:900px){.mb-roi .wrap,.mb-unlock,.mb-value,.mb-prog .wrap,.dues{grid-template-columns:1fr;gap:2rem}.mb-checks{grid-template-columns:1fr}.mb-svc,.mb-stats{grid-template-columns:1fr 1fr}}
  @media (max-width:700px){.mb-who,.mb-connect{grid-template-columns:1fr}}
  @media (max-width:480px){.mb-svc{grid-template-columns:1fr}}
  @media (max-width:760px){.steps2{grid-template-columns:1fr}}
  @media (max-width:480px){.mb-stats{grid-template-columns:1fr}.mb-tbl thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}.mb-tbl tr{display:grid;grid-template-columns:1fr 1fr;column-gap:1rem;border-bottom:1px solid var(--line);padding:.75rem 0}.mb-tbl td{border:0;padding:.15rem 0;text-align:left!important;white-space:normal!important}.mb-tbl td:first-child{grid-column:1/-1;font-weight:700;color:var(--night);padding-bottom:.4rem}.mb-tbl td[data-label]::before{content:attr(data-label);display:block;font-size:.78rem;font-weight:600;color:var(--ink-2)}}
"""
MB_CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/></svg>'
MB_UNLOCKS = [
 ('A vote on regional decisions.', 'Your elected representative votes on the Council’s decisions and the positions the Council takes with the state and federal government.'),
 ('Staff expertise without a procurement.', 'Planning, GIS, economic analysis, grant writing, and 3D visualization from Council staff.'),
 ('Help qualifying for state and federal funding.', 'Vulnerability assessments, hazard mitigation planning, and the regional economic strategy that many funding programs require.'),
 ('Grant writing and administration.', 'Help finding, writing, and managing the grants that pay for local projects.'),
 ('Regional data.', 'GIS layers, the Regional GeoHub, indicators, and custom data pulls for grant applications and comprehensive plan updates.'),
 ('Coordination before and after disasters.', 'Hurricane exercises, the Local Emergency Planning Committee, and recovery coordination across the region.'),
 ('Training, events, and recognition.', 'Workshops for local staff, the Regional Resiliency Summit the Council hosts each year, and the Future of the Region Awards.'),
 ('Meeting space.', 'Use of the Council Chambers for public meetings and hybrid events.'),
]
MB_SERVICES = ['Comprehensive and strategic planning', 'Meeting facilitation and visioning workshops', 'Community surveys and public engagement',
 'Redevelopment and corridor plans', 'Economic and fiscal impact analysis', 'GIS mapping and custom data',
 '3D models and augmented reality', 'Grant writing and administration', 'Hazard mitigation and vulnerability assessments']
MB_VALUE = [
 ('Vulnerability assessment for a coastal city', '$150,000', '$0 local cost'),
 ('Economic impact analysis', '$40,000', '$12,000'),
 ('3D flythrough of a redevelopment plan', '$60,000', '$18,000'),
 ('Custom GIS maps and data for a grant application', '$5,000', 'Included'),
 ('Public meeting in the Council Chambers', '$1,200', 'Included'),
]
MB_PROGS = [
 ('resiliency', 'Resiliency Planning', '#E7F1F2', '#185568', 'Keeping Members Eligible for State Resilience Funding',
  ['Florida’s Resilient Florida grant program funds projects identified in vulnerability assessments that meet state law. The Council prepares those assessments with its members and keeps the data in one regional format, so a county and its cities plan from the same picture.'],
  ['Vulnerability assessments that meet Section 380.093, Florida Statutes', 'Work alongside neighboring governments in the Tampa Bay Regional Resiliency Coalition', 'The Resilience Roadmap of adaptation projects across the region', 'The Regional Resiliency Summit the Council hosts each year'],
  'flooding.jpg', 'In 2025 the Council completed vulnerability assessments with Hernando County and the City of Brooksville, and with Citrus County and the City of Inverness.', [('Hernando County assessment', 'project-2025-hernando-vulnerability-assessment.html'), ('Citrus County assessment', 'project-2025-citrus-vulnerability-assessment.html')]),
 ('emergency', 'Emergency Management', '#FBF0E4', '#8A4512', 'Plans That Keep Members Eligible for Federal Mitigation Grants',
  ['A FEMA-approved hazard mitigation plan is a condition of most federal mitigation grants. The Council helps counties update their Local Mitigation Strategies, writes disaster planning guides, and runs exercises that test plans.'],
  ['Technical help for county Local Mitigation Strategy updates', 'Disaster planning guides for residents, updated each year', 'Project Phoenix hurricane exercises for emergency management agencies and small businesses', 'The Local Emergency Planning Committee for hazardous materials planning'],
  'phoenix.jpg', 'The Council supports county Local Mitigation Strategy working groups, including the 2025 Citrus County update, and produces annual disaster planning guides for Citrus, Hernando, and Manatee counties.', [('Local Mitigation Strategies', 'project-local-mitigation-strategy-updates.html'), ('Disaster planning guides', 'project-annual-disaster-planning-guides.html')]),
 ('environment', 'Environmental Planning', '#E9F2EA', '#2D5E37', 'Shared Environmental Programs Across Six Counties',
  ['The Council coordinates members’ work on stormwater education, air quality, tree canopy, and the coast.'],
  ['Stormwater education programs that local governments can use for public outreach', 'The Agency on Bay and Coastal Management, a forum for agencies working on the bay', 'Clean Air Tampa Bay and the regional climate action plan', 'Regional tree canopy data and guidance'],
  'seagrass.jpg', 'Each year the Council leads Stormwater Stewardship Month with local governments across the region.', [('Stormwater Stewardship Month', 'project-stormwater-stewardship-month.html')]),
 ('economy', 'Economic Development', '#E8EFF8', '#1F4A80', 'Access to Federal Economic Development Funding for the Region',
  ['As the region’s Economic Development District, the Council maintains the Comprehensive Economic Development Strategy that U.S. Economic Development Administration grants rely on, and it prepares economic and fiscal analysis for members.'],
  ['Help shaping projects to fit the regional economic strategy that EDA grants rely on', 'Economic and fiscal impact analysis', 'Industrial land and workforce studies', 'The Data Center Resource Hub for local governments'],
  'cover-trails.jpg', 'The Council prepared industrial land strategies for Hernando and Pasco counties, and an economic analysis of multi-use trails in Hillsborough County.', [('Industrial land strategies', 'project-industrial-land-hernando-pasco.html'), ('Trails analysis', 'project-hillsborough-trails-economic-analysis.html')]),
 ('data', 'Data & Technology', '#F0ECF6', '#55377F', 'Shared Regional Data and Plans Residents Can See', ['The Council maintains authoritative regional GIS layers and indicators, so member staff do not have to build them from scratch for every plan or application.', '3D models, augmented reality, and StoryMaps turn plans into something residents can explore, which makes public meetings more productive and decisions easier to explain.'], ['The Regional GeoHub of GIS layers and downloads', 'Custom maps and data pulls for grants and comprehensive plans', 'The Regional GIS Data and Technology Group for local GIS staff', '3D flythroughs and augmented reality models of plans and redevelopment', 'StoryMaps and dashboards for public engagement'], 'map.jpg', 'The Regional GeoHub gives every member government the same regional GIS data, free to download. For the City of Clearwater, the Council built a 3D flythrough and augmented reality model of downtown redevelopment.', [('Regional GeoHub', 'project-regional-geohub-refresh.html'), ('Regional Information Center', 'project-tbric.html'), ('Visualizing Downtown Clearwater', 'project-visualizing-downtown-clearwater.html')]),
]
def _mb_prog(key, name, bg, fg, statement, paras, gets, img, cap, links):
    lk = ' '.join(f'<a href="{h}" style="color:{fg}">{t} <span aria-hidden="true">→</span></a>' for t, h in links)
    return (f'<section class="mb-prog" id="mb-{key}" style="background:{bg}" aria-labelledby="mb-{key}-h"><div class="wrap">'
            f'<div class="txt" style="color:{fg}"><p class="mb-eyebrow">{name}</p><h3 id="mb-{key}-h">{statement}</h3>{"".join(f"<p>{x}</p>" for x in paras)}'
            f'<details><summary style="background:{fg}">What Members Get</summary><ul>{"".join(f"<li>{g}</li>" for g in gets)}</ul></details></div>'
            f'<figure><img src="img/{img}" alt="" width="900" height="600" loading="lazy"><figcaption>{cap} {lk}</figcaption></figure></div></section>')
MEMBERSHIP = f"""
  {page_head('Membership Benefits',"Counties and cities in the Tampa Bay region join the Council and appoint elected officials to represent them. Membership gives a local government a vote on regional decisions and access to the Council’s staff specialists.",("Governance","governance.html"),("Membership Benefits",None))}
  <section class="mb-roi" aria-labelledby="roi-h"><div class="wrap">
    <h2 id="roi-h" class="visually-hidden">Membership at a Glance</h2>
    <ul class="mb-stats">
      <li><b>$12.4M</b><span>In grants secured for member projects</span></li>
      <li><b>41</b><span>Projects completed for member governments</span></li>
      <li><b>29</b><span>Member governments sharing the cost of regional work</span></li>
      <li><b>6,800</b><span>Hours of staff technical assistance</span></li>
    </ul>
    <p class="mb-note">Illustrative values for the prototype. Final figures will be calculated each year from the Council’s audited financial statements and annual report.</p>
  </div></section>
  <section class="band" aria-labelledby="who-h"><div class="wrap">
    <div class="sec-head"><h2 id="who-h">Who Benefits From Membership</h2></div>
    <div class="mb-who">
      <div><h3>Elected Officials on the Council</h3><p>Members appointed to the Council take part in its decisions and shape the positions the region takes with the state and federal government.</p></div>
      <div><h3>Local Government Staff</h3><p>Planners, emergency managers, engineers, and managers get training, data, peer networks, and direct help from Council specialists, from grant applications to hazard plans.</p></div>
    </div>
  </div></section>
  <section class="band" aria-labelledby="unlock-h"><div class="wrap mb-unlock">
    <div><h2 id="unlock-h">What Membership Includes</h2><p class="mb-more">Services are tailored to each member community.</p><p>Membership connects a city or county to its neighbors and to a staff of planners, emergency managers, economists, and GIS analysts who work for all of them.</p></div>
    <ul class="mb-checks">{''.join(f'<li>{MB_CHECK}<span><b>{t}</b> {d}</span></li>' for t, d in MB_UNLOCKS)}</ul>
  </div></section>
  <section class="band" style="padding-top:0" aria-labelledby="value-h"><div class="wrap mb-value">
    <div><h2 id="value-h">What Services Cost Members</h2><p>Members get Council services at cost or through grants the Council brings to the region. The table compares typical market costs with member costs.</p><p class="hint" style="font-size:.88rem">Illustrative values. Market costs and member costs to be confirmed by staff.</p></div>
    <table class="mb-tbl"><thead><tr><th>Service</th><th>Typical Market Cost</th><th>Member Cost</th></tr></thead><tbody>
      {''.join(f'<tr><td>{a}</td><td data-label="Typical market cost">{b}</td><td data-label="Member cost">{c}</td></tr>' for a, b, c in MB_VALUE)}
    </tbody></table>
  </div>
  <div class="wrap" style="margin-top:3rem"><h3 style="font-size:1.25rem;color:var(--night);margin:0">Services at Member Rates</h3>
    <ul class="mb-svc">{''.join(f'<li>{x}</li>' for x in MB_SERVICES)}</ul>
    <p style="margin:1.25rem 0 0"><a href="services.html">See all services <span aria-hidden="true">→</span></a></p></div>
  </section>
  <div class="wrap mb-progs-head" id="programs"><h2>Benefits by Program</h2><p>What each Council program provides to members.</p>
    <ul class="mb-jump" aria-label="Jump to a program">{''.join(f'<li><a href="#mb-{x[0]}">{x[1]}</a></li>' for x in MB_PROGS)}</ul></div>
  {''.join(_mb_prog(*x) for x in MB_PROGS)}
  <section class="band quote" aria-label="Member perspective"><div class="wrap">
    <blockquote>“For a city our size, the Council is our planning department for anything that crosses the county line.”<cite>Placeholder quote. To be replaced with a member official’s own words.</cite></blockquote>
  </div></section>
  <section class="band" aria-label="Connect with the Council"><div class="wrap mb-connect">
    <div><h2>Contact the Board Liaison</h2><p>Maria Robles, the Council’s Manager of Administration and Public Information and its board liaison, can answer questions, take service requests, and connect your staff with the right specialist.</p><p>727-570-5151 ext. 11 · maria@tbrpc.org</p><a class="btn btn-dark" href="contact.html">Make a Request</a></div>
    <div><h2>Stay Informed</h2><p>Get legislative updates, grant opportunities, events, regional data, and new services in your inbox, and follow the Council on social media.</p><a class="btn btn-outline" href="subscribe.html">Subscribe to Updates</a></div>
  </div></section>
  <section class="band" style="padding-top:0" aria-labelledby="join-h"><div class="wrap">
    <div class="sec-head"><h2 id="join-h">How to Join</h2></div>
    <ol class="steps2">
      <li><b>Talk to Us</b><span>The Executive Director will meet with your council or commission to walk through benefits and the appointment process.</span></li>
      <li><b>Adopt a Resolution</b><span>Your governing body adopts a resolution to join and names its representative and an alternate. We provide a model resolution.</span></li>
      <li><b>Take Your Seat</b><span>Your representative is seated at the next Council meeting and your staff get access to member services the same week.</span></li>
    </ol>
    <p class="hint" style="font-size:.9rem;color:var(--ink-2);margin-top:1.25rem">Joining steps are illustrative and will be confirmed against the Council’s bylaws and governing documents.</p>
    <p style="margin-top:1.5rem"><a class="btn btn-dark" href="contact.html">Request a Membership Conversation</a> <a class="btn btn-outline" href="members.html" style="margin-left:.5rem">See Current Members</a></p>
  </div></section>
"""
(OUT/'membership.html').write_text(page('Membership Benefits | TBRPC Concept B', 'Concept B, Membership Benefits page: value statement and member benefits modeled on iedconline.org/pages/member-benefits and Centralina’s membership flyer; program bands modeled on bloomberg.org/annualreport/all-programs. Return on investment figures, market costs, dues, and the quote are placeholders.', MB_CSS, MEMBERSHIP, '', gov_sub('Membership Benefits')))

# ============================================================ SERVICES
SV_CSS = PAGE_HEAD_CSS + r"""
  .svc-jump{display:flex;gap:.4rem;flex-wrap:wrap;list-style:none;margin:1.5rem 0 0;padding:0}
  .svc-jump a{display:inline-block;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:999px;color:var(--night);text-decoration:none;font-weight:600;font-size:.92rem}
  .svc-jump a:hover{border-color:var(--night)}
  .svc-cat{padding-top:2.5rem;padding-bottom:2.5rem;border-top:1px solid var(--line)}
  .svc-cat .wrap{display:grid;grid-template-columns:300px minmax(0,1fr);gap:3rem;align-items:start}
  .svc-cat h2{font-size:1.6rem}
  .svc-cat .lead{color:var(--ink-2);margin:.5rem 0 1rem}
  .svc-cat .lead-img{border-radius:8px;width:100%;aspect-ratio:4/3;object-fit:cover}
  .svc-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:1rem}
  .svc-list li{border:1px solid var(--line);border-radius:8px;padding:1rem 1.1rem}
  .svc-list b{display:block;color:var(--night);margin-bottom:.25rem}
  .svc-list span{color:var(--ink-2);font-size:.93rem}
  .svc-list .tools{display:block;margin-top:.5rem;font-size:.8rem;color:var(--teal);font-weight:600}
  @media (max-width:860px){.svc-cat .wrap{grid-template-columns:1fr}}
  @media (max-width:560px){.svc-list{grid-template-columns:1fr}}
  .how{background:var(--night);color:#fff}
  .how h2{color:#fff}
  .how .wrap{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
  .how p{color:#D5E4E8}
  .how ol{color:#fff;padding-left:1.2rem}
  .how li{margin:.5rem 0}
  .how a:not(.btn){color:#fff;text-decoration-color:rgba(255,255,255,.6)}
  @media (max-width:760px){.how .wrap{grid-template-columns:1fr}}
"""
SERVICES_DATA = [
 ('planning','Planning and Policy','resiliency.jpg','Long-range and comprehensive planning support for cities and counties, from policy drafting to public workshops.',[
   ('Comprehensive plan amendments and reviews','Drafting, data support, and the state-required regional review of local plan amendments.',''),
   ('Policy and plan development','Resiliency plans, adaptation plans, waterfront and corridor plans, special area studies.',''),
   ('Local mitigation strategy updates','Facilitation and documentation for county LMS working groups.',''),
   ('Community Rating System support','Cycle visit preparation and recertification documentation for NFIP communities.',''),
   ('Public engagement and facilitation','Workshops, charrettes, surveys, and stakeholder coordination, in person and online.',''),
   ('Developments of Regional Impact records','Historical DRI files and guidance on where to find current state records.','')]),
 ('analysis','Data, Analysis and Modeling','skyline.jpg','Economic, hazard, emissions, and demographic analysis for plans and grants.',[
   ('Economic and fiscal impact analysis','Jobs, output, and tax revenue for projects, events, trails, and policies.','REMI PI+, IMPLAN'),
   ('Hazard vulnerability assessments','Statewide Resilient Florida standard assessments of critical assets.','ArcGIS, NOAA SLR'),
   ('Greenhouse gas inventories and forecasts','Community and government operations inventories for climate action plans.','ICLEI ClearPath'),
   ('Demographic and market studies','Population, housing, and employment analysis for plans and grants.','Census API, BLS'),
   ('Scenario planning and 3D modeling','Alternative futures, build-out, and sea level rise scenarios, modeled and visualized.','SketchUp, Unreal Engine'),
   ('Regional indicators','Custom indicator sets drawn from the Indicators data pipeline.','')]),
 ('gis','GIS and Mapping','map.jpg','Regional GIS data, custom maps, and web map applications.',[
   ('GIS data analysis and mapping','Custom maps and spatial analysis for any planning question.','ArcGIS Pro, ArcGIS Online'),
   ('Web map and application development','Interactive maps, dashboards, and StoryMaps for public use.','ArcGIS Online, StoryMaps'),
   ('Regional GeoHub','Shared, maintained layers for all six counties, free to member governments.',''),
   ('Data collection and field mapping','Mobile data capture for inventories, canopy studies, and condition surveys.','')]),
 ('viz','Visualization and Civic Technology','clearwater.jpg','3D models, augmented reality, simulation, video, and design.',[
   ('3D flythroughs and renderings','Photorealistic models of proposed projects and districts.','Unreal Engine, Twinmotion'),
   ('Augmented reality','On-site AR so residents see a plan at full scale on the street.',''),
   ('Project Phoenix hurricane simulation','A scenario exercise built from real storm data for emergency managers.',''),
   ('Video and animation','Project films, explainers, and animated maps for public outreach.','Premiere Pro, After Effects'),
   ('Graphic design and branding','Reports, plan documents, logos, and campaign materials.','InDesign, Illustrator')]),
 ('em','Emergency Management Support','phoenix.jpg','A partner to county emergency managers since 1978.',[
   ('Hazardous materials planning','The LEPC’s plans, EPCRA compliance workshops, and facility outreach.',''),
   ('Disaster recovery grant coordination','Help identifying, applying for, and administering post-disaster funding.',''),
   ('Training and exercises','Tabletop and full-scale exercises, including Project Phoenix.',''),
   ('Post-disaster debriefs and reports','Structured lessons-learned sessions and the reports that come out of them.','')]),
 ('grants','Grants, Funding and Coordination','datacenter.jpg','Grant writing, funding programs, and regional coordination.',[
   ('Grant research and writing','Federal and state opportunities matched to member priorities, with application support.',''),
   ('Economic Development District services','CEDS alignment letters and EDA eligibility for member projects.',''),
   ('Stormwater education funding','Annual grants for public education on water quality.',''),
   ('Regional coordination and convening','Work groups, coalitions, and interlocal agreements facilitated by Council staff.',''),
   ('Meeting space','The Council Chambers for public meetings and hybrid events.','')]),
]
def svc_cat(key,title,img,lead,items):
    lis=''.join(f'<li><b>{n}</b><span>{d}</span>{f"<span class=\"tools\">{t}</span>" if t else ""}</li>' for n,d,t in items)
    return f'<section class="svc-cat" id="{key}" aria-labelledby="{key}-h"><div class="wrap"><div><h2 id="{key}-h">{title}</h2><p class="lead">{lead}</p><img class="lead-img" src="img/{img}" alt="" width="700" height="438" loading="lazy"></div><ul class="svc-list">{lis}</ul></div></section>'
SERVICES = f"""
  {page_head('Services','Services the Council provides to member governments, partners, and the public. Members can contract directly with the Council for any of these without a procurement process.',("What We Do",None),("Services",None))}
  <div class="wrap"><ul class="svc-jump" aria-label="Jump to a category">{''.join(f'<li><a href="#{k}">{t}</a></li>' for k,t,*_ in SERVICES_DATA)}</ul></div>
  <div style="margin-top:2rem">{''.join(svc_cat(*c) for c in SERVICES_DATA)}</div>
  <section class="band how" aria-labelledby="how-h"><div class="wrap">
    <div><h2 id="how-h">How to Request Help</h2><p style="margin-top:.75rem">Member governments and public agencies can contract directly with the Council. There is no procurement process and most projects start within a month.</p><ol><li>Tell us what you need.</li><li>We scope it with you and send a cost estimate at member rates.</li><li>Your governing body or manager approves a short work order.</li><li>Council staff join your team until it is done.</li></ol></div>
    <div><a class="btn btn-sun" href="#" style="font-size:1.05rem">Request Technical Assistance</a><p style="margin-top:1rem;font-size:.95rem">Or call Cara Woods Serra, Planning Director, at 727-570-5151 ext. 28.</p></div>
  </div></section>
"""
SV_SUB = [('All Services','services.html',True),('Resiliency Planning','#',False),('Emergency Management','#',False),('Environmental Planning','#',False),('Economic Development','#',False),('Data & Technology','program-data.html',False),('Projects','projects.html',False)]
NARROW_CSS = '\n  .narrow-page .wrap{max-width:1140px;width:calc(100% - 2*clamp(20px,5vw,72px));padding-left:0;padding-right:0;margin-left:auto;margin-right:auto;box-sizing:border-box}\n  .narrow-page .page-hero h1,.narrow-page .page-hero p{max-width:none}\n'
(OUT/'services.html').write_text(page('Services | TBRPC Concept B', 'Concept B, Services page: modeled on centralina.org/services. Service list drawn from the live Services page; tools and process details to be confirmed.', SV_CSS + NARROW_CSS, f'<div class="narrow-page">{SERVICES}</div>', '', SV_SUB))
print('built meeting-space + membership + services')

# ============================================================ VITAL SIGNS
VS_CSS = r"""
  body{background:var(--night);color:#fff}
  h2{color:#fff}
  a{color:#fff}
  .vh{padding-top:3.5rem;padding-bottom:1.5rem;display:grid;grid-template-columns:1fr;gap:1.5rem}
  .vh h1{font-size:clamp(2.4rem,5vw,4rem)}
  .vh p{color:#C9D9DE;max-width:40em;font-size:1.1rem;margin:.75rem 0 0}
  .vh .how{background:var(--night-2);border-radius:8px;padding:1.1rem 1.3rem;font-size:.95rem;color:#D5E4E8}
  .vh .how b{display:block;color:#fff;margin-bottom:.3rem}
  @media (max-width:860px){.vh{grid-template-columns:1fr}}
  .areas{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:1.5rem 0 0;padding:0}
  .areas a{display:inline-block;padding:.5rem 1rem;border:1.5px solid rgba(255,255,255,.4);border-radius:999px;color:#fff;text-decoration:none;font-weight:600;font-size:.92rem}
  .areas a:hover{border-color:#fff}
  .area{padding-top:2.5rem;padding-bottom:1rem;border-top:1px solid rgba(255,255,255,.12)}
  .area h2{font-size:1.6rem}
  .area .sec-head p{color:#B9CDD3}
  .area .src-note{font-size:.85rem;color:#8EA6AE;margin:.75rem 0 0}
  .area .src-note a{color:var(--teal-pale)}
  .tiles{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
  .tile-s{background:var(--night-2);border-radius:8px;padding:1.1rem 1.2rem 1rem;display:flex;flex-direction:column;gap:.2rem;min-height:190px}
  .tile-s .lbl{font-size:.9rem;color:#C9D9DE}
  .tile-s .val{font-size:2rem;font-weight:700;line-height:1.1;letter-spacing:-.02em;color:#fff}
  .tile-s .val small{font-size:.95rem;font-weight:500;color:#C9D9DE;margin-left:.25rem;letter-spacing:0}
  .tile-s .delta{font-size:.85rem;color:#C9D9DE;display:flex;align-items:center;gap:.35rem}
  .tile-s .delta svg{width:12px;height:12px}
  .tile-s svg.spark{width:100%;height:36px;margin-top:auto}
  .tile-s .src{font-size:.75rem;color:#8EA6AE}
  .tile-s .src a{color:#A9CBD1}
  @media (max-width:1000px){.tiles{grid-template-columns:repeat(2,1fr)}}
  @media (max-width:540px){.tiles{grid-template-columns:1fr}}
  .pipeline{background:var(--night-2);border-radius:12px;padding:2rem;margin-top:3rem}
  .pipeline ol{list-style:none;padding:0;margin:1rem 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;counter-reset:p}
  .pipeline li{counter-increment:p;border-top:2px solid var(--sun);padding-top:.6rem;font-size:.95rem;color:#D5E4E8}
  .pipeline li::before{content:counter(p);display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--sun);color:var(--ink);font-weight:800;font-size:.8rem;margin-right:.5rem}
  .pipeline li b{color:#fff}
  @media (max-width:760px){.pipeline ol{grid-template-columns:1fr}}
  .ceds{display:grid;grid-template-columns:1fr 1fr;gap:3rem;margin-top:3rem}
  .ceds ul{list-style:none;margin:0;padding:0}
  .ceds li{border-bottom:1px solid rgba(255,255,255,.15);padding-top:.7rem;padding-bottom:.7rem;display:grid;grid-template-columns:1fr auto;gap:1rem;font-size:.97rem}
  .ceds li span{color:#A9CBD1;font-size:.88rem}
  .ceds p{color:#C9D9DE}
  @media (max-width:760px){.ceds{grid-template-columns:1fr}}
"""
def tile2(label, value, unit, d, dtext, pts, src, href='#'):
    return tile(label, value, unit, d, dtext, pts, f'Source: <a href="{href}">{src}</a>')
AREAS = [
 ('economy','Economy and Competitiveness','How the region performs against its peers, drawn from the Tampa Bay Partnership’s State of the Region benchmarking and federal sources.',
  [tile2('Regional GDP','$245','B','up','+3.1% vs 2024',[178,184,190,187,196,205,214,221,228,234,240,245],'BEA via Tampa Bay Partnership State of the Region','https://stateoftheregion.com/wp-content/uploads/2026/02/SOR-Methodology-2026.pdf'),
   tile2('Median household income','$71.4','K','up','+2.4% vs 2024, below peer median',[55.1,56.3,57.9,59.4,60.2,62.8,65.1,67.3,68.9,69.6,70.2,71.4],'Census ACS via State of the Region','https://stateoftheregion.com/wp-content/uploads/2026/02/SOR-Methodology-2026.pdf'),
   tile2('Labor force participation','63.1','%','flat','Unchanged vs 2024',[61.0,61.2,61.5,61.9,60.8,61.6,62.2,62.7,62.9,63.0,63.1,63.1],'BLS LAUS via State of the Region','https://stateoftheregion.com/wp-content/uploads/2026/02/SOR-Methodology-2026.pdf'),
   tile2('Regional jobs','1.9','M','up','+2.1% vs 2025',[1.52,1.55,1.58,1.62,1.57,1.64,1.70,1.75,1.79,1.83,1.86,1.90],'FloridaCommerce LAUS API')],
  'Peer-region comparisons follow the <a href="https://stateoftheregion.com/wp-content/uploads/2026/02/SOR-Methodology-2026.pdf">State of the Region 2026 methodology</a> published by the Tampa Bay Partnership. Tracks CEDS Goal 1: a competitive, diversified economy.'),
 ('people','People and Housing','Population, age, and housing costs.',
  [tile2('Regional population','3.9','M','up','+1.2% vs 2025',[3.42,3.47,3.51,3.56,3.60,3.65,3.70,3.74,3.78,3.82,3.86,3.90],'Census Bureau Population Estimates API'),
   tile2('Cost-burdened renters','54','%','up','+2 pts vs 2022',[47,47,48,48,49,50,51,52,53,53,54,54],'Census ACS 5-year via API'),
   tile2('Median home price','$385','K','down','−1.8% vs 2025',[230,245,262,278,310,365,405,398,392,390,388,385],'Florida Realtors via State of the Region'),
   tile2('Residents 65 and older','22.6','%','up','+0.4 pts vs 2025',[19.8,20.1,20.4,20.7,21.0,21.3,21.6,21.8,22.0,22.2,22.4,22.6],'Census ACS 1-year via API')],
  'Tracks CEDS Goal 3: housing and quality of life that keep talent in the region.'),
 ('environment','Environment and Water','Seagrass, heat, tree canopy, and air quality.',
  [tile2('Tampa Bay seagrass','30.1','K acres','down','−6% vs 2022 survey',[25.1,26.3,28.0,29.6,32.9,40.6,41.7,40.6,39.0,34.3,32.0,30.1],'SWFWMD seagrass mapping'),
   tile2('Days above 90°F, Tampa','118','days','up','+11 vs 30-year average',[92,97,101,99,104,108,106,112,115,111,116,118],'NWS Tampa Bay via NOAA API'),
   tile2('Tree canopy, urban core','29','%','down','−2 pts vs 2016',[33,33,32,32,32,31,31,30,30,30,29,29],'TBRPC Regional Tree Canopy Study'),
   tile2('Ozone exceedance days','3','days','down','−2 vs 2024',[9,8,7,8,6,5,6,4,5,4,5,3],'EPA AirNow API')],
  'Tracks CEDS Goal 4 and the Regional Resiliency Action Plan’s natural systems goal.'),
 ('resilience','Resilience and Disaster Recovery','Exposure to storms and sea level rise and how recovery money is moving after the 2024 season.',
  [tile2('Sea level trend, St. Petersburg','+3.0','mm/yr','up','Rising; +9 in since 1947',[2.3,2.4,2.4,2.5,2.6,2.6,2.7,2.8,2.8,2.9,2.9,3.0],'NOAA Tides and Currents API'),
   tile2('FEMA Public Assistance obligated','$1.42','B','up','Debby, Helene, and Milton, six counties',[0,0.05,0.18,0.31,0.47,0.62,0.78,0.94,1.08,1.21,1.33,1.42],'OpenFEMA API'),
   tile2('Households approved for Individual Assistance','212','K','flat','Closed for 2024 declarations',[0,40,95,140,170,188,199,205,209,211,212,212],'OpenFEMA API'),
   tile2('Properties in the 1% floodplain','418','K','up','+6K after 2025 map updates',[388,390,392,395,398,401,404,407,410,412,415,418],'FEMA NFHL via GeoHub')],
  'Tracks the Regional Resiliency Action Plan and the CEDS resilience chapter. Recovery figures update as FEMA obligations post.'),
 ('transport','Transportation and Infrastructure','Commutes, transit, road safety, and freight.',
  [tile2('Mean commute time','28.4','min','up','+0.6 min vs 2024',[26.1,26.4,26.8,27.0,24.9,25.8,26.9,27.4,27.7,27.9,28.1,28.4],'Census ACS via API'),
   tile2('Transit ridership','18.2','M trips','up','+4% vs 2025',[22.1,21.8,21.0,19.4,11.2,13.6,15.0,16.1,16.9,17.4,17.7,18.2],'FTA National Transit Database'),
   tile2('Traffic fatalities','412','','down','−3% vs 2024',[355,362,370,385,402,431,448,440,429,424,420,412],'FDOT Signal Four Analytics'),
   tile2('Port Tampa Bay tonnage','35.1','M tons','up','+2% vs 2024',[37.0,36.5,35.2,34.8,32.1,33.0,33.8,34.2,34.6,34.5,34.8,35.1],'Port Tampa Bay annual report')],
  'Tracks CEDS Goal 2: infrastructure that supports growth.'),
]
# Table 16, Evaluation Framework for Regional Indicators, 2022 CEDS (p. 29). Goals = CEDS goal numbers it informs.
CEDS_IND = [
 ('Population','How many people live in the district.','REMI PI+',[8],'people'),
 ('Demographics','Age and makeup of the population.','REMI PI+',[5,8],'people'),
 ('Gross Regional Product','Total value of goods and services the region produces.','REMI PI+',[1],'economy'),
 ('Trade Balance','Exports minus imports for the regional economy.','REMI PI+ with TBRPC calculations',[2],'economy'),
 ('Regional Purchase Coefficient','Share of local demand met by businesses in the region.','REMI PI+',[2,3],'economy'),
 ('Annual Building Permits','New housing units permitted each year.','U.S. Census Bureau Building Permits Survey',[6,8],'people'),
 ('Employment by Major Industry','Jobs in each major industry.','REMI PI+',[1,5],'economy'),
 ('Employment by Occupation','Jobs in each occupation group.','REMI PI+',[5],'economy'),
 ('Average Wage by Occupation Cluster','What each occupation cluster pays.','BLS Occupational Employment and Wage Statistics',[5],'economy'),
 ('Average Annual Wage by Industry','What each industry pays.','REMI PI+',[1],'economy'),
 ('Income per Capita','Personal income per resident.','BEA Personal Income by County and Metropolitan Area',[8],'economy'),
 ('Industry Location Quotients','Which industries are concentrated here compared with the nation.','REMI PI+ with TBRPC calculations',[1,2],'economy'),
 ('Relative Housing Price','Home prices compared with incomes.','National Association of Realtors, using ACS and FHFA data',[8],'people'),
 ('Median Housing Rental Cost','Typical rent in the region.','HUD 50th percentile rent estimates',[8],'people'),
 ('Persons Living in Poverty','Share of residents below the poverty line.','Census Small Area Income and Poverty Estimates (SAIPE)',[3,8],'people'),
 ('ALICE Households','Households that work but cannot cover basic costs (Asset-Limited, Income-Constrained, Employed).','United For ALICE, Florida partner data',[3,8],'people'),
]
def _ceds_ind_cards():
    names = dict(enumerate(['Diversified Economy','Business Retention and Trade','Small and Disadvantaged Business','Partnerships','Skilled Workforce','Infrastructure and Land Use','Shared Data','Quality of Life','Natural Resources','Agriculture','Continuity and Recovery','Multimodal Transportation','Economic Resilience','Investment and Funding'], 1))
    out = ''
    for name, what, src, goals, area in CEDS_IND:
        gl = ''.join(f'<a class="cgoal" href="program-economy-edd.html#goals-h" title="CEDS Goal {g}: {names[g]}">Goal {g}</a>' for g in goals)
        out += f'<li><h3>{name}</h3><p>{what}</p><div class="cmeta"><span class="csrc">{src}</span><span class="cgoals">{gl}</span></div><a class="carea" href="#{area}">See in {"Economy" if area=="economy" else "People and Housing"}</a></li>'
    return out
CEDS_IND_HTML = f"""
  <section class="area ceds-ind" id="ceds" aria-labelledby="ceds-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="ceds-h">CEDS Indicators</h2><p>The 16 indicators the Tampa Bay Comprehensive Economic Development Strategy uses to measure the regional economy, coordinated with Florida’s other Economic Development Districts. Each one names its source and the CEDS goals it informs.</p></div><a href="program-economy-edd.html">About the CEDS</a></div>
    <ul class="cind">{_ceds_ind_cards()}</ul>
    <p class="hint">Source: Table 16, Evaluation Framework for Regional Indicators, 2022 CEDS (adopted October 10, 2022). Values are refreshed with each CEDS update.</p>
  </div></section>
"""
CEDS_IND_CSS = r"""
  .cind{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(280px,100%),1fr));gap:1rem}
  .cind li{background:#fff;border:1px solid var(--line);border-top:3px solid var(--teal);border-radius:8px;padding:1rem 1.1rem;display:flex;flex-direction:column;gap:.4rem}
  .cind h3{font-size:1.05rem;color:var(--night);margin:0}
  .cind p{margin:0;color:var(--ink-2);font-size:.93rem;line-height:1.45}
  .cmeta{display:flex;flex-wrap:wrap;gap:.4rem .6rem;align-items:center;margin-top:auto;padding-top:.4rem}
  .csrc{font-size:.8rem;color:var(--ink-2)}
  .cgoals{display:flex;gap:.3rem;flex-wrap:wrap}
  .cgoal{font-size:.75rem;font-weight:700;padding:.1rem .45rem;border-radius:3px;background:#FBEFD3;color:#5A4414;text-decoration:none}
  .cgoal:hover{background:var(--sun);color:var(--ink)}
  .carea{font-size:.85rem;font-weight:600}.cind .carea{color:#185568}.cind+.hint{margin-top:1rem}
"""
def area(key,title,desc,tiles,note):
    return f'<section class="area" id="{key}" aria-labelledby="{key}-h"><div class="wrap"><div class="sec-head"><div><h2 id="{key}-h">{title}</h2><p>{desc}</p></div><a href="#">Explore {title.split(" and ")[0]} Indicators</a></div><ul class="tiles">{"".join(tiles)}</ul><p class="src-note">{note}</p></div></section>'
VITAL = f"""
  <div class="wrap vh">
    <div>
      <p class="crumbs"><a href="index.html">Home</a> <span class="sep" aria-hidden="true">›</span> <a href="information-center.html">Regional Information Center</a> <span class="sep" aria-hidden="true">›</span> Indicators</p>
      <h1>Regional Indicators</h1>
      <p>Indicators for the Tampa Bay region across the economy, people, environment, resilience, and transportation. Every number is pulled automatically from its source and every tile says where it came from.</p>
      <ul class="areas" aria-label="Jump to an area">{''.join(f'<li><a href="#{k}">{t}</a></li>' for k,t,*_ in AREAS)}<li><a href="#ceds">CEDS Indicators</a></li></ul>
    </div>
    <div class="how"><b>Illustrative values</b>The numbers on this prototype are placeholders shaped like the real ones. The indicator set, sources, and refresh schedule will be chosen with staff and aligned to the 2026 CEDS update.</div>
  </div>
  {''.join(area(*a) for a in AREAS)}
  {CEDS_IND_HTML}
  <div class="wrap">
    <div class="pipeline">
      <h2 style="font-size:1.4rem">How the Indicators Stay Current</h2>
      <p style="color:#C9D9DE;margin:.5rem 0 0;max-width:60em">Modeled on the Metropolitan Transportation Commission’s Indicators. Staff choose indicators once; the site updates them automatically.</p>
      <ol>
        <li><b>Source APIs.</b> Census, BLS, BEA, NOAA, OpenFEMA, EPA AirNow, FloridaCommerce, and partner datasets such as the Tampa Bay Partnership’s State of the Region.</li>
        <li><b>Scheduled fetch.</b> A WordPress job pulls each indicator on its own cadence (monthly, quarterly, annual) and stores the series with its metadata.</li>
        <li><b>Metadata on every tile.</b> Source, endpoint, methodology link, last refresh, and caveats travel with the number, so citing it is one click.</li>
        <li><b>Charts render from stored data.</b> If a source is down, the last good value shows with its date.</li>
      </ol>
    </div>
    <p style="margin:2.5rem 0 3rem"><a class="btn btn-sun" href="#">Download All Indicators (CSV)</a> <a class="btn btn-ghost" href="#" style="margin-left:.5rem">Indicator Methodology</a></p>
  </div>
"""
(OUT/'vital-signs.html').write_text(page('Regional Indicators | TBRPC Concept B', 'Concept B, Regional Indicators: modeled on vitalsigns.mtc.ca.gov. Values are illustrative placeholders; sources shown are the intended feeds.', VS_CSS+CEDS_IND_CSS, VITAL, 'ric', ric_sub('Indicators')))

# ============================================================ DRI
DRI_CSS = PAGE_HEAD_CSS + r"""
  .dri-grid{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:3rem;align-items:start}
  .dri-grid h2{font-size:1.5rem;margin:2rem 0 .6rem}
  .dri-grid h2:first-child{margin-top:0}
  .dri-grid p,.dri-grid li{max-width:62ch}
  .dri-grid ul{padding-left:1.2rem}
  .aside{background:var(--mist);border-radius:8px;padding:1.4rem 1.5rem;position:sticky;top:100px}
  .aside h2{font-size:1.1rem;margin:0 0 .5rem;color:var(--night)}
  .aside p{font-size:.95rem;color:var(--ink-2)}
  .aside .btn{width:100%;justify-content:center;margin-top:.5rem}
  .aside hr{border:0;border-top:1px solid var(--line);margin:1.25rem 0}
  @media (max-width:860px){.dri-grid{grid-template-columns:1fr}.aside{position:static}}
  .timeline{list-style:none;margin:0;padding:0;border-left:2px solid var(--line)}
  .timeline li{padding:.4rem 0 .4rem 1.25rem;position:relative;max-width:62ch}.dri-grid .timeline{padding-left:0}
  .timeline li::before{content:"";position:absolute;left:-7px;top:.95rem;width:12px;height:12px;border-radius:50%;background:var(--sun)}
  .timeline b{color:var(--night);margin-right:.4rem}
  .archive{background:var(--mist)}
  .atools{display:flex;gap:.75rem;flex-wrap:wrap;margin-bottom:1rem}
  .atools input,.atools select{min-height:46px;padding:.4rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff}
  .atools input{min-width:260px}
  .atable{width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden;font-size:.95rem}
  .atable th,.atable td{text-align:left;padding:.75rem .9rem;border-bottom:1px solid var(--line)}
  .atable th{font-size:.82rem;color:var(--ink-2);background:#F7FAFB}
  .atable tr[hidden]{display:none}
  .atable a{font-weight:600}
"""
DRIS=[('Tampa Palms','Hillsborough','1979','Built out','Mixed-use community, New Tampa'),('Westchase','Hillsborough','1986','Built out','Residential and commercial, northwest Hillsborough'),('Carillon','Pinellas','1983','Built out','Office park, St. Petersburg Gateway'),('Lakewood Ranch','Manatee','1994','Active','Master-planned community, east Manatee'),('Wiregrass Ranch','Pasco','2005','Active','Mixed-use, Wesley Chapel'),('Connerton','Pasco','2000','Active','New town, Land O’ Lakes'),('Harbor Bluffs','Pinellas','1988','Essentially built out','Residential, Largo'),('Sunlake','Pasco','2004','Active','Residential, central Pasco')]
DRI = f"""
  {page_head('Developments of Regional Impact','Large developments that affect more than one county were reviewed by the Council under Florida’s DRI program from 1973 until the Legislature retired the process. The Council still holds the records and answers questions about them.',("Regional Information Center","information-center.html"),("Developments of Regional Impact",None))}
  <div class="wrap dri-grid">
    <div>
      <h2>What a DRI Is</h2>
      <p>A Development of Regional Impact is a development that, because of its character, size, or location, would have a substantial effect on the health, safety, or welfare of residents of more than one county. Florida defined them in Chapter 380 of the Florida Statutes in 1972. Shopping centers, office parks, large residential communities, airports, and ports all qualified once they crossed size thresholds.</p>
      <h2>The Council's Role</h2>
      <ul class="timeline">
        <li><b>1972</b>The Environmental Land and Water Management Act creates the DRI program and gives regional planning councils the job of reviewing them.</li>
        <li><b>1973 to 2015</b>The Council reviews every DRI proposed in the region, writes the regional impact assessment, and monitors development orders and annual reports.</li>
        <li><b>2015</b>The Legislature stops requiring DRI review for new developments. Existing DRIs continue under their approved development orders.</li>
        <li><b>2018</b>Remaining state DRI review duties move to the Department of Economic Opportunity, now FloridaCommerce.</li>
        <li><b>Today</b>The Council maintains the archive of regional reports, development orders, and monitoring records for DRIs in the six counties and answers questions from local governments, attorneys, developers, and residents.</li>
      </ul>
      <p style="font-size:.9rem;color:var(--ink-2)">Dates to be confirmed against the Council's records and current statute.</p>
      <h2>What the Council Still Provides</h2>
      <ul>
        <li>Regional impact assessments and Council recommendations for DRIs reviewed between 1973 and 2015.</li>
        <li>Copies of development orders, amendments, and notices of proposed change the Council received.</li>
        <li>Annual and biennial monitoring reports filed with the Council.</li>
        <li>Maps of DRI boundaries, available in the GeoHub.</li>
        <li>Help figuring out whether a property is inside a DRI and which local government holds the current development order.</li>
      </ul>
    </div>
    <aside class="aside">
      <h2>Look Up a DRI</h2>
      <p>FloridaCommerce keeps the statewide database of DRIs, development orders, and notices of proposed change.</p>
      <a class="btn btn-dark" href="https://flcom.my.salesforce-sites.com/drinew">Search the State DRI Database {EXT}</a>
      <hr>
      <h2>Request Council Records</h2>
      <p>Tell us the DRI name or address and what you need. Most archive requests are filled within five business days.</p>
      <a class="btn btn-outline" href="#">Request DRI Records</a>
    </aside>
  </div>
  <section class="band archive" aria-labelledby="arch-h" style="margin-top:3rem"><div class="wrap">
    <div class="sec-head"><div><h2 id="arch-h">DRIs in the Tampa Bay Region</h2><p>The Council's archive, searchable by name and county. Example entries shown; the full list has several hundred.</p></div></div>
    <div class="atools"><label class="visually-hidden" for="dq">Search DRIs</label><input id="dq" type="search" placeholder="Search by name"><label class="visually-hidden" for="dc">County</label><select id="dc"><option value="">All counties</option><option>Citrus</option><option>Hernando</option><option>Hillsborough</option><option>Manatee</option><option>Pasco</option><option>Pinellas</option></select></div>
    <div class="atable-wrap"><table class="atable"><thead><tr><th>DRI</th><th>County</th><th>First approved</th><th>Status</th><th>Description</th></tr></thead><tbody>
      {''.join(f'<tr data-county="{c}"><td><a href="#">{n}</a></td><td>{c}</td><td>{y}</td><td>{st}</td><td>{d}</td></tr>' for n,c,y,st,d in DRIS)}
    </tbody></table></div>
    <p style="font-size:.85rem;color:var(--ink-2);margin:.75rem 0 0">Example entries drawn from well-known DRIs; details to be verified against the archive before publishing.</p>
  </div></section>
"""
DRI_SCRIPT = r"""<script>
  const dq=document.getElementById('dq'), dc=document.getElementById('dc');
  function fd(){ const t=dq.value.trim().toLowerCase(); document.querySelectorAll('.atable tbody tr').forEach(r=>{ r.hidden=!((!dc.value||r.dataset.county===dc.value)&&(!t||r.textContent.toLowerCase().includes(t))); }); }
  [dq,dc].forEach(el=>el.addEventListener('input',fd));
</script>"""
(OUT/'dri.html').write_text(page('Developments of Regional Impact | TBRPC Concept B', 'Concept B, DRI page: answers the common DRI question and links to FloridaCommerce’s lookup. History dates and example DRIs to be verified.', DRI_CSS, DRI+DRI_SCRIPT, 'ric', ric_sub('DRI Records')))

# ============================================================ ABOUT (WHO WE ARE)
AB_CSS = PAGE_HEAD_CSS + r"""
  .intro-grid{display:grid;grid-template-columns:1.2fr 1fr;gap:3rem;align-items:center}
  .intro-grid img{border-radius:8px;width:100%;aspect-ratio:4/3;object-fit:cover}
  .intro-grid p{font-size:1.1rem;color:var(--ink-2);max-width:40em}
  @media (max-width:860px){.intro-grid{grid-template-columns:1fr}}
  .nums{background:var(--night);color:#fff}
  .nums ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:1.5rem}
  .nums b{display:block;font-size:2.4rem;font-weight:700;line-height:1;letter-spacing:-.02em}
  .nums span{display:block;color:#C9D9DE;margin-top:.4rem;font-size:.95rem}
  .nums li{border-top:3px solid var(--sun);padding-top:.75rem}
  @media (max-width:900px){.nums ul{grid-template-columns:repeat(2,1fr)}}
  .works{display:grid;grid-template-columns:repeat(4,1fr);gap:0;list-style:none;margin:0;padding:0}
  .works li{padding:1.25rem 1.25rem 1.25rem 0;border-top:3px solid var(--sun);position:relative}
  .works li+li{padding-left:1.25rem}
  .works li+li::before{content:"";position:absolute;left:-8px;top:-3px;width:14px;height:14px;background:var(--sun);clip-path:polygon(0 0,100% 50%,0 100%)}
  .works b{display:block;color:var(--night);font-size:1.1rem;margin-bottom:.3rem}
  .works p{margin:0;color:var(--ink-2);font-size:.95rem}
  .works a{display:inline-block;margin-top:.5rem;font-weight:600}
  @media (max-width:860px){.works{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.works{grid-template-columns:1fr}}
  .hist{background:var(--mist)}
  .hist .timeline{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:0 3rem}
  .hist .timeline li{display:grid;grid-template-columns:70px 1fr;gap:1rem;padding-top:.8rem;padding-bottom:.8rem;border-bottom:1px solid var(--line)}
  .hist .timeline b{color:var(--night);font-size:1.2rem;font-weight:800}
  .hist .timeline span{color:var(--ink-2)}
  @media (max-width:760px){.hist .timeline{grid-template-columns:1fr}}
  .fund{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
  .seg{display:flex;height:28px;border-radius:4px;overflow:hidden;gap:2px;margin:1rem 0 .5rem}
  .seg span{display:grid;place-items:center;color:#fff;font-size:.8rem;font-weight:700;min-width:0}
  .seg-key{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:.3rem 1rem;font-size:.92rem}
  .seg-key li{display:flex;align-items:center;gap:.5rem}
  .seg-key i{width:12px;height:12px;border-radius:2px;display:inline-block}
  @media (max-width:760px){.fund{grid-template-columns:1fr}}
  .explore-more{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
  .explore-more a{display:block;padding:1.1rem 1.2rem;border:1px solid var(--line);border-radius:8px;text-decoration:none;color:var(--ink);min-height:110px}
  .explore-more a:hover{border-color:var(--teal)}
  .explore-more b{display:block;color:var(--night);margin-bottom:.25rem;line-height:1.25}
  .explore-more span{font-size:.92rem;color:var(--ink-2)}
  @media (max-width:860px){.explore-more{grid-template-columns:1fr 1fr}}
"""
HIST=[('1962','The counties and cities of Tampa Bay create the Council, one of the first regional planning agencies in Florida.'),('1972','Florida’s Environmental Land and Water Management Act assigns regional planning councils the review of Developments of Regional Impact.'),('1978','The regional emergency management program begins; the Council later becomes home to the Local Emergency Planning Committee.'),('1985','The Agency on Bay Management is instituted as the first management entity for Tampa Bay.'),('1993','The first Future of the Region Awards are presented.'),('2018','The Tampa Bay Regional Resiliency Coalition forms; the first Regional Resiliency Leadership Summit follows. (Years to be confirmed.)'),('2024','Hurricanes Debby, Helene, and Milton hit the region; the Council coordinates recovery debriefs and grant support.'),('2025','The Council adopts its Initiatives Plan 2025–2029.')]
ABOUT = f"""
  {page_head('Who We Are','The Tampa Bay Regional Planning Council is a public agency created and governed by the counties and cities of the Tampa Bay region. It coordinates planning across city and county lines.',("About",None),("Who We Are",None))}
  <section class="band" style="padding-top:1rem" aria-label="Introduction"><div class="wrap intro-grid">
    <div><p>Storms, the economy, the bay, and growth cross county lines. Since 1962 the Council has been where the region’s governments plan for them. Elected officials from six counties and their cities direct its work; a staff of planners, emergency managers, economists, GIS analysts, and designers carries it out.</p><p>The Council is one of Florida’s ten regional planning councils under Chapter 186, Florida Statutes, the federally designated Economic Development District for the region, and the home of the Tampa Bay Regional Resiliency Coalition, the Agency on Bay and Coastal Management, and the Local Emergency Planning Committee.</p><p><a class="btn btn-dark" href="guides.html">What Guides Us</a></p></div>
    <img src="img/council.jpg" alt="Council members and staff in the Council Chambers" width="900" height="594">
  </div></section>
  <section class="band nums" aria-label="By the numbers"><div class="wrap">
    <ul><li><b>6</b><span>Member counties</span></li><li><b>23</b><span>Member municipalities</span></li><li><b>1962</b><span>Year founded</span></li><li><b>3 + 3</b><span>Gubernatorial appointees and ex officio members</span></li><li><b>100+</b><span>Private-sector partners in the Regional Resiliency Coalition</span></li></ul>
  </div></section>
  <section class="band" aria-labelledby="works-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="works-h">How the Council Works</h2><p>Four steps from a member’s vote to a finished project.</p></div></div>
    <ul class="works">
      <li><b>Members Govern</b><p>Counties and cities appoint elected officials; the Governor appoints citizen members. Together they are the Council.</p><a href="members.html">Our Members</a></li>
      <li><b>The Council Decides</b><p>The Council meets in public six times a year and takes regional positions. Committees do the detailed work.</p><a href="attend.html">Attend a Meeting</a></li>
      <li><b>Staff Deliver</b><p>The Executive Director leads five program areas that carry out the work program and serve member requests.</p><a href="staff.html">Staff Directory</a></li>
      <li><b>The Region Benefits</b><p>The resulting plans, data, funding, and projects are shared across the region.</p><a href="projects.html">Projects</a></li>
    </ul>
  </div></section>
  <section class="band hist" aria-labelledby="hist-h"><div class="wrap">
    <div class="sec-head"><h2 id="hist-h">Our History</h2></div>
    <ul class="timeline">{''.join(f'<li><b>{y}</b><span>{t}</span></li>' for y,t in HIST)}</ul>
  </div></section>
  <section class="band" aria-labelledby="fund-h"><div class="wrap fund">
    <div><h2 id="fund-h">How We Are Funded</h2><p style="color:var(--ink-2);margin-top:.75rem">Member dues cover the Council’s core operations. Most of its project work is paid for by federal and state grants and by contracts with member governments and partners.</p><p style="font-size:.9rem;color:var(--ink-2)">Shares shown are illustrative; see the adopted budget for actual figures.</p><p><a href="#">Annual Budget and Work Program</a></p></div>
    <div><div class="seg" role="img" aria-label="Illustrative funding shares: federal and state grants 58 percent, contracts 24 percent, member dues 15 percent, other 3 percent"><span style="flex:58;background:#185568">58%</span><span style="flex:24;background:#5C9DA5">24%</span><span style="flex:15;background:#E3A538;color:#15262C">15%</span><span style="flex:3;background:#9FB6BD"></span></div><ul class="seg-key"><li><i style="background:#185568"></i>Federal and state grants</li><li><i style="background:#5C9DA5"></i>Member and partner contracts</li><li><i style="background:#E3A538"></i>Member dues</li><li><i style="background:#9FB6BD"></i>Other (3%)</li></ul></div>
  </div></section>
  <section class="band" style="padding-top:0" aria-labelledby="more-h"><div class="wrap">
    <div class="sec-head"><h2 id="more-h">Learn More</h2></div>
    <ul class="explore-more">
      <li><a href="leadership.html"><b>Leadership</b><span>Officers, members, and the Executive Director.</span></a></li>
      <li><a href="membership.html"><b>Membership Benefits</b><span>What member governments receive.</span></a></li>
      <li><a href="services.html"><b>Services</b><span>Planning, analysis, mapping, and grant support.</span></a></li>
      <li><a href="get-involved.html"><b>Get Involved</b><span>Meetings, committees, awards, and careers.</span></a></li>
    </ul>
  </div></section>
"""
ABOUT_SUB2 = [(t,h,t=='Who We Are') for t,h in ABOUT_SUB]
ABOUT_SUB2[0]=('Who We Are','about.html',True)
(OUT/'about.html').write_text(page('Who We Are | TBRPC Concept B', 'Concept B, About page: modeled on naco.org/page/about-naco and leadership-governance. Numbers, history dates, and funding shares are placeholders to confirm.', AB_CSS, ABOUT, '', ABOUT_SUB2))
print('built vital-signs + dri + about')

# ============================================================ SHARED HELPERS (round 5)
def para(*ps): return ''.join(f'<p>{x}</p>' for x in ps)
GEN_CSS = PAGE_HEAD_CSS + r"""
  .evpast{grid-template-columns:72px minmax(0,1fr) auto!important;gap:1.25rem!important;padding-top:1rem!important;padding-bottom:1rem!important}
  .evpast .d{background:var(--mist)!important;color:var(--night)!important;padding:.45rem .3rem!important}
  .evpast .d b{font-size:1.4rem!important}
  .prose .evpast h3{margin:0!important;font-size:1.08rem!important;line-height:1.35}
  .prose .evpast .meta{margin:.2rem 0 0!important;font-size:.93rem}
  @media (max-width:640px){.evpast{grid-template-columns:64px minmax(0,1fr)!important}.evpast .acts{grid-column:2;justify-content:flex-start}}
  .prose{max-width:68ch}
  .prose h2{font-size:1.5rem;margin:2rem 0 .6rem}
  .prose h3{font-size:1.15rem;margin:1.5rem 0 .4rem;color:var(--night)}
  .prose ul,.prose ol{padding-left:1.2rem}
  .prose li{margin:.3rem 0}
  .two-col{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:4rem;align-items:start}
  .side-box{background:var(--mist);border-radius:8px;padding:1.3rem 1.4rem;position:sticky;top:100px}
  .side-box h2{font-size:1.05rem;margin:0 0 .5rem;color:var(--night)}
  .side-box p{font-size:.95rem;color:var(--ink-2);margin:0 0 .75rem}
  .side-box .btn{width:100%;justify-content:center;margin-top:.25rem}
  .side-box hr{border:0;border-top:1px solid var(--line);margin:1.1rem 0}
  .side-box dl{margin:0;font-size:.95rem}
  .side-box dt{font-weight:700;color:var(--night);margin-top:.6rem}
  .side-box dd{margin:0;color:var(--ink-2)}
  @media (max-width:860px){.two-col{grid-template-columns:1fr}.side-box{position:static}}
  .callout{background:var(--mist);border-left:4px solid var(--sun);padding:1rem 1.25rem;border-radius:0 8px 8px 0;margin:1rem 0;max-width:68ch}
  .callout b{display:block;color:var(--night);margin-bottom:.25rem}
  .cards3{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .cards3 li{position:relative;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
  .cards3 img{aspect-ratio:16/9;object-fit:cover;width:100%}
  .cards3 .body{padding:1rem 1.1rem 1.2rem;display:flex;flex-direction:column;gap:.3rem;flex:1}
  .cards3 .kind{color:var(--teal)}
  .cards3 h3{font-size:1.05rem}
  .cards3 h3 a{color:var(--ink);text-decoration:none}
  .cards3 h3 a::after{content:"";position:absolute;inset:0}
  .cards3 li:hover{border-color:var(--teal)}
  .cards3 li:hover h3 a{text-decoration:underline}
  .cards3 p{margin:0;color:var(--ink-2);font-size:.93rem}
  .cards3 .meta{margin-top:auto;padding-top:.5rem;font-size:.85rem;color:var(--ink-2)}
  @media (max-width:900px){.cards3{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.cards3{grid-template-columns:1fr}}
  .tbl{width:100%;border-collapse:collapse;background:#fff;font-size:.95rem}
  .tbl th,.tbl td{text-align:left;padding:.75rem .9rem;border-bottom:1px solid var(--line);vertical-align:top}
  .tbl th{font-size:.82rem;color:var(--ink-2);background:#F7FAFB}
  .tbl tr[hidden]{display:none}
  .tbl a{font-weight:600}
  .tags{display:flex;flex-wrap:wrap;gap:.3rem}
  .tag{display:inline-block;font-size:.78rem;font-weight:600;padding:.15rem .55rem;border-radius:3px;text-decoration:none;background:var(--mist);color:var(--teal);border:1px solid transparent}
  .tag.t-prog{background:#E6F0F2;color:var(--night)}
  .tag.t-comm{background:#FBEFD3;color:#5A4414}
  .tag.t-proj{background:#fff;border-color:var(--line);color:var(--ink)}
  .tag:hover{border-color:var(--teal)}
  .tag-key{display:flex;gap:1rem;flex-wrap:wrap;font-size:.85rem;color:var(--ink-2);margin:.5rem 0 1rem}
  .tag-key .tag{pointer-events:none}
  .pill{display:inline-block;font-size:.75rem;font-weight:700;padding:.15rem .5rem;border-radius:3px;background:var(--mist);color:var(--teal)}
  .pill.open{background:var(--sun);color:var(--ink)}
  .pill.closed{background:var(--line);color:var(--ink-2)}
  .ftools{display:flex;gap:.75rem;flex-wrap:wrap;margin:0 0 1.25rem}
  .ftools input,.ftools select{min-height:46px;padding:.4rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff}
  .ftools input{min-width:260px}
  .form{display:grid;grid-template-columns:1fr 1fr;gap:1rem 1.25rem;max-width:860px}
  .form .full{grid-column:1/-1}
  .form label{display:block;font-weight:600;font-size:.95rem;margin-bottom:.3rem;color:var(--night)}
  .form input,.form select,.form textarea{width:100%;min-height:48px;padding:.6rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff;color:var(--ink)}
  .form textarea{min-height:120px}
  .form input:focus,.form select:focus,.form textarea:focus{outline:none;box-shadow:var(--focus)}
  .form fieldset{border:0;padding:0;margin:0;grid-column:1/-1}
  .form legend{font-weight:600;margin-bottom:.4rem;color:var(--night)}
  .chk{display:grid;grid-template-columns:repeat(3,1fr);gap:.4rem 1rem}
  .chk label{display:flex;gap:.5rem;align-items:center;font-weight:500;margin:0}
  .chk input{width:20px;height:20px;min-height:0;margin:0}
  .hint{font-size:.85rem;color:var(--ink-2);margin:.25rem 0 0}
  .ok{display:none;background:var(--night);color:#fff;padding:1.25rem 1.5rem;border-radius:8px;max-width:860px}
  .ok[data-show="true"]{display:block}
  @media (max-width:640px){.form{grid-template-columns:1fr}.chk{grid-template-columns:1fr}}
  .people{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:2.5rem 2.25rem}
  .person{position:relative}
  .person[hidden]{display:none}
  .person .photo{aspect-ratio:1;border-radius:8px;background:var(--mist);display:grid;place-items:center;color:var(--teal);font-weight:800;font-size:2rem;overflow:hidden}
  .person .photo img{width:100%;height:100%;object-fit:cover}
  .person .role{display:block;font-size:.78rem;font-weight:700;color:var(--teal);letter-spacing:.04em;text-transform:uppercase;margin-top:.7rem}
  .person h3{font-size:1.05rem;margin-top:.2rem}
  .person h3 a{color:var(--ink);text-decoration:none}
  .person h3 a::after{content:"";position:absolute;inset:0}
  .person:hover h3 a{text-decoration:underline}
  .person .org{display:block;color:var(--ink-2);font-size:.92rem;margin-top:.2rem}
  @media (max-width:900px){.people{grid-template-columns:repeat(3,1fr)}}
  @media (max-width:560px){.people{grid-template-columns:1fr 1fr}}
  .evrow{display:grid;grid-template-columns:90px 1fr auto;gap:1.5rem;align-items:center;padding-top:1.1rem;padding-bottom:1.1rem;border-bottom:1px solid var(--line);position:relative}
  .evrow .d{text-align:center;background:var(--night);color:#fff;border-radius:6px;padding:.5rem .4rem;line-height:1.1}
  .evrow .d b{display:block;font-size:1.6rem;font-weight:800}
  .evrow .d span{font-size:.75rem;font-weight:700;letter-spacing:.04em}
  .evrow .d.past{background:var(--mist);color:var(--night)}
  .evrow h3{font-size:1.15rem}
  .evrow h3 a{color:var(--ink);text-decoration:none}
  .evrow h3 a::after{content:"";position:absolute;inset:0}
  .evrow:hover h3 a{text-decoration:underline}
  .evrow .meta{color:var(--ink-2);font-size:.95rem;margin:.25rem 0 0}
  .evrow .type{display:inline-block;font-size:.78rem;font-weight:700;color:var(--teal);background:var(--mist);padding:.1rem .5rem;border-radius:3px;margin-bottom:.35rem}
  .evrow .acts{display:flex;gap:.5rem;flex-wrap:wrap;justify-content:flex-end;position:relative;z-index:2}
  .evrow .acts a{font-size:.9rem;font-weight:600;color:var(--teal);text-decoration:none;border:1.5px solid var(--line);border-radius:999px;padding:.35rem .8rem}
  .evrow .acts a:hover{border-color:var(--teal)}
  @media (max-width:700px){.evrow{grid-template-columns:70px 1fr}.evrow .acts{grid-column:2;justify-content:flex-start}}
  .steps{list-style:none;counter-reset:s;padding:0;margin:0}
  .steps li{counter-increment:s;display:grid;grid-template-columns:40px 1fr;gap:1rem;padding-top:.75rem;padding-bottom:.75rem;border-bottom:1px solid var(--line);max-width:none}
  .steps li::before{content:counter(s);width:36px;height:36px;border-radius:50%;background:var(--night);color:#fff;display:grid;place-items:center;font-weight:800}
  .steps b{display:block;color:var(--night)}
  .facts{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;margin:0;list-style:none;padding:0}
  .facts li{border-top:3px solid var(--sun);padding-top:.6rem}
  .facts b{display:block;font-size:1.8rem;font-weight:700;color:var(--night);line-height:1.1;letter-spacing:-.02em}
  .facts span{font-size:.92rem;color:var(--ink-2)}
  @media (max-width:640px){.facts{grid-template-columns:1fr 1fr}}
  .dark-band{background:var(--night);color:#fff}
  .dark-band h2{color:#fff}
  .dark-band p{color:#D5E4E8}
  .dark-band a{color:#fff}.dark-band a.btn-sun{color:var(--ink)}
"""
COMM_LINK={'Council':'committee-council.html','ABCM':'program-environment-abcm.html','Resiliency Coalition':'committee-coalition.html','LEPC':'committee-lepc.html','Stormwater Committee':'committee-stormwater.html'}
PROG_LINK={'Resiliency':'program-resiliency.html','Emergency Management':'program-emergency.html','Environment':'program-environment.html','Economic Development':'program-economy.html','Data & Technology':'program-data.html','Civic Technology':'program-data.html','Maps and Data':'program-data.html','Council':'committee-council.html'}
def tagset(topics, program, committee, project):
    out=[f'<a class="tag t-topic" href="documents.html?tag={t.replace(' ','+')}" data-tag="{t}">{t}</a>' for t in topics]
    if program: out.append(f'<a class="tag t-prog" href="{PROG_LINK.get(program,"#")}" data-tag="{program}">{program}</a>')
    if committee==program: committee=None
    if committee: out.append(f'<a class="tag t-comm" href="{COMM_LINK.get(committee,"#")}" data-tag="{committee}">{committee}</a>')
    if project: out.append(f'<a class="tag t-proj" href="project.html" data-tag="{project}">{project}</a>')
    return '<span class="tags">'+''.join(out)+'</span>'

def form_ok(fid, okid, msg):
    return f"""<script>(function(){{const f=document.getElementById('{fid}');f.addEventListener('submit',e=>{{e.preventDefault();if(!f.reportValidity())return;f.hidden=true;const o=document.getElementById('{okid}');o.dataset.show='true';o.setAttribute('tabindex','-1');o.focus();}});}})();</script><div class="ok" id="{okid}" role="status" aria-live="polite">{msg}</div>"""

def person_card(role, name, org, program=''):
    ini=''.join(w[0] for w in name.split()[:2])
    ph=staff_photo(name)
    pic=f'<img src="{ph}" alt="" width="480" height="480" loading="lazy">' if ph else f'<span aria-hidden="true">{ini}</span>'
    slug=_re.sub(r'[^a-z]+','-',name.split(',')[0].strip().lower()).strip('-')
    has_bio=bool(globals().get('STAFF_BIOS',{}).get(name.split(',')[0].strip()))
    nm=f'<button type="button" class="bio-btn" data-bio="bio-{slug}" aria-haspopup="dialog">{name}</button>' if has_bio else name
    more='<span class="more" aria-hidden="true">Read Bio →</span>' if has_bio else ''
    return f'<li class="person" data-program="{program}"><div class="photo">{pic}</div><span class="role">{role}</span><h3>{nm}</h3><span class="org">{org}</span>{more}</li>'

def card3(img, kind, title, text, meta='', href='#'):
    return f'<li><img src="img/{img}" alt="" width="700" height="438" loading="lazy"><div class="body"><span class="kind">{kind}</span><h3><a href="{href}">{title}</a></h3><p>{text}</p>{f"<span class=\"meta\">{meta}</span>" if meta else ""}</div></li>'

def evrow2(mon, day, typ, title, meta, acts, past=False, href='event.html'):
    a=''.join(f'<a href="{h}">{t}</a>' for t,h in acts)
    bg,fg,img=ev_style(title,typ)
    if past:  # past meetings on committee pages: muted date, no type chip (every row is a meeting)
        return f'<li class="evrow evpast" data-type="{typ}"><div class="d past"><span>{mon}</span><b>{day}</b></div><div><h3><a href="{href}">{title}</a></h3><p class="meta">{meta}</p></div><div class="acts">{a}</div></li>'
    st=f'style="background:{bg};color:{fg}"'
    return f'<li class="evrow" data-type="{typ}"><div class="d" {st}><span>{mon}</span><b>{day}</b></div><div><span class="type" style="background:{bg}22;color:var(--night)">{typ}</span><h3><a href="{href}">{title}</a></h3><p class="meta">{meta}</p></div><div class="acts">{a}</div></li>'

STAFF = [
 ('Executive Director','Wren Krahl, CP-PHR','Board operations and administration · ext. 22 · wren@tbrpc.org','Administration'),
 ('Planning Director and Deputy Executive Director','Cara Woods Serra, AICP, CFM','Program management and Council subcommittees · ext. 28 · cara@tbrpc.org','Planning'),
 ('Manager of Administration/Public Information','Maria Robles','Board liaison, website and events, graphic design, Spanish translation, public records custodian · ext. 11 · maria@tbrpc.org','Communications Administration'),
 ('GIS Director','Ashley Mott, GISP','Geographic information systems · ext. 70 · ashley@tbrpc.org','Technology'),
 ('Director of Civic Technology','Sarah Vitale, AICP','Planning, urban design, decision support technologies · ext. 27 · sarah@tbrpc.org','Technology Planning Economy'),
 ('Manager of Resiliency and Emergency Management','Amy Bidwell','Resiliency Coalition and emergency management · ext. 34 · amy@tbrpc.org','Resiliency'),
 ('Sustainability Planner','Savanah Battreall','Clean Air Tampa Bay · ext. 31 · savanah@tbrpc.org','Environment'),
 ('GIS Analyst','Allison Bednar','Geographic information systems · ext. 71 · allisonb@tbrpc.org','Technology'),
 ('Coastal Ecologist','Meghan Maraia Blancher','Resiliency Coalition and stormwater management · ext. 24 · meghan@tbrpc.org','Environment'),
 ('USF MURP Fellow','Patrick DeCicco','Economic development and community planning · ext. 32 · patrick@tbrpc.org','Economy'),
 ('Hazard Mitigation Planner and LEPC Coordinator','Charity Franks','Hazard mitigation, HMEP, and LEPC · ext. 10 · charity@tbrpc.org','Resiliency'),
 ('Administrative Planning Tech','Julie Haskell','Accounting liaison and office management · ext. 16 · julie@tbrpc.org','Administration'),
 ('Regional Planner','Sarah Haslinger','Economic development and community planning · ext. 29 · shaslinger@tbrpc.org','Economy'),
 ('Gulf Research Program Fellow','Jakob Meredith','Resiliency and environmental planning research · ext. 73 · jakob@tbrpc.org','Resiliency'),
 ('Disaster Recovery Grants Coordinator','Alison Prater','Grant assistance and economic development · ext. 13 · alison@tbrpc.org','Economy'),
 ('Gulf Research Program Fellow','Jessica Sirois','Resiliency and environmental planning research · ext. 41 · jessica@tbrpc.org','Resiliency'),
 ('Principal Environmental Planner','Alana Todd','Agency on Bay Management and Bay Soundings · ext. 40 · alana@tbrpc.org','Environment'),
]

# ============================================================ PROGRAM PAGES
EMAIL_BAND = """
  <section class="email-band" aria-labelledby="eb-h"><img src="img/summit.jpg" alt="" width="1000" height="667" loading="lazy">
    <div class="wrap"><div><p class="eb-kick">Join Our Email List</p><h2 id="eb-h">Get Council News and Meeting Notices by Email</h2></div>
    <div><p>Choose the lists you want and unsubscribe any time.</p><a class="btn eb-btn" href="subscribe.html"><svg viewBox="0 0 24 24" aria-hidden="true" width="20" height="20"><path d="M3 6h18v12H3z M3 7l9 6 9-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>Subscribe to Email Updates</a></div></div>
  </section>
"""
PROG_CSS = GEN_CSS + r"""
  .email-band{position:relative;color:#fff;overflow:hidden;background:var(--night)}
  .email-band>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .email-band::after{content:"";position:absolute;inset:0;background:linear-gradient(205deg,rgba(24,85,104,.94) 45%,rgba(14,34,41,.9) 75%,rgba(227,165,56,.85) 100%)}
  .email-band .wrap{position:relative;z-index:2;display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(2rem,5vw,5rem);align-items:center;padding-top:clamp(3rem,6vw,5rem);padding-bottom:clamp(3rem,6vw,5rem)}
  .eb-kick{font-size:.85rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--sun);margin:0 0 .5rem}
  .email-band h2{color:#fff;font-size:clamp(1.6rem,3vw,2.4rem);line-height:1.2;max-width:22ch}
  .email-band p{color:#E6EEF0;font-size:1.1rem;margin:0 0 1.25rem;max-width:40ch}
  .eb-btn{background:#fff;color:var(--night);gap:.6rem;white-space:nowrap}
  .eb-btn:hover{background:var(--sun);color:var(--ink)}
  .eb-btn svg{flex:none}
  @media (max-width:760px){.email-band .wrap{grid-template-columns:1fr;gap:1rem}.eb-btn{white-space:normal}}
  main>.email-band:last-child,main>.email-band:nth-last-child(2):has(+ script:last-child){margin-bottom:calc(-1*clamp(2.5rem,5vw,4.5rem))}
  .lead-row{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:4rem;align-items:start;padding-top:3rem}
  .lead-row .prose p:first-child{font-size:1.15rem}
  .contact{background:var(--mist);border-radius:8px;padding:1.3rem 1.4rem}
  .contact .who{display:grid;grid-template-columns:56px 1fr;gap:.9rem;align-items:center}
  .contact .who+.who{margin-top:1rem}
  .contact .av{width:56px;height:56px;border-radius:50%;background:var(--night);color:#fff;display:grid;place-items:center;font-weight:800;object-fit:cover}
  .contact b{display:block;color:var(--night)}
  .contact span{display:block;font-size:.92rem;color:var(--ink-2)}
  .contact .btn{width:100%;justify-content:center;margin-top:1rem}
  @media (max-width:860px){.lead-row{grid-template-columns:1fr}}
  .subs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .subs li{position:relative;border-radius:8px;overflow:hidden;aspect-ratio:16/10;background:var(--night);color:#fff;display:flex;align-items:flex-end}
  .subs img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
  .subs li:hover img{transform:scale(1.04)}
  .subs li::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,0) 35%,rgba(14,34,41,.9) 100%)}
  .subs .t{position:relative;z-index:2;padding:1.1rem}
  .subs h3{font-size:1.2rem;font-weight:800}
  .subs h3 a{color:#fff;text-decoration:none}
  .subs h3 a::after{content:"";position:absolute;inset:0}
  .subs p{margin:.25rem 0 0;color:#DCE7EA;font-size:.92rem}
  @media (max-width:860px){.subs{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.subs{grid-template-columns:1fr}}
  .news-list{list-style:none;margin:0;padding:0}
  .news-list li{border-top:1px solid var(--line);padding-top:.9rem;padding-bottom:.9rem}
  /* program tabs: folder tabs on the bottom edge of the hero; the current tab joins the page */
  .page-hero.has-tabs .wrap{padding-bottom:0}
  .ptabs{margin-top:var(--t-ctl)}
  .ptabs ul{list-style:none;margin:0;padding:0;display:flex;gap:.35rem;align-items:flex-end}
  .ptabs a{display:block;padding:.8rem 1.1rem;background:var(--teal);color:#fff;text-decoration:none;font-weight:700;font-size:.93rem;line-height:1.25;border-radius:6px 6px 0 0;white-space:nowrap;border-top:3px solid transparent}
  .ptabs a:hover{background:#1F6A80;text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:4px}
  .ptabs a[aria-current="page"]{background:var(--paper);color:var(--night);border-top-color:var(--sun)}
  .ptabs a[aria-current="page"]:hover{text-decoration:none}
  .ptabs ul{overflow-x:auto;scrollbar-width:none}
  /* narrower screens: still real folder tabs, one row that scrolls sideways; the edge fades to show there is more */
  @media (max-width:1240px){
    .ptabs{margin-right:calc(-1 * clamp(20px,5vw,96px));position:relative}
    .ptabs ul{overflow-x:auto;scrollbar-width:none;padding-right:clamp(20px,5vw,96px);scroll-snap-type:x proximity;-webkit-mask-image:linear-gradient(90deg,#000 85%,transparent);mask-image:linear-gradient(90deg,#000 85%,transparent)}
    .ptabs ul::-webkit-scrollbar{display:none}
    .ptabs li{flex:none;scroll-snap-align:start}
    .ptabs a{padding:.7rem .95rem;font-size:.9rem}
    .ptabs.at-end ul{-webkit-mask-image:none;mask-image:none}}
  .help-box{margin:0 0 2rem;padding:1.4rem 1.5rem 1.5rem;background:var(--mist);border-left:5px solid var(--sun);border-radius:0 8px 8px 0;max-width:72ch}
  .help-box h2{font-size:1.35rem;margin:0 0 .75rem;color:var(--night)}
  .help-box .sub-offer{margin:0;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:.6rem 1.5rem}
  @media (max-width:420px){.help-box{padding:1.1rem 1.1rem 1.2rem}}
  .sub-offer{list-style:none;margin:1.25rem 0 0;padding:0;display:grid;gap:.5rem}
  .sub-offer li{position:relative;padding-left:1.6rem;line-height:1.45}
  .sub-offer li::before{content:"";position:absolute;left:0;top:.42em;width:.7rem;height:.7rem;border-radius:2px;background:var(--sun)}
  .sub-side{display:grid;gap:1.25rem}
  .sub-side .help-box{margin:0;max-width:none}
  .sub-side .help-box .sub-offer{grid-template-columns:1fr}
  .rel{border-top:3px solid var(--sun);padding-top:.9rem}
  .rel h2{font-size:1.05rem;font-family:var(--sans);font-weight:800;color:var(--night);margin:0 0 .35rem}
  .rel ul{list-style:none;margin:0;padding:0}
  .rel li{border-bottom:1px solid var(--line)}
  .rel a{display:flex;justify-content:space-between;gap:.75rem;align-items:center;padding:.6rem 0;color:var(--ink);text-decoration:none;font-weight:600;line-height:1.35}
  .rel a:hover{color:var(--teal);text-decoration:underline}
  .rel svg{width:14px;height:14px;flex:none;color:var(--teal)}
  .sub-cta{display:flex;gap:.75rem;flex-wrap:wrap;margin-top:1.5rem}
  .unv{margin-top:1.5rem;font-size:.85rem;color:var(--ink-2);background:#FFF8E6;border-left:3px solid var(--sun);padding:.6rem .9rem}
  .news-list li:last-child{border-bottom:1px solid var(--line)}
  .news-list time{font-size:.9rem;color:var(--ink-2)}
  .news-list h3{font-size:1.05rem;margin-top:.2rem}
  .news-list h3 a{color:var(--ink);text-decoration:none}
  .news-list h3 a:hover{text-decoration:underline}
"""
PROGRAMS = {
 'resiliency': dict(title='Resiliency Planning', hero='resiliency.jpg', lead='Regional planning for sea level rise, flooding, and extreme heat.',
   body=["Tampa Bay is one of the most hurricane-exposed metropolitan regions in the country and the water is rising. Since 2018 the Council has convened the region's governments, businesses, and institutions in the Tampa Bay Regional Resiliency Coalition to coordinate regional planning for storms and sea level rise.","The program produces the Regional Resiliency Action Plan, runs county vulnerability assessments to the state's Resilient Florida standard, develops the Tampa Bay Coastal Master Plan with a joint workgroup, and hosts the Regional Resiliency Leadership Summit every spring."],
   contact=('Amy Bidwell','Manager of Resiliency and Emergency Management','727-570-5151 ext. 34 · amy@tbrpc.org'),
   subs=[('summit.jpg','Tampa Bay Regional Resiliency Coalition','7 counties, 26 municipalities, and 100+ private partners.','committee-coalition.html'),('cover-ready.jpg','Regional Resiliency Action Plan','Shared goals and local actions, second edition.','#'),('seagrass.jpg','Tampa Bay Coastal Master Plan','A unified strategy for reducing flood risk.','#'),('safety-harbor.jpg','Vulnerability Assessments','County assessments to the Resilient Florida standard.','#'),('skyline.jpg','Military Installation Resilience Review','MacDill Air Force Base and its neighbors.','#'),('summit-collage.jpg','Regional Resiliency Leadership Summit','Every spring. Registration open for 2027.','summit.html')],
   projects=[('cover-roadmap.jpg','Map','Resilience Roadmap and Roadmap to Adaptation','Adaptation projects across the region, mapped and tracked.','2026'),('safety-harbor.jpg','Assessment','2025 Hernando and Citrus County Vulnerability Assessments','Flood exposure of critical assets under current and future conditions.','2025'),('cover-reach.jpg','Resource Hub','REACH: Resilient Shorelines Resource Hub','Living shoreline guidance and the Model Shoreline Ordinance.','2024'),('cover-ready.jpg','Tool','Resilient Ready Tampa Bay','Flood and heat exposure by neighborhood.','2022'),('hurricane-sat.jpg','Report','Taking Stock: Heat Impacts on the Regional Economy Through 2060','With the economic development program.','2021'),('seagrass.jpg','Workshops','Peril of Flood Workshops and Safe Shelter','Helping governments meet state comprehensive plan requirements.','2022')],
   news=[('2026-11-19','Registration Is Open for the 2027 Regional Resiliency Summit'),('2026-09-29','Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps'),('2026-09-14','Resilience Roadmap Launches With 140 Mapped Projects'),('2025-12-11','Hernando County Vulnerability Assessment Complete')],
   meetings=[('Dec','3','Work Group','Tampa Bay Coastal Master Plan Joint Workgroup','Thursday, 1:00 p.m. · Online (Zoom)'),('Jan','21','Coalition','Regional Resiliency Coalition Quarterly Meeting','Thursday, January 21, 10:00 a.m. · Council Chambers and Online (Zoom)'),('Mar','18','Summit','2027 Regional Resiliency Leadership Summit','Two Days · Tampa')]),
 'emergency': dict(title='Emergency Management', hero='hurricane.jpg', lead='All-hazards regional planning with county emergency managers since 1978.',
   body=["The Council has coordinated regional emergency planning for almost fifty years. It is home to the Tampa Bay Local Emergency Planning Committee, which plans for hazardous materials incidents and helps facilities comply with federal right-to-know law, and it administers the federal Hazardous Materials Emergency Preparedness grant for the region.","After a disaster, the program shifts to recovery: debriefs with local emergency managers, coordination of recovery grants, and the Disaster Recovery Hub, which collects guidance and contacts."],
   contact=('Amy Bidwell','Manager of Resiliency and Emergency Management','727-570-5151 ext. 34 · amy@tbrpc.org'),
   subs=[('flooding.jpg','Disaster Preparedness and Recovery','Plans, the quarterly EM newsletter, and recovery coordination.','#'),('phoenix.jpg','Project Phoenix Hurricane Simulation','A simulated Category 4 landfall for decision rehearsal.','project.html'),('hurricane-sat.jpg','Hazard Mitigation and Vulnerability Assessments','Local mitigation strategies, HIRA, and CRS visits.','#'),('standing-water.jpg','Local Emergency Planning Committee','Hazardous materials planning and EPCRA compliance.','committee-lepc.html'),('palms-wind.jpg','Hurricane Resource Hub','Preparation, response, and recovery resources.','hub-hurricane.html'),('pines.jpg','Disaster Recovery Hub','Grants, guidance, and contacts after a storm.','#')],
   projects=[('phoenix.jpg','Exercise','Project Phoenix 2.0','A simulated Category 4 landfall used to rehearse evacuation, shelter, and recovery decisions.','2026'),('flooding.jpg','Study','Regional Evacuation Study for Tampa Bay','Clearance times, zones, and shelter demand.','2010'),('hurricane-sat.jpg','Plan','Tampa Bay Catastrophic Plan','Regional response to a worst-case storm.','2009'),('pines.jpg','Guides','Annual Disaster Planning Guides','For participating counties, every season.','Annual'),('standing-water.jpg','Plan','2025 Hazardous Materials Emergency Plan','The LEPC plan for hazardous materials incidents across the region.','2025'),('safety-harbor.jpg','Plans','Local Mitigation Strategy Updates','Facilitation and documentation for county LMS groups.','Ongoing')],
   news=[('2026-10-12','TBRPC Releases a Debrief on the Dengue Fever Outbreak'),('2026-09-03','Hurricane Preparedness Resources for the 2026 Season'),('2026-04-09','Project Phoenix 2.0 Puts Officials Through a Category 4 Landfall'),('2025-07-11','New Hazardous Materials Plan Covers 800 Facilities')],
   meetings=[('Dec','15','Workshop','LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance','Tuesday · Virtual Workshop'),('Jan','21','Committee','Tampa Bay Local Emergency Planning Committee','Thursday, January 21, 10:00 a.m. · Council Chambers and Online (Zoom)')]),
 'environment': dict(title='Environmental Planning', hero='mangrove.jpg', lead='Bay management, stormwater education, and climate action planning.',
   body=["The Agency on Bay and Coastal Management, instituted in 1985 as the first management entity for Tampa Bay, is the region's forum for the bay's protection, restoration, and wise use. The Council staffs it, publishes Bay Soundings, coordinates the FDOT-funded stormwater education committee and its annual grants, and leads Clean Air Tampa Bay climate action planning.","The environmental and resiliency programs are both working on the Coastal Master Plan, now in development, which addresses how the region's shoreline should look in fifty years."],
   contact=('Alana Todd','Principal Environmental Planner','727-570-5151 ext. 40 · alana@tbrpc.org'),
   subs=[('tarpon.jpg','Agency on Bay and Coastal Management','The bay\u2019s forum since 1985.','program-environment-abcm.html'),('river.jpg','Stormwater Outreach and Education Funding','Annual grants in Pinellas, Hillsborough, and Pasco.','#'),('standing-water.jpg','Stormwater Management Public Education and Training Committee','Quarterly, FDOT-funded.','committee-stormwater.html'),('cover-baysoundings.jpg','Bay Soundings','Science and nature news journal for Tampa Bay.','#'),('heron.jpg','Clean Air Tampa Bay Climate Action Plan','Greenhouse gas inventory and pollution reduction.','#'),('seagrass.jpg','Tampa Bay Coastal Master Plan','A unified strategy for the shoreline, with the joint workgroup.','#')],
   projects=[('oaks.jpg','Report','Tampa Bay Regional Tree Canopy Study','Current management practices and opportunities for growth.','2026'),('seagrass.jpg','StoryMap','Decline of Seagrasses','Tampa Bay\u2019s seagrass, mapped.','2023'),('cover-reach.jpg','Resource Hub','REACH: Resilient Shorelines','Living shoreline guidance and the Model Shoreline Ordinance template.','2025'),('tarpon.jpg','Resource Hub','Red Tide Resource Hub','Conditions, science, and what to do.','Ongoing'),('cover-region.jpg','Report','2023 Economic Valuation of Tampa Bay','What the bay is worth to the regional economy.','2023'),('river.jpg','Campaign','Stormwater Stewardship Month','Annual public education campaign.','Annual')],
   news=[('2026-10-12','Tampa Bay’s Regional Tree Canopy: Current Management and Opportunities for Growth'),('2026-06-20','Stormwater Education Grants Awarded to Nine Projects'),('2026-03-02','Bay Soundings Spring Issue: Seagrass Recovery'),('2025-09-15','Clean Air Tampa Bay Climate Action Plan Adopted')],
   meetings=[('Dec','3','Work Group','Tampa Bay Coastal Master Plan Joint Workgroup','Thursday, 1:00 p.m. · Online (Zoom)'),('Dec','10','Committee','Agency on Bay and Coastal Management','Thursday, 9:00 a.m. · Council Chambers and Online (Zoom)'),('Jan','27','Committee','Stormwater Education and Training Committee','Tuesday, 10:00 a.m. · Online (Zoom)')]),
 'economy': dict(title='Economic Development', hero='skyline.jpg', lead="The region's Economic Development District, with economic and fiscal impact analysis.",
   body=["The Council is the federally designated Economic Development District for the Tampa Bay region. It writes and updates the Comprehensive Economic Development Strategy, which makes member projects eligible for U.S. Economic Development Administration funding, and it is establishing an Economic Prosperity Advisory Committee to guide implementation.","The program's analysts produce economic and fiscal impact studies for projects, trails, events, and policies, using regional economic models."],
   contact=('Sarah Vitale, AICP','Director of Civic Technology','727-570-5151 ext. 27 · sarah@tbrpc.org'),
   subs=[('cover-region.jpg','Economic Development District (CEDS and EDA)','The regional strategy and federal eligibility.','#'),('cover-trails.jpg','Economic and Fiscal Impact Analysis','Jobs, output, and tax revenue for projects and policies.','#'),('flooding.jpg','Business Continuity and Disaster Recovery','Keeping employers open after a storm.','program-emergency.html'),('datacenter.jpg','Data Center Resource Hub','Guidance for local governments weighing proposals.','#'),('skyline.jpg','Economic Prosperity Advisory Committee','New under the Initiatives Plan.','#'),('vital-signs.html','Regional Indicators','Economy and competitiveness indicators.','vital-signs.html')],
   projects=[('cover-trails.jpg','Analysis','Economic Analysis of Multi-Use Trails in Hillsborough County','Award of Merit, Florida Planning and Zoning Association.','2026'),('datacenter.jpg','Resource Hub','Data Center Resource Hub','NADO Impact Award winner.','2026'),('tarpon.jpg','Analysis','Economic Impact of the Florida Aquarium','Tourism and business activity analysis.','2024'),('skyline.jpg','Strategy','Industrial Land Strategies for Hernando and Pasco Counties','Industrial land supply and how to preserve it for job growth.','2024'),('hurricane-sat.jpg','Report','Taking Stock: Heat Impacts on the Regional Economy Through 2060','With the resiliency program.','2021'),('cover-region.jpg','Strategy','Comprehensive Economic Development Strategy','2026 update.','2026')],
   news=[('2026-11-23','TBRPC Honored With 2026 Impact Award From NADO'),('2026-11-19','Award of Merit for the Economic Analysis of Multi-Use Trails'),('2026-08-06','TBRPC Launches New Data Center Hub to Support Local Governments'),('2026-01-15','2026 CEDS Update Adopted')],
   meetings=[('Feb','5','Committee','Economic Prosperity Advisory Committee (inaugural meeting)','Friday, February 5, 10:00 a.m. · Council Chambers and Online (Zoom)')]),
 'data': dict(title='Data & Technology', hero='map.jpg', lead='Regional GIS data, open maps, 3D visualization, and StoryMaps for member governments and the public.',
   body=["Data & Technology brings together the Council's GIS team and its Civic Technology studio. One side builds and maintains the region's shared data; the other turns that data into maps, models, and stories people can see and use.", 'Geographic Information Systems maintains the GeoHub of authoritative GIS layers for all six counties, the open data portal, and the Regional Information Center with its regional indicators. The GIS team also does custom analysis for members, from canopy studies to flood exposure to site selection.', 'Civic Technology builds 3D flythroughs, augmented reality experiences, StoryMaps, and the Project Phoenix hurricane simulation so residents and officials can see how a plan or a storm would affect their streets. Under the Initiatives Plan it is adding 3D and AR services for member governments, a drone program, and quarterly newsletters on tools and workflows.'],
   contact=('Sarah Vitale, AICP', 'Director of Civic Technology', '727-570-5151 ext. 27 · sarah@tbrpc.org'),
   contacts=[('Ashley Mott, GISP', 'GIS Director', '727-570-5151 ext. 70 · ashley@tbrpc.org'),('Sarah Vitale, AICP', 'Director of Civic Technology', '727-570-5151 ext. 27 · sarah@tbrpc.org')],
   subs=[('map.jpg', 'Regional GeoHub', 'GIS layers and downloads for six counties.', '#'), ('cover-hub.jpg', 'Web Maps and StoryMaps', 'Interactive maps, dashboards, and StoryMaps for public use.', 'tools.html'), ('vital-signs.html', 'Regional Indicators', 'Indicators pulled from source APIs.', 'vital-signs.html'), ('cover-ready.jpg', 'Tampa Bay Regional GIS Data and Technology Group', 'Quarterly meeting of regional GIS staff.', '#'), ('cover-roadmap.jpg', 'Resilience Roadmap', 'Adaptation projects, mapped.', '#'), ('dri.html', 'DRI Boundaries', 'Developments of Regional Impact in the GeoHub.', 'dri.html'), ('clearwater.jpg', 'Planning and Design Visualization', '3D flythroughs, renderings, and on-site AR.', 'tools.html'), ('datacenter.jpg', 'Data Center Resource Hub', 'Guidance for local governments weighing proposals.', '#'), ('phoenix.jpg', 'Project Phoenix', 'Hurricane simulation for emergency managers.', 'project.html'), ('cover-hub.jpg', 'StoryMaps and Resource Hubs', 'Narrative reports built from maps and media.', 'tools.html'), ('pier.jpg', 'Drone Program', 'Launching under the Initiatives Plan.', '#'), ('cover-initiatives.jpg', 'Civic Tech Survey', 'Tell us which tools your government needs.', '#')],
   projects=[('clearwater.jpg', '3D · AR', 'Visualizing Downtown Clearwater', 'Flythrough and on-site augmented reality for the downtown redevelopment plan.', '2026'), ('cover-hub.jpg', 'StoryMap', 'Southwest Florida Resiliency Hub', 'StoryMaps and open data for the Southwest Florida Regional Planning Council.', '2026'), ('oaks.jpg', 'Analysis', 'Tree Canopy Change Detection', 'Satellite analysis behind the regional canopy study.', '2026'), ('skyline.jpg', 'Animation', 'Clearwater US 19 Corridor Animations', 'Animated concepts for the corridor.', '2023'), ('seagrass.jpg', 'StoryMap', 'Decline of Seagrasses', 'Mapping seagrass change in Tampa Bay.', '2023'), ('pier.jpg', 'Concept', 'New Port Richey Conceptual Master Plan and Main Street Visioning', 'Downtown concepts and community visioning.', '2021')],
   news=[('2026-10-12', 'Tree Canopy Study Maps Where the Region Is Losing Shade'), ('2026-09-29', 'Visualizing Downtown Clearwater: 3D Flythrough and Augmented Reality'), ('2026-09-29', 'Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps'), ('2026-09-14', 'Resilience Roadmap Launches')],
   meetings=[('Feb', '12', 'Work Group', 'Regional Geospatial Technologies Work Group', 'Thursday, 2:00 p.m. · Online (Zoom)')]),
}
# Tabs per program: (title exactly as in PROGRAMS subs, slug, tab label). Shared sub-programs live under one
# program only; the other program lists them under Related.
SUB_TABS = {
 'resiliency': [('Tampa Bay Regional Resiliency Coalition','coalition','Coalition'),('Regional Resiliency Action Plan','action-plan','Action Plan'),('Tampa Bay Coastal Master Plan','coastal-master-plan','Coastal Master Plan'),('Vulnerability Assessments','vulnerability','Vulnerability Assessments'),('Military Installation Resilience Review','military','Military Review'),('Regional Resiliency Leadership Summit','summit','Summit')],
 'emergency': [('Disaster Preparedness and Recovery','preparedness','Preparedness and Recovery'),('Project Phoenix Hurricane Simulation','phoenix','Project Phoenix'),('Hazard Mitigation and Vulnerability Assessments','mitigation','Hazard Mitigation'),('Local Emergency Planning Committee','lepc','LEPC'),('Hurricane Resource Hub','hurricane-hub','Hurricane Hub'),('Disaster Recovery Hub','recovery-hub','Recovery Hub')],
 'environment': [('Agency on Bay and Coastal Management','abcm','ABCM'),('Stormwater Outreach and Education Funding','stormwater-grants','Stormwater Grants'),('Stormwater Management Public Education and Training Committee','stormwater-committee','Stormwater Committee'),('Bay Soundings','bay-soundings','Bay Soundings'),('Clean Air Tampa Bay Climate Action Plan','clean-air','Clean Air Tampa Bay')],
 'economy': [('Economic Development District (CEDS and EDA)','edd','Development District'),('Economic and Fiscal Impact Analysis','impact-analysis','Impact Analysis'),('Business Continuity and Disaster Recovery','business-continuity','Business Continuity'),('Data Center Resource Hub','data-centers','Data Center Hub'),('Economic Prosperity Advisory Committee','prosperity-committee','Prosperity Committee')],
 'data': [('Regional GeoHub','geohub','GeoHub'),('Web Maps and StoryMaps','web-maps','Web Maps'),('Regional Indicators','indicators','Indicators'),('Tampa Bay Regional GIS Data and Technology Group','gis-group','GIS Group'),('Resilience Roadmap','roadmap','Roadmap'),('DRI Boundaries','dri','DRI'),('Planning and Design Visualization','visualization','Visualization'),('StoryMaps and Resource Hubs','storymaps','StoryMaps'),('Drone Program','drones','Drones'),('Civic Tech Survey','survey','Survey')],
}
MERGED_SUBS = {('environment','abcm'): 'committee'}  # built by committee_page instead  # sub-programs whose page is a committee page
def sub_href(key, slug): return f'program-{key}-{slug}.html'
SUB_RELATED = {
 'environment': [('Tampa Bay Coastal Master Plan', sub_href('resiliency','coastal-master-plan'))],
 'economy': [('Regional Indicators', sub_href('data','indicators'))],
 'data': [('Vulnerability Assessments', sub_href('resiliency','vulnerability')),('Project Phoenix', sub_href('emergency','phoenix')),('Data Center Resource Hub', sub_href('economy','data-centers'))],
 'resiliency': [('Resilience Roadmap', sub_href('data','roadmap'))],
 'emergency': [('Business Continuity', sub_href('economy','business-continuity'))],
}
# Researched content per sub-page, keyed (program, slug); filled from the fact-checked drafts.
import json as _json
_SUBFILE = pathlib.Path(__file__).resolve().parents[2]/'content'/'subprograms.json'
SUBCONTENT = {tuple(k.split('/')): v for k, v in (_json.loads(_SUBFILE.read_text()).items() if _SUBFILE.exists() else [])}
_VALFILE = pathlib.Path(__file__).resolve().parents[2]/'content'/'value.json'
VALUE = _json.loads(_VALFILE.read_text()) if _VALFILE.exists() else {}
def _val(key):
    v = VALUE.get(key)
    return VALUE.get(v) if isinstance(v, str) else v
def value_key(*keys):
    return next((k for k in keys if _val(k)), None)
def _val_parts(v):
    cards = ''.join(f'<li><h3>{h}</h3><p>{v[k]}</p></li>' for h, k in [('For Member Governments', 'members'), ('For Residents', 'public'), ('For the Region', 'region')])
    proof = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in v.get('proof', []))
    return cards, (f'<ul class="val-proof">{proof}</ul>' if proof else '')
VAL_MORE = '<p class="val-more"><a href="membership.html">How Council membership pays off</a></p>'
def value_band(key):
    v = _val(key)
    if not v: return ''
    cards, proof = _val_parts(v)
    return f'<section class="val" aria-labelledby="val-h"><div class="wrap"><p class="val-eye">Why It Matters</p><h2 id="val-h">{v["title"]}</h2><p class="val-lede">{v["lede"]}</p><ul class="val-cards">{cards}</ul>{proof}{VAL_MORE}</div></section>'
def value_doc(key, media=''):
    v = _val(key)
    if not v: return ''
    cards, proof = _val_parts(v)
    return f'<p class="doc-lead">{v["title"]}</p><p>{v["lede"]}</p>{media}<ul class="val-list">{cards}</ul>{proof}{VAL_MORE}'
VAL_CSS = '''
  .val{background:var(--mist);padding:3.5rem 0}
  .val-eye{margin:0 0 .4rem;font-size:.78rem;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:var(--teal)}
  .val h2{margin:0 0 .75rem;color:var(--night);font-size:clamp(1.6rem,2.8vw,2.2rem)}
  .val-lede{margin:0 0 2rem;max-width:68ch;font-size:1.1rem;line-height:1.6}
  .val-cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.25rem}
  .val-cards li{background:#fff;border-radius:10px;padding:1.35rem 1.4rem;border-top:4px solid var(--sun)}
  .val-cards h3{margin:0 0 .5rem;font-size:1.05rem;color:var(--night)}
  .val-cards p{margin:0;line-height:1.55;color:var(--ink-2)}
  .val-list{list-style:none;margin:1.25rem 0 0!important;padding:0!important;display:grid;gap:.75rem}
  .val-list li{background:var(--mist);border-left:4px solid var(--sun);border-radius:0 8px 8px 0;padding:1rem 1.2rem;margin:0}
  .val-list h3{margin:0 0 .3rem!important;font-size:1rem!important;color:var(--night)}
  .val-list p{margin:0!important;font-size:1rem!important;line-height:1.55;color:var(--ink-2)}
  .val-proof{list-style:none;margin:1.75rem 0 0!important;padding:1.5rem 0 0!important;border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.25rem}
  .val-proof li{margin:0}
  .val-proof b{display:block;font:900 clamp(1.3rem,2.2vw,1.75rem)/1.15 Merriweather,serif;color:var(--teal)}
  .val-proof span{display:block;margin-top:.3rem;font-size:.92rem!important;line-height:1.4;color:var(--ink-2)}
  .val-more{margin:1.5rem 0 0!important;font-weight:700}
  @media (max-width:860px){.val-cards,.val-proof{grid-template-columns:1fr}}
  .doc-sec .cvid{margin:1.25rem 0 0;max-width:440px}
  .doc-sec .cw-cards{grid-template-columns:repeat(2,minmax(0,1fr));padding:0}
  @media (max-width:600px){.doc-sec .cw-cards{grid-template-columns:1fr}}
  .doc-aside .ab-links{font-size:.95rem;line-height:1.9;margin:.75rem 0 0}
  .doc-aside dl{margin:.25rem 0 0}
  .doc-aside dt{font-weight:700;color:var(--night);font-size:.92rem;margin-top:.6rem}
  .doc-aside dd{margin:0;font-size:.92rem;color:var(--ink-2)}
  .doc-aside hr{border:0;border-top:1px solid var(--line);margin:1rem 0}
  .doc-aside .contact{background:none;padding:0;margin:0}
  .doc-aside .contact .who{display:block}
  .doc-aside .contact .who .av{margin-bottom:.6rem}
  .doc-aside .contact .who span{display:block}
  .doc-aside .contact a[href^=mailto]{display:inline-block;word-break:break-all}
  .doc-aside .rel{margin-top:1.25rem}
  .doc-sec .sub-offer{margin:.5rem 0 1rem;padding:0}
  .doc-sec .sub-cta{margin-top:1.5rem}
  .doc-sec .ab-subs,.doc-sec .ab-docs{grid-template-columns:1fr;padding:0}
  .doc-sec .c-orgs{padding-top:1.5rem;width:auto}
  .doc-sec .c-cols{columns:2 220px}
  .doc-sec .c-mat,.doc-sec .c-docs{padding-left:0}
  .doc-sec .c-mat li{max-width:none}
  .doc-sec .evrow{max-width:none}
'''
CUR = ' aria-current="page"'
def ptabs(key, d, cur_slug=None):
    items = [('Overview', f'program-{key}.html', cur_slug is None)] + [(tab, sub_href(key, slug), slug == cur_slug) for _t, slug, tab in SUB_TABS[key]]
    lis = ''.join(f'<li><a href="{h}"{CUR if on else ""}>{t}</a></li>' for t, h, on in items)
    js = "<script>(function(){var n=document.currentScript.previousElementSibling,u=n.querySelector('ul'),c=u.querySelector('[aria-current]');if(c){var l=c.parentElement;if(l.offsetLeft+l.offsetWidth>u.clientWidth-24)u.scrollLeft=l.offsetLeft-16;}function f(){n.classList.toggle('at-end',u.scrollLeft+u.clientWidth>=u.scrollWidth-4)}u.addEventListener('scroll',f);addEventListener('resize',f);f()})();</script>"
    return f'<nav class="ptabs" aria-label="{d["title"]} sections"><ul>{lis}</ul></nav>{js}'
# Sub-pages whose contact differs from the program's
SUB_CONTACT = {('environment','clean-air'): ('Savanah Battreall','Sustainability Planner','727-570-5151 ext. 31 · savanah@tbrpc.org')}
_GIS = ('Ashley Mott, GISP','GIS Director','727-570-5151 ext. 70 · ashley@tbrpc.org')
SUB_CONTACT.update({('data', sl): _GIS for sl in ('geohub','web-maps','indicators','gis-group','roadmap','dri')})
def contact_box(d):
    who = ''
    for cn, ct, cp in (d.get('contacts') or [d['contact']]):
        ini = ''.join(w[0] for w in cn.split()[:2])
        who += f'<div class="who">{(f'<img class="av" src="{staff_photo(cn)}" alt="" width="56" height="56">' if staff_photo(cn) else f'<span class="av" aria-hidden="true">{ini}</span>')}<div><b>{cn}</b><span>{ct}</span><span>{cp}</span></div></div>'
    return f'<div class="contact">{who}<a class="btn btn-outline" href="staff.html">Program Staff</a></div>'
def rel_box(heading, links):
    if not links: return ''
    lis = ''.join(f'<li><a href="{h}">{t}{SVG_ARROW}</a></li>' for t, h in links)
    return f'<div class="rel"><h2>{heading}</h2><ul>{lis}</ul></div>'
PROG_SUB_ALL=[('All Services','services.html'),('Resiliency Planning','program-resiliency.html'),('Emergency Management','program-emergency.html'),('Environmental Planning','program-environment.html'),('Economic Development','program-economy.html'),('Data & Technology','program-data.html'),('Projects','projects.html')]
def prog_sub(cur): return [(t,h,t==cur) for t,h in PROG_SUB_ALL]
def program_page(key,d):
    cn,ct,cp=d['contact']; ini=''.join(w[0] for w in cn.split()[:2]) if 'confirmed' not in cn else '?'
    subs=''.join(f'<li><img src="img/{img if img.endswith((".jpg",".png")) else "map.jpg"}" alt="" width="700" height="438" loading="lazy"><div class="t"><h3><a href="{href}">{t}</a></h3><p>{x}</p></div></li>' for img,t,x,href in d['subs'])
    projs=''.join(card3(i,k,t,x,m,'project.html') for i,k,t,x,m in d['projects'])
    news=''.join(f'<li><time datetime="{dt}">{_dt.date.fromisoformat(dt).strftime("%B %d, %Y").replace(" 0"," ")}</time><h3><a href="article.html">{t}</a></h3></li>' for dt,t in d['news'])
    meets=''.join(evrow2(m,dd,ty,t,x,[('Details','event.html')]) for m,dd,ty,t,x in d['meetings'])
    body=f"""
  <section class="page-hero has-tabs" aria-labelledby="ph"><img src="img/{d['hero']}" alt="" width="900" height="594"><div class="wrap">{crumbs(("Home","index.html"),("What We Do","services.html"),(d['title'],None))}<h1 id="ph">{d['title']}</h1><p>{d['lead']}</p>{ptabs(key,d)}</div></section>
  <div class="wrap lead-row">
    <div class="prose">{para(*d['body'])}<p><a class="btn btn-dark" href="request-assistance.html">Request Technical Assistance</a></p></div>
    <div class="sub-side">{contact_box(d)}{rel_box("Related", SUB_RELATED.get(key, []))}</div>
  </div>
  {value_band('program:'+key)}
  <section class="band" aria-labelledby="pr-h"><div class="wrap"><div class="sec-head"><h2 id="pr-h">Recent Projects</h2><a href="projects.html">All {d['title']} Projects</a></div><ul class="cards3">{projs}</ul></div></section>
  <section class="band" style="padding-top:0" aria-label="News and meetings"><div class="wrap two-col" style="grid-template-columns:1fr 1fr">
    <div><div class="sec-head"><h2>Latest News</h2><a href="news.html">All News</a></div><ul class="news-list">{news}</ul></div>
    <div><div class="sec-head"><h2>Upcoming Meetings</h2><a href="events.html">Calendar</a></div><ul style="list-style:none;margin:0;padding:0">{meets}</ul></div>
  </div></section>
"""
    (OUT/f'program-{key}.html').write_text(page(f"{d['title']} | TBRPC Concept B", f"Concept B, {d['title']} program page. Content drawn from the live site and the Initiatives Plan; contacts marked to be confirmed need staff review.", PROG_CSS + NARROW_CSS + VAL_CSS, '<!--wide-->' + body + EMAIL_BAND, '', prog_sub(d['title'])))
for k,d in PROGRAMS.items(): program_page(k,d)
print(f'built {len(PROGRAMS)} program pages')
# Civic Technology and Maps and Data merged into Data & Technology: old addresses forward to the new pages
def _moved(old, new, name):
    (OUT/old).write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{new}"><meta http-equiv="refresh" content="0; url={new}"></head><body><p>This page has moved to <a href="{new}">{name}</a>.</p></body></html>')
for _old in ('civictech', 'maps'): _moved(f'program-{_old}.html', 'program-data.html', 'Data & Technology')
for _slug in ('visualization','storymaps','drones','survey'): _moved(f'program-civictech-{_slug}.html', f'program-data-{_slug}.html', 'Data & Technology')
for _slug in ('geohub','web-maps','indicators','gis-group','roadmap','dri'): _moved(f'program-maps-{_slug}.html', f'program-data-{_slug}.html', 'Data & Technology')

# ============================================================ DEVELOPMENT DISTRICT (CEDS) EXTRAS
CEDS_GOALS = [
 ('Diversified Economy','Support a diversified economy by expanding the quantity and quality of job opportunities.','Recruit faculty to higher education institutions; market the region to relocating firms.','Gross Regional Product; jobs and wages by industry'),
 ('Business Retention and Trade','Support programs, including international trade, that retain, expand, and attract businesses.','Technical assistance to partners such as CAMLS, the Tampa Bay Export Alliance, the airport, and the port.','Trade balance; location quotients'),
 ('Small and Disadvantaged Business','Improve the capacity of small businesses, disadvantaged businesses, and businesses in distressed and redeveloping communities.','Support USF, HCC, and others with technical help and grant opportunities.','Poverty; ALICE households'),
 ('Partnerships','Keep improving existing partnerships and create new ones to meet the region’s economic challenges.','Host regional round tables on topics of mutual interest.','Regional round tables held'),
 ('Skilled Workforce','Prepare a skilled workforce through education, training, and attracting and keeping qualified workers.','Help CareerSource and others measure their programs’ workforce impact.','Employment and wages by occupation'),
 ('Infrastructure and Land Use','Keep a superior public infrastructure network with supportive land use rules for target industries and public safety.','Regional land use inventories and transportation impact studies.','Annual building permits'),
 ('Shared Data','Support shared collection of data on ready sites and workforce, and a complete regional workforce training ecosystem.','Coordinate data sharing with partners.','Regional Indicators updated'),
 ('Quality of Life','Promote affordable housing, quality education and health care, culture, tourism, and recreation.','Prepare annual data updates of the CEDS.','Housing price; median rent; income per capita'),
 ('Natural Resources','Promote sustainable use of natural resources, especially water and green building.','Ongoing monitoring programs and studies.','Seagrass acres; water use'),
 ('Agriculture','Maintain and expand agriculture, with an emphasis on locally sourced food and products.','Consider local food sources, including urban agriculture, in land use decisions.','Farm acreage and sales'),
 ('Continuity and Recovery','Educate governments and businesses on continuity and recovery plans and support them after disasters.','Informational programs, data updates, and studies.','Disaster recovery dollars by county'),
 ('Multimodal Transportation','Promote a regional view of transit, highway, seaport, airport, rail, broadband, and trail networks.','Encourage design charrettes and other public input on projects.','Commute times; broadband access'),
 ('Economic Resilience','Make the economy more resilient to disasters and economic change through business preparedness.','Informational programs, data updates, and studies.','Days above 90°F; flood exposure'),
 ('Investment and Funding','Encourage investment through public-private partnerships and state and federal funding.','Regular discussions of projects, coalitions, and funding with stakeholders.','EDA and grant dollars to the region'),
]
CEDS_TIMELINE = [
 ('done','February 2021','EDA Planning Grant','EDA awards the Council a three-year planning investment to update the CEDS for the six-county district.',None),
 ('done','2021 to 2022','Stakeholder Input','Partners and stakeholders help shape the 2022 Major Update and agree on its goals.',None),
 ('done','August 2022','Data and SWOT Analysis','Staff compile key economic indicators, an evaluation framework of regional indicators, and a SWOT analysis.',None),
 ('done','October 10, 2022','Council Adoption','The Council adopts the 2022 CEDS, active 2023 to 2027.',('Read the 2022 CEDS','https://tbrpc.org/wp-content/uploads/2023/04/2022-Comprehensive-Economic-Development-Strategy-CEDS-TBRPC.pdf')),
 ('done','2023 to 2026','Annual Updates','The CEDS is refreshed with current data and stakeholder input each year.',None),
 ('done','September 14, 2026','CEDS Committee Meeting','First committee meeting of the update cycle.',('Meeting materials','https://tbrpc.org/document/ceds-committee-september-14-2026/')),
 ('done','November 9, 2026','CEDS Committee: Workforce Constraints','Housing, affordability, and childcare as workforce constraints, with SWOT activities and solution brainstorming.',('Meeting materials','https://tbrpc.org/document/ceds-committee-november-9-2026/')),
 ('next','To be scheduled','Draft Strategy and Public Comment','The draft is posted for at least 30 days of public comment before adoption.',None),
 ('later','To be scheduled','Council Adoption and Submission to EDA','The Council adopts the strategy and the district submits it to EDA.',None),
 ('later','2027','Next Five-Year Update Due','The 2022 CEDS runs through 2027; EDA requires a full update at least every five years.',None),
]
CEDS_DOCS = [
 ('Tampa Bay Comprehensive Economic Development Strategy (current)','Current','https://tbrpc.org/document/ceds-tbrpc/','Strategy'),
 ('2022 CEDS Major Update, adopted October 10, 2022','2022','https://tbrpc.org/wp-content/uploads/2023/04/2022-Comprehensive-Economic-Development-Strategy-CEDS-TBRPC.pdf','Strategy'),
 ('CEDS Committee, November 9, 2026: meeting materials','2026','https://tbrpc.org/document/ceds-committee-november-9-2026/','Meeting'),
 ('CEDS Committee, September 14, 2026: meeting materials','2026','https://tbrpc.org/document/ceds-committee-september-14-2026/','Meeting'),
 ('Tampa Bay Economic Development District CARES Act Report','2022','https://tbrpc.org/document/tampa-bay-economic-development-district-cares-act-report/','Report'),
]
def _ceds_timeline():
    lab = {'done': 'Done', 'next': 'Next', 'later': 'Upcoming'}
    out = ''
    for st, when, name, text, link in CEDS_TIMELINE:
        a = f'<a href="{link[1]}">{link[0]}</a>' if link else ''
        out += f'<li class="tl-{st}"><span class="tl-dot" aria-hidden="true"></span><div><span class="tl-when">{when} <b class="tl-st">{lab[st]}</b></span><h3>{name}</h3><p>{text}</p>{a}</div></li>'
    return f'<ol class="ceds-tl">{out}</ol>'
def _ceds_goals():
    out = ''
    for i, (name, goal, action, measure) in enumerate(CEDS_GOALS, 1):
        out += f'<details class="goal"><summary><span class="gn">{i}</span><span>{name}</span></summary><p>{goal}</p><dl><dt>Example action</dt><dd>{action}</dd><dt>How we track it</dt><dd><a href="vital-signs.html#ceds">{measure}</a></dd></dl></details>'
    return out
def _ceds_docs():
    rows = ''.join(f'<tr><td data-label="Document"><a href="{u}">{t}</a></td><td data-label="Year">{y}</td><td data-label="Type">{k}</td></tr>' for t, y, u, k in CEDS_DOCS)
    return f'<table class="tbl"><thead><tr><th scope="col">Document</th><th scope="col">Year</th><th scope="col">Type</th></tr></thead><tbody>{rows}</tbody></table>'
CEDS_PAST = [('Nov','9','CEDS Committee: Workforce Constraints','Monday, November 9, 2026, 10:00 a.m. · Council Chambers and Online (Zoom)','https://tbrpc.org/document/ceds-committee-november-9-2026/'),
             ('Sep','14','CEDS Committee','Monday, September 14, 2026, 10:00 a.m. · Council Chambers and Online (Zoom)','https://tbrpc.org/document/ceds-committee-september-14-2026/')]
IMPACT_DATA = {  # sample values for the concept dashboard; real values come from Council grant records
 'years': ['2022-23','2023-24','2024-25','2025-26'],
 'projects': [18,22,19,24], 'revenue': [2.1,2.6,2.4,3.0], 'dues': [0.42,0.43,0.44,0.45], 'letters': [6,9,7,11],
 'sources': [['U.S. EDA',0.9],['FloridaCommerce',0.7],['Local contracts',0.6],['Other federal',0.5],['Foundations',0.3]],
 'counties': [['Hillsborough',0.8],['Pinellas',0.7],['Pasco',0.5],['Manatee',0.4],['Hernando',0.3],['Citrus',0.3]],
}
CEDS_EXTRA = f"""
  <section class="band ceds-band" aria-labelledby="tl-h"><div class="wrap ceds-grid">
    <div><div class="sec-head"><div><h2 id="tl-h">How the CEDS Is Updated</h2><p>The full strategy is rewritten at least every five years and refreshed each year. Here is where the current cycle stands.</p></div></div>{_ceds_timeline()}</div>
    <aside class="ceds-side">
      <div class="side-box" style="position:static"><h2>CEDS at a Glance</h2><ul class="glance"><li><b>14</b><span>goals</span></li><li><b>6</b><span>counties</span></li><li><b>2022</b><span>last major update</span></li><li><b>2027</b><span>next full update due</span></li></ul>
        <a class="btn btn-dark" href="https://tbrpc.org/document/ceds-tbrpc/" style="width:100%;justify-content:center">Read the Current CEDS</a></div>
      <div class="side-box" style="position:static;margin-top:1.25rem"><h2>CEDS Committee</h2><p style="margin:0 0 .5rem">Meetings are open to the public, in the Council Chambers and online.</p>
        <ul class="mev-list light">{''.join(f'<li class="mev"><span class="d" style="background:{ev_style("Economic Prosperity")[0]};color:#fff"><span>{m}</span><b>{d}</b></span><div><a href="{u}">{t}</a><span>{w}</span><span><a href="{u}">Meeting materials</a></span></div></li>' for m,d,t,w,u in CEDS_PAST)}</ul>
        <p class="hint">Next meeting to be announced. <a href="subscribe.html">Get meeting notices</a> or see <a href="events.html?tag=economy">all Economic Development meetings</a>.</p></div>
    </aside></div></section>
  <section class="band" style="padding-top:0" aria-labelledby="goals-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="goals-h">Goals and How We Measure Them</h2><p>The 14 goals of the 2022 CEDS. Each goal links to the CEDS indicators that track it on the Regional Indicators page.</p></div><a href="vital-signs.html#ceds">All CEDS Indicators</a></div>
    <div class="goals">{_ceds_goals()}</div></div></section>
  <section class="band dark-band" aria-labelledby="imp-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="imp-h">Economic Impact of the District</h2><p>What the district brings to its member governments each year. <span class="sample">Sample values</span> This concept would draw on the Council’s grant and contract records.</p></div></div>
    <div class="imp-years" role="group" aria-label="Fiscal year">{''.join(f'<button type="button" data-i="{i}" aria-pressed="{str(i==3).lower()}">{y}</button>' for i,y in enumerate(IMPACT_DATA['years']))}<button type="button" data-i="all" aria-pressed="false">All Years</button></div>
    <ul class="imp-kpis"><li><b id="k-roi">—</b><span>returned per $1 of member dues</span></li><li><b id="k-rev">—</b><span>grant and contract revenue</span></li><li><b id="k-proj">—</b><span>projects for member governments</span></li><li><b id="k-let">—</b><span>CEDS consistency letters</span></li></ul>
    <div class="imp-charts"><div><h3>By Funding Source</h3><ul class="bars" id="b-src"></ul></div><div><h3>By County</h3><ul class="bars" id="b-cty"></ul></div></div>
    <p class="imp-note">Return per $1 = (revenue − member dues) ÷ member dues. Regional projects are split evenly across the six counties so dollars are not counted twice.</p>
  </div></section>
  <section class="band" aria-labelledby="docs-h"><div class="wrap ceds-grid">
    <div><div class="sec-head"><div><h2 id="docs-h">CEDS Documents</h2><p>The current strategy, earlier editions, and committee materials. Older editions are available on request.</p></div></div>{_ceds_docs()}</div>
    <aside class="ceds-side"><div class="side-box" style="position:static"><h2>Take Part</h2><ul class="cp-links"><li><a href="request-assistance.html">Request a CEDS consistency letter{SVG_ARROW}</a></li><li><a href="contact.html">Suggest a project for the CEDS{SVG_ARROW}</a></li><li><a href="contact.html">Join the CEDS Committee{SVG_ARROW}</a></li><li><a href="subscribe.html">Get CEDS meeting notices{SVG_ARROW}</a></li></ul></div></aside>
  </div></section>
  <script>(function(){{ const D={__import__('json').dumps(IMPACT_DATA)}, bs=[...document.querySelectorAll('.imp-years button')];
    const money=v=>'$'+v.toFixed(1)+'M', sum=a=>a.reduce((x,y)=>x+y,0);
    function bars(id,rows,scale){{ const max=Math.max(...rows.map(r=>r[1]*scale)); document.getElementById(id).innerHTML=rows.map(r=>'<li><span>'+r[0]+'</span><i style="--w:'+(r[1]*scale/max*100).toFixed(0)+'%"></i><b>'+money(r[1]*scale)+'</b></li>').join(''); }}
    function show(i){{ const all=i==='all', idx=all?D.years.map((_,j)=>j):[+i];
      const rev=sum(idx.map(j=>D.revenue[j])), dues=sum(idx.map(j=>D.dues[j]));
      document.getElementById('k-roi').textContent='$'+Math.round((rev-dues)/dues);
      document.getElementById('k-rev').textContent=money(rev);
      document.getElementById('k-proj').textContent=sum(idx.map(j=>D.projects[j]));
      document.getElementById('k-let').textContent=sum(idx.map(j=>D.letters[j]));
      const k=rev/sum(D.sources.map(r=>r[1])); bars('b-src',D.sources,k); bars('b-cty',D.counties,k); }}
    bs.forEach(b=>b.addEventListener('click',()=>{{ bs.forEach(x=>x.setAttribute('aria-pressed',String(x===b))); show(b.dataset.i); }})); show('3'); }})();</script>
"""
CEDS_CSS = r"""
  .ceds-grid{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:clamp(2rem,5vw,5rem);align-items:start}
  .ceds-side .cp-links{list-style:none;margin:.5rem 0 0;padding:0}
  .ceds-side .cp-links li{border-top:1px solid var(--line)}
  .ceds-side .cp-links a{display:flex;justify-content:space-between;gap:.75rem;align-items:center;padding:.6rem 0;font-weight:600;text-decoration:none;color:var(--ink)}
  .ceds-side .cp-links a:hover{color:var(--teal);text-decoration:underline}
  .ceds-side .cp-links svg{width:14px;height:14px;flex:none;color:var(--teal)}
  .mev-list.light div>span a{font-weight:600;color:var(--teal);display:inline}
  .mev-list.light div>a{color:var(--night)!important}
  @media (max-width:420px){.bars li{grid-template-columns:96px minmax(0,1fr) 52px;gap:.5rem;font-size:.85rem}.imp-kpis{grid-template-columns:1fr 1fr;gap:.6rem}.imp-kpis li{padding:.9rem}}
  @media (max-width:960px){.ceds-grid{grid-template-columns:minmax(0,1fr)}}
  .ceds-tl{list-style:none;margin:0;padding:0 0 0 1.75rem;position:relative}
  .ceds-tl::before{content:"";position:absolute;left:.55rem;top:.4rem;bottom:.4rem;width:2px;background:var(--line)}
  .ceds-tl li{position:relative;padding:0 0 1.5rem}
  .tl-dot{position:absolute;left:-1.75rem;top:.25rem;width:1.15rem;height:1.15rem;border-radius:50%;background:#fff;border:3px solid var(--teal)}
  .tl-done .tl-dot{background:var(--teal)}
  .tl-next .tl-dot{background:var(--sun);border-color:var(--sun);box-shadow:0 0 0 5px rgba(227,165,56,.25)}
  .tl-later .tl-dot{border-color:var(--line)}
  .tl-when{display:block;font-size:.85rem;font-weight:700;color:var(--teal);letter-spacing:.02em}
  .tl-st{font-size:.7rem;text-transform:uppercase;letter-spacing:.06em;padding:.1rem .45rem;border-radius:3px;margin-left:.4rem;background:var(--mist);color:var(--night)}
  .tl-next .tl-st{background:var(--sun);color:var(--ink)}
  .ceds-tl h3{font-size:1.1rem;margin:.2rem 0 .25rem;color:var(--night)}
  .ceds-tl p{margin:0 0 .3rem;color:var(--ink-2);max-width:60ch;line-height:1.5}
  .ceds-tl a{font-weight:600}
  .glance{list-style:none;margin:0 0 1.25rem;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:.75rem}
  .glance b{display:block;font-size:1.6rem;color:var(--night);line-height:1.1}.glance span{font-size:.85rem;color:var(--ink-2)}
  .mev-list.light{list-style:none;margin:0;padding:0;display:grid;gap:.9rem}
  .mev-list.light .mev{display:grid;grid-template-columns:56px minmax(0,1fr);gap:.8rem;align-items:start}
  .mev-list.light .d{display:block;text-align:center;border-radius:6px;padding:.35rem .25rem;line-height:1.05}
  .mev-list.light .d span{display:block;font-size:.7rem;font-weight:700;text-transform:uppercase}.mev-list.light .d b{display:block;font-size:1.35rem;font-weight:800}
  .mev-list.light div>a{font-weight:700;color:var(--night);text-decoration:none;display:block;line-height:1.3}
  .mev-list.light div>span{display:block;font-size:.85rem;color:var(--ink-2);margin-top:.15rem}
  .goals{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.75rem 1.5rem}
  @media (max-width:860px){.goals{grid-template-columns:1fr}}
  .goal{border:1px solid var(--line);border-radius:8px;background:#fff}
  .goal summary{display:flex;gap:.8rem;align-items:center;padding:.85rem 1rem;cursor:pointer;font-weight:700;color:var(--night);list-style:none}
  .goal summary::-webkit-details-marker{display:none}
  .goal summary::after{content:"+";margin-left:auto;font-size:1.3rem;color:var(--teal)}
  .goal[open] summary::after{content:"\2212"}
  .gn{flex:none;width:2rem;height:2rem;border-radius:50%;background:var(--mist);display:grid;place-items:center;font-size:.9rem;color:var(--teal)}
  .goal p,.goal dl{margin:0 1rem .9rem 3.8rem;color:var(--ink-2);line-height:1.5}
  .goal dt{font-size:.78rem;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--teal);margin-top:.5rem}
  .goal dd{margin:0}
  .sample{display:inline-block;font-size:.72rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;background:var(--sun);color:var(--ink);padding:.1rem .45rem;border-radius:3px;margin-right:.3rem}
  .imp-years{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 1.5rem}
  .imp-years button{min-height:42px;padding:.3rem 1rem;border-radius:999px;border:1.5px solid rgba(255,255,255,.35);background:none;color:#fff;font:600 .92rem var(--sans);cursor:pointer}
  .imp-years button[aria-pressed="true"]{background:#fff;color:var(--night);border-color:#fff}
  .imp-kpis{list-style:none;margin:0 0 2rem;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1rem}
  @media (max-width:860px){.imp-kpis{grid-template-columns:1fr 1fr}}
  .imp-kpis li{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:8px;padding:1.1rem 1.2rem}
  .imp-kpis b{display:block;font-size:clamp(1.8rem,3vw,2.4rem);color:var(--sun);line-height:1.1}
  .imp-kpis span{font-size:.92rem;color:#C7D7DC}
  .imp-charts{display:grid;grid-template-columns:1fr 1fr;gap:2rem}
  @media (max-width:760px){.imp-charts{grid-template-columns:1fr}}
  .imp-charts h3{color:#fff;font-size:1.05rem;margin:0 0 .75rem}
  .bars{list-style:none;margin:0;padding:0;display:grid;gap:.55rem}
  .bars li{display:grid;grid-template-columns:130px minmax(0,1fr) 64px;gap:.75rem;align-items:center;color:#DCE7EA;font-size:.92rem}
  .bars i{display:block;height:14px;border-radius:3px;background:var(--teal-light);width:var(--w)}
  .bars b{color:#fff;font-weight:700;text-align:right}
  .imp-note{margin:1.5rem 0 0;font-size:.85rem;color:#A9C2C8}
"""
def sub_page(key, d, src_title, slug, tab):
    if (key, slug) in MERGED_SUBS: return
    sub = next((x for x in d['subs'] if x[1] == src_title), None)
    c = SUBCONTENT.get((key, slug), {})
    title = c.get('title') or src_title
    lede = c.get('lede') or (sub[2] if sub else '')
    paras = c.get('paragraphs') or [lede]
    offer = c.get('offerings') or []
    cta = c.get('cta') or ({'text': f'Go to {src_title}', 'href': sub[3]} if sub and sub[3] not in ('#', '') and not sub[3].startswith('program-') else None)
    rel = [(x['text'], x['href']) for x in c.get('related_links', [])]
    projs = [x for x in d['projects'] if x[2] in set(c.get('related_projects', []))]
    offer_html = f'<section class="help-box" aria-labelledby="help-h"><h2 id="help-h">Technical Services</h2><ul class="sub-offer">{"".join(f"<li>{o}</li>" for o in offer)}</ul></section>' if offer else ''
    cta_html = '<div class="sub-cta">' + (f'<a class="btn btn-dark" href="{cta["href"]}">{cta["text"]}</a>' if cta else '') + '<a class="btn btn-outline" href="request-assistance.html">Request Technical Assistance</a></div>'
    proj_html = f'<section class="band" aria-labelledby="pr-h"><div class="wrap"><div class="sec-head"><h2 id="pr-h">Related Projects</h2><a href="projects.html">All Projects</a></div><ul class="cards3">{"".join(card3(i,k2,t,x,m,"project.html") for i,k2,t,x,m in projs)}</ul></div></section>' if projs else '<div style="padding-bottom:4rem"></div>'
    secs = [('about', 'About', para(*paras) + cta_html)]
    if offer: secs.append(('services', 'Technical Services', f'<ul class="sub-offer">{"".join(f"<li>{o}</li>" for o in offer)}</ul>'))
    vk = value_key(f'sub:{key}/{slug}', f'program:{key}')
    if vk: secs.append(('value', 'Why It Matters', value_doc(vk)))
    body = f"""
  <section class="page-hero has-tabs" aria-labelledby="ph"><img src="img/{d['hero']}" alt="" width="900" height="594"><div class="wrap">{crumbs(("Home","index.html"),("What We Do","services.html"),(d['title'],f"program-{key}.html"),(title,None))}<h1 id="ph">{title}</h1><p>{lede}</p>{ptabs(key,d,slug)}</div></section>
  {doc_layout(secs, contact_box(dict(d, contacts=None, contact=SUB_CONTACT.get((key, slug), d["contact"]))) + rel_box("Related", rel))}
  {CEDS_EXTRA if (key, slug) == ('economy', 'edd') else ''}
  {proj_html}
"""
    (OUT/sub_href(key, slug)).write_text(page(f"{title} | {d['title']} | TBRPC Concept B", f"Concept B, {d['title']} sub-program page ({tab}). Content drawn from tbrpc.org and the Initiatives Plan; items needing staff review are listed in the build notes.", PROG_CSS + NARROW_CSS + CW_CSS + VAL_CSS + (CEDS_CSS if (key, slug) == ('economy', 'edd') else ''), body + EMAIL_BAND, '', prog_sub(d['title'])))

# ============================================================ COMMITTEE PAGES
COMMITTEES = {
 'council': dict(evname='Council Meeting', lede='The governing body of the agency. Members meet in public six times a year.', sub='Council', next_date='December 14, 2026 · 10:00 a.m.', next_where='Council Chambers and Online (Zoom)', rec='Council meeting recordings', past=[('Oct','12','Approved minutes and recording posted'),('Aug','10','Approved minutes and recording posted'),('Jun','8','Approved minutes and recording posted')], title='Tampa Bay Regional Planning Council', short='Council', hero='council.jpg', since='1962', when='Second Monday of February, April, June, August, October, and December, 10:00 a.m.', where='Council Chambers, Pinellas Park and online',
   purpose="The governing body of the agency. Elected officials appointed by six counties and 23 municipalities, three gubernatorial appointees, and three ex officio members meet in public six times a year and take regional positions on issues before the state and federal government.",
   members="Members are appointed by their county or city commission. The Governor appoints three citizen members. Ex officio members represent the Southwest Florida Water Management District, the Florida Department of Transportation, and the Florida Department of Environmental Protection.",
   chair=('Name to be confirmed','Chair'), staff=('Wren Krahl, CP-PHR','Executive Director · ext. 22')),
 'abcm': dict(evname='ABCM Meeting', lede="The Council's natural resources committee and the region's forum on Tampa Bay since 1985.", sub='ABCM', next_date='December 10, 2026 · 9:00 a.m.', next_where='Council Chambers and Online (Zoom)', rec='ABCM meeting recordings', title='Agency on Bay and Coastal Management', short='ABCM', hero='tarpon.jpg', since='1985', when='Second Thursday of each month, 9:00 a.m.', where='Council Chambers and Online (Zoom)',
   purpose="A forum for open discussion of issues facing the Tampa Bay estuary and a voice for the protection, restoration, and wise use of the bay. Instituted in 1985 as the first management entity for Tampa Bay, it is recognized for its part in establishing the statewide Surface Water Improvement and Management (SWIM) Program and the National Estuary Programs for Tampa Bay and Sarasota Bay.",
   members="Members represent recreational and commercial fisheries, industry, regulatory agencies, academic and scientific institutions, legislators, and local, regional, state, and federal governments. Formerly the Agency on Bay Management, it took its current name when it expanded to include Hernando and Citrus counties, the Sarasota Bay Estuary Program, and many Gulf beaches.",
   video=('o-jagPmozBM','Agency on Bay and Coastal Management: 40 Years of Stewardship'), chair=('Barbara Sheen Todd','Gubernatorial Appointee'), vice=('Woody Brown','Mayor of Largo'),
   extra=[('Subcommittees','Full Agency meetings usually alternate with meetings of its two subcommittees.<ul class="b"><li><b>Legislative Review Committee (LRC):</b> monitors state and federal legislation on Tampa Bay management issues and drafts new bay management legislation for approval by the Agency and the Council and sponsorship by key legislative leaders.</li><li><b>Natural Resources &amp; Environmental Impact Review (NR/EIR) Committee:</b> reviews significant developments and other projects involving Tampa Bay for environmental impacts and prepares formal comments to the Council or permitting agencies on mitigation and restoration. It also monitors and evaluates long-term issues affecting the management of Tampa Bay through proactive planning.</li></ul>')], staff=('Alana Todd','Principal Environmental Planner · ext. 40'),
   docs=[('Organizational Statement','https://tampabayplanning.sharepoint.com/:b:/s/Public/EePmd1inFUhPqTcv90PTBL4BFGvaOY1mo_MVtjakqRuztg?e=ZTm7HH','PDF'),('Operating Procedures','https://tampabayplanning.sharepoint.com/:b:/s/Public/EVGHK7RT-LNMqQYbpiG8AuQBwl1bNzw79XC-PQzrQWQ1dg?e=Fnw5Lr','PDF'),('2026 ABCM Strategic Plan','https://tampabayplanning.sharepoint.com/:b:/s/Public/IQDs5JV1ZFauRrbcP42Y95QGAUU7fsywM6sGC6ErMCFGKzM?e=fBNvSV','PDF')],
   reps=['Gubernatorial Appointee: Barbara Sheen Todd, Chair','Mayor: Woody Brown, Vice Chair'],
   orgs=['Audubon Florida', 'Black & Veatch', 'Citrus County', 'City of Clearwater', 'City of St. Petersburg', 'City of Tampa', 'Eckerd College', 'Environmental Protection Commission of Hillsborough County', 'Florida Department of Environmental Protection', 'Florida Department of Transportation', 'Florida Fish and Wildlife Conservation Commission', 'Friends of the Hillsborough River', 'Gulfstream Natural Gas', 'Hernando County', 'Hillsborough County', 'Hillsborough County City-County Planning Commission', 'Joe Island Clams', 'MacDill Air Force Base', 'Manatee County', 'Manatee Port Authority', 'Mosaic Company', 'Natural Resources Conservation Service', 'NOAA National Marine Fisheries Service', 'Pasco County', 'Pinellas County', 'Port of St. Petersburg', 'Port Tampa Bay', 'Sarasota Bay Estuary Program', 'Sierra Club', 'Southwest Florida Water Management District', 'Tampa Bay Conservancy', 'Tampa Bay Estuary Program', 'Tampa Bay Pilots Association', 'Tampa Bay Watch', 'Tampa Bay Water', 'Tampa Bay Waterkeeper', 'Tampa Electric Company', 'UF IFAS/FL Sea Grant', 'US Army Corps of Engineers', 'US Fish and Wildlife Service', 'US Geological Survey', 'USF College of Marine Science/PORTS'],
   signup='https://visitor.r20.constantcontact.com/manage/optin?v=001JXuPjrD-WUuC3Qyz0pbLOPAnPPlMWoikdwCD2rHbvaAvEhzbWudDUBJF2DZf7s5Eqc7_oUA_WSW9ZdXN6bs7UKLDKANjEaxjsqoQ3VvcnEQIfBEdunTqQKgnRqVH2QTDRj93rD4xAX7jTf7GICw99F6aWl9tqWpF',
   series='https://tbrpc.org/series/agency-on-bay-management-meeting/',
   materials=[('Septic to Sewer: Flyer and Social Media Graphics', 'https://tbrpc.org/document-library/?q=septic+to+sewer'), ('ABCM Meeting – December 10, 2026', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/IgCq4bFAfid4QpKGpzyinXs6AV4IawrdUuC8mkaWbKvYZtE?e=CMkPSj'), ('Legislative Review Committee – October 13, 2026', 'https://tampabayplanning.sharepoint.com/:b:/s/Public/IQC54L7HLyzHRZpFlXTdm5jSAYeNPwcZJEGcZQmf-4BqSrE?e=Lie4uT'), ('ABCM Meeting – September 10, 2026', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/IgDecpMOPKdjS5jhsY7vFpi0AZOSXilh74Vr3PS3eCscITI?e=aBjSP6'), ('ABCM Meeting – June 11, 2026', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/IgDDdJaAmK9OQp0IuS-nyOclATLy_4MOdiKk1Wfpi7ITZIE?e=XaLph0'), ('Legislative Review Committee', 'https://tampabayplanning.sharepoint.com/:w:/s/Public/IQB6zgoBy1MdR6gJp4_02k0PAfjDJ7lvT0YVWpeUTQL6TYk?e=jbEJ7a'), ('ABCM LRC Meeting – March 24, 2026', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/IgCkl9kybxeaSosE-Qd0tLkiAXqr8XryhHwkNPu3enV6-7Q?e=lhqfPv'), ('ABCM Meeting – March 12, 2026', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/IgABO8GG554MQJ5N2fqpopeTAaR5mcxXmyvtoMcEfFk4Z34?e=pEDMZu'), ('ABCM Meeting – December 11, 2025', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EhABERgnEexKiPR_OfXEL1cBrNjFQ6vigB7U_YLxXEH2BA?e=EvONeY'), ('ABCM NR/EIR Meeting – November 5, 2025', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/Em4CL08XTzVMvvu0OrR8QKEBuyGwUxTtu-_AVYEUZ7ieyw?e=9ns93g'), ('ABCM Meeting – September 11, 2025', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/ErbY_BCybbtMjidjC0thYRgBAhs2R7Zbr3yzK0HCtuRH4A?e=ZMyhHj'), ('ABCM Meeting – June 12, 2025', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EvA6up-hPjtCuJYDYNC56rMB3Y_jE5SgXyF_JRBbeXfwfQ?e=BjD5ea'), ('ABCM LRC Meeting – April 8, 2025', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EiFrzmzt6mNIpcb8J7R2SNQBb85EO84p9jbc58hLP6B0Dw'), ('ABCM Meeting – March 13, 2025', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/Ei-al5QN5tJApPGCIzZ_JfsBueeu2ZMRwOnfI6ubgci7dQ?e=uoMVai'), ('ABCM NR/EIR Meeting – February 19, 2025', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EltsnLHc_jdAlnu8z2yNccgBd01vonkU0Vn3KVT61Cnmog?e=mCcmOr'), ('ABCM LRC Meeting – January 14, 2025', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EsSTuVseCDlIllfQwNlrkdIB4aYgiId1NDsR1xpzDYp6yA?e=VoC5gC'), ('ABCM NR/EIR Meeting – October 2, 2024', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/El2u8TqWH7tOni_n-jch7ZEBKSxG6wH5D14PmDg6wHv-MA?e=dh4wET'), ('ABCM Meeting – September 12, 2024', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/Eh6q9wBtBzlMqq2UFwa89xkBZIDfTNHnVhfH3i7eL6PeXQ?e=oNGxDb'), ('ABCM Meeting – June 13, 2024', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/Ejiv8QqTRNJBkqtduOJ6vAQBLeI83o0rAr67HgAPhf4llA?e=HcPyWR'), ('ABM Meeting – March 14, 2024', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/ElP1tCXhA0FLlJ-X-TtPS6MBX5icmYjwEVmz3Gc-NtZOXA?e=QWcIbv'), ('ABM LRC Meeting – February 29, 2024', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EnVhuQkHGhBLo0AyL_zIBXsBIPXYzFZJraAfL84EOdLLWw?e=Div9c1'), ('ABM LRC Meeting – January 11, 2024', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EuMX6WPYoKdMtYLQpmuWGcYBk0FdxKaaNVhYA5NuWsIxDw?e=t2alzh'), ('ABM Meeting – December 14, 2023', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EoMy_tjJZhhDlb7za3K6NlMBPMm1DMGwAgfFTH5aCnmMUQ?e=TrF7ev'), ('ABM NR/EIR Meeting – November 1, 2023', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EjT2K5d7_FdLkVFAEHp7HIEBTjGOwyyi0fTk5zcfKf-4Ig?e=ZR1ZCn'), ('ABM Meeting – September 14, 2023', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EhpE1mZXX9dEptIUirupfkABigQEUCzjuHMQV7XquaSxRQ?e=gRszUw'), ('ABM NR/EIR Meeting – August 16, 2023', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/Erx8oYKOoV9Lr_6vk0G6DVYBiFOqFHt9Dd15q1pagdTH7g?e=zXiuxp'), ('ABM Meeting – June 8, 2023', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EnvykHTNw9lBj4lmipnOpIMBM_rc51808aCNDiCpWXyprw?e=Bbu8ww'), ('Artificial Turf Resources', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/Etw0jyPf3FFOjY7iUNS8cNABQgGgkB_z7qmtlya68Sw3EQ?e=cYMd8o'), ('ABM NR/EIR Meeting – March 29, 2023', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/Ek2BEh3QHoFIiN46A_qXglEBXV2O5M-j2Ibfs_Sa8cKhIQ?e=EfiQ60'), ('ABM Meeting – March 9, 2023', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/Eo43z8gbnNNHpqOhSbEPO98BmGpyE0cFswqtQ5wZvV8VSw?e=4NVpUI'), ('ABM LRC Meeting – February 16, 2023', 'https://tampabayplanning.sharepoint.com/:f:/s/Public/EnLfIeJpILdAgp5z7knMMLYB3GBxZNjAxa0X7QK-tKZmCA?e=ER31hX')],
   work=[('river.jpg','Strategic Plan','ABCM Strategic Plan','Regional goals for water quality, septic-to-sewer conversion, and the health of Tampa Bay.','abcm-strategic-plan.html','View the Plan'),
         ('s2s/costs.jpg','Outreach','Septic to Sewer Graphics','A flyer and social media graphics members can share with homeowners.','abcm-strategic-plan.html#graphics','See the Graphics'),
         ('seagrass.jpg','Resources','Resource Library','Tools, homeowner guides, research, and news, searchable by theme and type.','abcm-strategic-plan.html#lib','Browse Resources'),
         ('cover-region.jpg','Report','2023 Economic Valuation of Tampa Bay','What the bay is worth to the regional economy.','project.html','Read the Report')]),
 'coalition': dict(evname='Resiliency Coalition Meeting', lede='Local governments and partners planning together for sea level rise and extreme weather.', sub='Resiliency Coalition', next_date='January 21, 2027 · 10:00 a.m.', next_where='Council Chambers and Online (Zoom)', rec='Coalition meeting recordings', title='Tampa Bay Regional Resiliency Coalition', short='The Coalition', hero='summit.jpg', since='2018', when='Quarterly, plus work groups', where='Council Chambers and Online (Zoom)',
   purpose="Convenes local governments to coordinate their efforts and enhance their abilities to prepare, adapt, and mitigate for the effects of sea level rise and extreme weather in their communities and across the region. As of 2025, 7 counties, 26 municipalities, and more than 100 private-sector organizations have joined.",
   members="Counties and municipalities join by resolution; membership is free. Private-sector and institutional partners join as supporting members. Work groups on resilient infrastructure and stormwater, natural systems, social resilience, and the Coastal Master Plan meet between quarterly meetings.",
   chair=('Name to be confirmed','Chair'), staff=('Amy Bidwell','Manager of Resiliency and Emergency Management')),
 'lepc': dict(evname='LEPC Meeting', lede='Hazardous materials planning and right-to-know compliance for the region.', sub='LEPC', next_date='January 21, 2027 · 10:00 a.m.', next_where='Council Chambers and Online (Zoom)', rec='LEPC meeting recordings', title='Tampa Bay Local Emergency Planning Committee', short='LEPC', hero='standing-water.jpg', since='1988', when='Quarterly, third Thursday', where='Council Chambers and Online (Zoom)',
   purpose="Facilitates regional hazardous materials emergency response and compliance reporting, coordinates multi-jurisdictional full-scale hazmat exercises, and assists facilities to comply with the Florida Accidental Release Prevention and Risk Management Planning Act and the federal Emergency Planning and Community Right-to-Know Act.",
   members="Appointed by the State Emergency Response Commission from emergency management, fire service, law enforcement, health, industry, media, community groups, and facilities that store hazardous materials.",
   chair=('Name to be confirmed','Chair'), staff=('Charity Franks','Hazard Mitigation Planner and LEPC Coordinator · ext. 10')),
 'stormwater': dict(evname='Stormwater Committee Meeting', lede='Best practices, permitting support, and public education on stormwater.', sub='Stormwater', next_date='January 27, 2027 · 10:00 a.m.', next_where='Online (Zoom)', rec='Stormwater committee recordings', title='Stormwater Education and Training Committee', short='Stormwater Committee', hero='river.jpg', since='2000', when='Quarterly', where='Online (Zoom)',
   purpose="An FDOT-funded committee that shares best practices, supports permitting compliance, and advances public awareness of stormwater issues. The Council also administers an annual education grant that funds outreach projects in Pinellas, Hillsborough, and Pasco counties.",
   members="Stormwater and public education staff from local governments, the water management district, FDOT, and nonprofit partners.",
   chair=('Name to be confirmed','Chair'), staff=('Meghan Maraia Blancher','Coastal Ecologist · ext. 24')),
 'scenic': dict(evname='Scenic Highway Committee Meeting', lede='Stewardship of the Courtney Campbell Scenic Highway between Tampa and Clearwater.', sub='Scenic Highway', next_date='To be announced', next_where='Online and on the causeway', rec='Scenic Highway committee recordings', title='Courtney Campbell Scenic Highway Corridor Advisory Committee', short='Scenic Highway Committee', hero='pier.jpg', since='2005', when='Quarterly', where='Online and on the causeway',
   purpose="The Council is the Corridor Management Entity for the Courtney Campbell Scenic Highway between Tampa and Clearwater and staffs the advisory committee that stewards the causeway's trail, views, and visitor experience.",
   members="An alliance of volunteers representing local businesses and government agencies along the corridor.",
   chair=('Name to be confirmed','Chair'), staff=('Cara Woods Serra, AICP, CFM','Planning Director · ext. 28')),
}
COM_SUB_ALL=[('ABCM','program-environment-abcm.html'),('Strategic Plan','abcm-strategic-plan.html'),('Resiliency Coalition','committee-coalition.html'),('LEPC','committee-lepc.html'),('Stormwater','committee-stormwater.html'),('Scenic Highway','committee-scenic.html'),('Meeting Recordings','videos.html')]
def com_sub(cur): return [(t,h,t==cur) for t,h in COM_SUB_ALL]
CW_CSS = r"""
  .cw{padding-top:3rem}
  .cw h2{margin:0 0 1.1rem;color:var(--night);font-size:clamp(1.5rem,2.6vw,2rem)}
  .cw-cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1.25rem}
  .cw-cards a{display:flex;flex-direction:column;height:100%;border:1px solid var(--line);border-radius:10px;overflow:hidden;text-decoration:none;color:var(--ink);background:#fff;transition:box-shadow .2s,transform .2s}
  .cw-cards a:hover{box-shadow:0 10px 26px rgba(14,34,41,.14);transform:translateY(-2px)}
  .cw-cards img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
  .cw-cards .k{display:block;margin:1rem 1.15rem .25rem;font-size:.75rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--teal)}
  .cw-cards b{display:block;margin:0 1.15rem .35rem;font-size:1.2rem;color:var(--night);line-height:1.3}
  .cw-cards .x{display:block;margin:0 1.15rem;font-size:.95rem;line-height:1.5;color:var(--ink-2);flex:1}
  .cw-cards .go{display:inline-flex;align-items:center;gap:.4rem;margin:.9rem 1.15rem 1.15rem;font-weight:700;color:var(--teal)}
  .cw-cards .go svg{width:14px;height:14px}
  .cw-cards a:hover .go{text-decoration:underline}
  @media (max-width:900px){.cw-cards{grid-template-columns:1fr 1fr}}
  @media (max-width:600px){.cw-cards{grid-template-columns:1fr}}
"""
def work_html(d):
    w=d.get('work')
    if not w: return ''
    cards=''.join(f'<li><a href="{h}"><img src="img/{img}" alt="" width="900" height="506" loading="lazy"><span class="k">{k}</span><b>{t}</b><span class="x">{x}</span><span class="go">{cta}{SVG_ARROW}</span></a></li>' for img,k,t,x,h,cta in w)
    return f'<section class="cw" aria-labelledby="cw-h"><div class="wrap"><h2 id="cw-h">{d["short"]} Activities</h2><ul class="cw-cards">{cards}</ul></div></section>'
def video_html(d):
    v=d.get('video')
    if not v: return ''
    vid,t=v
    return f'<figure class="cvid"><div class="cvid-f"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{t}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div><figcaption>{t} <a href="https://www.youtube.com/watch?v={vid}">Watch on YouTube</a></figcaption></figure>'
CW_CSS += """
  .c-side{display:flex;flex-direction:column;gap:1.25rem;align-self:start}
  .c-side .side-box{position:static}
  .c-side .help-box{margin:0;max-width:none}
  .c-side .help-box .sub-offer{grid-template-columns:1fr}
  @media (max-width:860px){.two-col>.c-side{order:-1}}
  .c-pair{display:grid;grid-template-columns:1fr 1fr;gap:1rem 3rem;padding-top:2.5rem}
  .c-pair h2{margin-top:0}
  @media (max-width:860px){.c-pair{grid-template-columns:1fr}}
  .cvid{margin:1.75rem 0 .5rem}
  .cvid-f{position:relative;aspect-ratio:16/9;border-radius:10px;overflow:hidden;background:#0e2229}
  .cvid-f iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
  .cvid figcaption{margin-top:.6rem;font-size:.92rem;color:var(--ink-2)}
  .cvid figcaption a{margin-left:.4rem;font-weight:700}
"""
def docs_html(d):
    dd=d.get('docs')
    if not dd: return ''
    items=''.join(f'<li><a href="{u}"><span>{t}</span><small>{k}</small></a></li>' for t,u,k in dd)
    return f'<div class="prose"><h2>Governing Documents</h2><ul class="c-docs">{items}</ul><p class="c-note">The plan’s goals, resources, and graphics are also on the <a href="abcm-strategic-plan.html">Strategic Plan page</a>.</p></div>'
def orgs_html(d):
    o=d.get('orgs')
    if not o: return ''
    reps=''.join(f'<li>{r}</li>' for r in d.get('reps',[]))
    return f'<div class="wrap c-orgs"><details><summary><span>Member Organizations</span><small>{len(o)} organizations</small></summary><div class="c-orgs-b"><h3>Council Representation</h3><ul class="c-reps">{reps}</ul><h3>Member Organizations</h3><ul class="c-cols">{"".join(f"<li>{x}</li>" for x in o)}</ul></div></details></div>'
def materials_html(d):
    import re as _re
    rows=[]
    for n,u in d['materials']:
        m=_re.match(r'(.*?)\s+–\s+(\w+ \d+, (\d{4}))$',n)
        t,dt,yr=(m.group(1),m.group(2),m.group(3)) if m else (n,'',None)
        kind='Resource' if 'Meeting' not in t and 'Committee' not in t else 'LRC' if ('LRC' in t or 'Legislative' in t) else 'NR/EIR' if 'NR/EIR' in t else 'Full Agency'
        if yr is None: yr = rows[-1][0] if rows else '2026'
        rows.append((yr,t,dt,kind,u))
    def li(r):
        yr,t,dt,kind,u=r
        a=f'<a href="{u}">{"View Materials" if kind!="Resource" else "Open"}</a>' if u else '<span class="c-tbd">Link coming</span>'
        return f'<li><span class="c-k c-k-{ {'LRC':'legi','NR/EIR':'nrei','Resource':'reso'}.get(kind,'full') }">{kind}</span><span class="c-t">{t}{f"<small>{dt}</small>" if dt else ""}</span>{a}</li>'
    recent=[r for r in rows if r[0]=='2026']
    older=[r for r in rows if r not in recent]
    yrs=sorted({r[0] for r in older},reverse=True)
    older_html=''.join(f'<h3>{y}</h3><ul class="c-mat">{"".join(li(r) for r in older if r[0]==y)}</ul>' for y in yrs)
    return f'<h2>Meeting Materials &amp; Resources</h2><ul class="c-mat">{"".join(li(r) for r in recent)}</ul><details class="c-more"><summary>Earlier Meetings, {yrs[-1]} to {yrs[0]} ({len(older)})</summary>{older_html}</details>'
CW_CSS += """
  .c-docs{list-style:none;margin:0;padding:0;display:grid;gap:.6rem}
  .c-docs a{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:.85rem 1.1rem;border:1px solid var(--line);border-radius:8px;text-decoration:none;color:var(--night);font-weight:700;background:#fff}
  .c-docs a:hover{border-color:var(--teal);box-shadow:0 4px 14px rgba(14,34,41,.08)}
  .c-docs small{font-size:.72rem;font-weight:800;letter-spacing:.06em;color:var(--teal);background:var(--mist);padding:.15rem .5rem;border-radius:4px}
  .c-note{font-size:.95rem;color:var(--ink-2);margin-top:1rem}
  .c-orgs{padding-top:2rem}
  .c-orgs details{border:1px solid var(--line);border-radius:10px;background:#fff}
  .c-orgs summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:1rem;padding:1.1rem 1.4rem;font:700 1.25rem var(--serif,Merriweather,serif);color:var(--night)}
  .c-orgs summary::-webkit-details-marker{display:none}
  .c-orgs summary small{font:600 .9rem var(--sans);color:var(--ink-2)}
  .c-orgs summary::after{content:"+";margin-left:auto;font-size:1.5rem;color:var(--teal)}
  .c-orgs details[open] summary::after{content:"\\2212"}
  .c-orgs-b{padding:0 1.4rem 1.4rem}
  .c-orgs-b h3{font-size:.8rem;text-transform:uppercase;letter-spacing:.07em;color:var(--teal);margin:1rem 0 .5rem}
  .c-reps,.c-cols{list-style:none;margin:0;padding:0}
  .c-cols{columns:3 240px;column-gap:2rem}
  .c-reps li,.c-cols li{padding:.3rem 0;break-inside:avoid;line-height:1.4}
  .c-mat{list-style:none;margin:0;padding:0}
  .c-mat li{display:grid;grid-template-columns:7rem minmax(0,1fr) auto;gap:1rem;align-items:center;padding:.75rem 0;border-bottom:1px solid var(--line)}
  .c-t{font-weight:700;color:var(--night)}
  .c-t small{display:block;font-weight:400;color:var(--ink-2);font-size:.9rem}
  .c-k{justify-self:start;font-size:.72rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;padding:.2rem .55rem;border-radius:4px;background:var(--mist);color:var(--teal)}
  .c-k-legi{background:#FBEFD5;color:#7A5300}
  .c-k-nrei{background:#E3F1E6;color:#2F6B3B}
  .c-k-reso{background:#EEE;color:#444}
  .c-mat a{font-weight:700;white-space:nowrap}
  .c-tbd{font-size:.9rem;color:var(--ink-2)}
  .c-meet .prose{max-width:none}
  .c-meet .prose>p{max-width:72ch}
  .c-meet .c-mat li{max-width:none}
  .prose .c-mat,.prose .c-docs,.c-orgs .c-cols,.c-orgs .c-reps{padding-left:0}
  .c-more{margin-top:1rem}
  .c-more summary{cursor:pointer;font-weight:700;color:var(--teal);padding:.5rem 0}
  .c-more h3{margin:1.25rem 0 .25rem;font-size:1.05rem}
  @media (max-width:600px){.c-mat li{grid-template-columns:minmax(0,1fr) auto;row-gap:.35rem}.c-mat .c-k{grid-column:1/-1}}
"""
def abcm_body(d, hero):
    cn,ct=d['chair']; sn,st=d['staff']; vn,vt=d['vice']
    benefits=[x for x in SUBCONTENT.get(('environment','abcm'),{}).get('offerings',[]) if 'Committee' not in x]
    subs=[('Legislative Review Committee','LRC','Monitors state and federal legislation on Tampa Bay management issues and drafts new bay management legislation for approval by the Agency and the Council and sponsorship by key legislative leaders.'),
          ('Natural Resources & Environmental Impact Review Committee','NR/EIR','Reviews significant developments and other projects involving Tampa Bay for environmental impacts and prepares formal comments to the Council or permitting agencies on mitigation and restoration. Also monitors long-term issues affecting the bay through proactive planning.')]
    vid,vt2=d['video']
    otp=''.join(f'<li><a href="#{a}">{t}</a></li>' for a,t in [('about','About'),('activities','Activities'),('how','How It Works'),('materials','Meeting Materials')])
    return f"""
  {hero}
  <nav class="ab-otp" aria-label="On this page"><div class="wrap"><span>On this page</span><ul>{otp}</ul></div></nav>
  <div class="wrap two-col ab-intro" id="about">
    <div class="prose">
      <h2 style="margin-top:0">About the Agency</h2>
      <p>{d['purpose']}</p>
      <p>{d['members']}</p>
    </div>
    <aside class="side-box ab-next">
      <h2>Next Meeting</h2><p><b style="color:var(--night)">{d['next_date']}</b><br>{d['next_where']}</p>
      <a class="btn btn-dark" href="event.html">Agenda & Join Link</a>
      <p class="ab-links"><a href="{d['series']}">All upcoming meetings</a><br><a href="{d['signup']}">Get meeting notices by email</a></p>
      <hr><dl><dt>Chair</dt><dd>{cn}, {ct}</dd><dt>Vice Chair</dt><dd>{vn}, {vt}</dd><dt>Staff Contact</dt><dd>{sn}<br>{st}<br>727-570-5151</dd></dl>
    </aside>
  </div>
  <section class="ab-why" aria-labelledby="why-h"><div class="wrap ab-why-g">
    <figure class="cvid"><div class="cvid-f"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{vt2}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div><figcaption>{vt2} <a href="https://www.youtube.com/watch?v={vid}">Watch on YouTube</a></figcaption></figure>
    <div><h2 id="why-h">Member Benefits</h2><ul class="sub-offer">{''.join(f'<li>{x}</li>' for x in benefits)}</ul><a class="btn btn-outline" href="get-involved.html">Get Involved</a></div>
  </div></section>
  <div id="activities">{work_html(d)}</div>
  <section class="ab-how" id="how" aria-labelledby="how-h"><div class="wrap">
    <h2 id="how-h">How the Agency Works</h2>
    <p class="ab-lede">Full Agency meetings usually alternate with meetings of its two subcommittees.</p>
    <ul class="ab-subs">{''.join(f'<li><span class="c-k {"c-k-legi" if ab=="LRC" else "c-k-nrei"}">{ab}</span><h3>{n}</h3><p>{x}</p></li>' for n,ab,x in subs)}</ul>
    <h3 class="ab-h3">Governing Documents</h3>
    <ul class="c-docs ab-docs">{''.join(f'<li><a href="{u}"><span>{t}</span><small>{k}</small></a></li>' for t,u,k in d['docs'])}</ul>
  </div>{orgs_html(d)}</section>
  <section class="c-meet wrap" id="materials" style="padding-top:3.5rem;padding-bottom:4rem"><div class="prose">
    <h2 style="margin-top:0">Meetings</h2><p>{d['when'].rstrip('.')}. {d['where']}. All meetings are open to the public; agendas post seven days ahead. <a href="attend.html">How to attend</a>.</p>
    {materials_html(d)}
    <p style="margin-top:1rem"><a href="videos.html">All {d['rec']}</a> · <a href="meeting-materials.html">Meeting materials archive</a></p>
  </div></section>
"""
CW_CSS += """
  html{scroll-padding-top:90px}
  .ab-otp{border-bottom:1px solid var(--line);background:#fff}
  .ab-otp .wrap{display:flex;align-items:center;gap:1.25rem;flex-wrap:wrap;padding-top:.8rem;padding-bottom:.8rem}
  .ab-otp span{font-size:.75rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-2)}
  .ab-otp ul{list-style:none;margin:0;padding:0;display:flex;gap:.5rem 1.5rem;flex-wrap:wrap}
  .ab-otp a{font-weight:700;color:var(--teal)}
  .ab-intro{padding-top:3rem;padding-bottom:3rem}
  .ab-next{align-self:start}
  .ab-links{font-size:.95rem;line-height:1.9;margin:.9rem 0 0}
  .ab-why{background:var(--mist);padding:3rem 0}
  .ab-why-g{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:3rem;align-items:center}
  .ab-why .cvid{margin:0}
  .ab-why h2{margin:0 0 1rem;color:var(--night)}
  .ab-why .sub-offer{margin:0 0 1.5rem}
  .ab-how{padding-top:3.5rem}
  .ab-how h2{margin:0 0 .5rem}
  .ab-lede{color:var(--ink-2);margin:0 0 1.25rem;max-width:72ch}
  .ab-subs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:1.25rem}
  .ab-subs li{border:1px solid var(--line);border-radius:10px;padding:1.25rem 1.4rem;background:#fff}
  .ab-subs h3{margin:.6rem 0 .4rem;font-size:1.1rem;color:var(--night)}
  .ab-subs p{margin:0;color:var(--ink-2);line-height:1.55}
  .ab-h3{margin:2rem 0 .75rem;font-size:1.1rem;color:var(--night)}
  .ab-docs{grid-template-columns:repeat(3,minmax(0,1fr))}
  @media (max-width:860px){.ab-why-g,.ab-subs,.ab-docs{grid-template-columns:1fr}.ab-why-g{gap:1.75rem}}
"""
def _next_box(d):
    cn, ct = d['chair']; sn, st = d['staff']
    links = ''.join(f'<a href="{u}">{t}</a><br>' for t, u in [('All upcoming meetings', d.get('series')), ('Get meeting notices by email', d.get('signup'))] if u)
    vice = f'<dt>Vice Chair</dt><dd>{d["vice"][0]}, {d["vice"][1]}</dd>' if d.get('vice') else ''
    return (f'<h2>Next Meeting</h2><p><b style="color:var(--night)">{d["next_date"]}</b><br>{d["next_where"]}</p>'
            f'<a class="btn btn-dark" href="event.html">Agenda & Join Link</a>'
            + (f'<p class="ab-links">{links}</p>' if links else '')
            + f'<hr><dl><dt>Chair</dt><dd>{cn}, {ct}</dd>{vice}<dt>Staff Contact</dt><dd>{sn}<br>{st}<br>727-570-5151</dd></dl>'
            + '<hr><p>Interested in joining or presenting?</p><a class="btn btn-outline" href="get-involved.html">Get Involved</a>')
def _cards(d):
    m = _re.search(r'<ul class="cw-cards">.*?</ul>', work_html(d), _re.S)
    return m.group(0) if m else ''
def committee_doc(key, d, past):
    meet = (f'<p>{d["when"].rstrip(".")}. {d["where"]}. All meetings are open to the public; agendas post seven days ahead. <a href="attend.html">How to attend</a>.</p>')
    more = f'<p style="margin-top:1rem"><a href="videos.html">All {d["rec"]}</a> · <a href="meeting-materials.html">Meeting materials archive</a></p>'
    if key == 'abcm':
        subs = [('Legislative Review Committee', 'LRC', 'Monitors state and federal legislation on Tampa Bay management issues and drafts new bay management legislation for approval by the Agency and the Council and sponsorship by key legislative leaders.'),
                ('Natural Resources & Environmental Impact Review Committee', 'NR/EIR', 'Reviews significant developments and other projects involving Tampa Bay for environmental impacts and prepares formal comments to the Council or permitting agencies on mitigation and restoration. Also monitors long-term issues affecting the bay through proactive planning.')]
        vid, vt = d['video']
        media = f'<figure class="cvid"><div class="cvid-f"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{vt}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div><figcaption>{vt} <a href="https://www.youtube.com/watch?v={vid}">Watch on YouTube</a></figcaption></figure>'
        how = ('<p>Full Agency meetings usually alternate with meetings of its two subcommittees.</p>'
               + '<ul class="ab-subs">' + ''.join(f'<li><span class="c-k {"c-k-legi" if ab == "LRC" else "c-k-nrei"}">{ab}</span><h3>{n}</h3><p>{x}</p></li>' for n, ab, x in subs) + '</ul>'
               + '<h3>Governing Documents</h3><ul class="c-docs ab-docs">' + ''.join(f'<li><a href="{u}"><span>{t}</span><small>{k}</small></a></li>' for t, u, k in d['docs']) + '</ul>'
               + orgs_html(d))
        mats = materials_html(d).replace('<h2>Meeting Materials &amp; Resources</h2>', '<h3>Materials &amp; Resources</h3>')
        secs = [('about', 'About the Agency', f'<p>{d["purpose"]}</p><p>{d["members"]}</p>'),
                ('value', 'Why It Matters', value_doc('sub:environment/abcm', media)),
                ('activities', 'ABCM Activities', _cards(d)),
                ('how', 'How the Agency Works', how),
                ('meetings', 'Meetings & Materials', meet + mats + more)]
    else:
        secs = [('about', 'Purpose', f'<p>{d["purpose"]}</p>')]
        vk = value_key(f'committee:{key}')
        if vk: secs.append(('value', 'Why It Matters', value_doc(vk)))
        secs.append(('membership', 'Membership', f'<p>{d["members"]}</p>'))
        if d.get('work'): secs.append(('activities', f'{d["short"]} Activities', _cards(d)))
        secs.append(('meetings', 'Meetings', meet + f'<h3>Recent Meetings</h3><ul style="list-style:none;padding:0;margin:0">{past}</ul>' + more))
    return doc_layout(secs, _next_box(d))

def committee_page(key,d):
    cn,ct=d['chair']; sn,st=d['staff']
    past=''.join(evrow2(m,dd,'Meeting',d['evname'],x,[('Recording','recording.html'),('Materials','#')],True) for m,dd,x in (d.get('past') or [('Nov','12','Approved minutes and recording posted'),('Oct','8','Approved minutes and recording posted'),('Sep','10','Approved minutes and recording posted')]))
    body=f"""
  <section class="page-hero{' has-tabs' if key=='abcm' else ''}" aria-labelledby="ch"><img src="img/{d['hero']}" alt="" width="900" height="594"><div class="wrap">{crumbs(("Home","index.html"),("Governance","governance.html"),("Council Meetings",None)) if key=='council' else crumbs(("Home","index.html"),("What We Do","services.html"),("Environmental Planning","program-environment.html"),(d['title'],None)) if key=='abcm' else crumbs(("Home","index.html"),("Committees","governance.html#committees"),(d['short'],None))}<h1 id="ch">{d['title']}</h1><p>{d['lede']}</p>{ptabs('environment',PROGRAMS['environment'],'abcm') if key=='abcm' else ''}</div></section>
  <div class="wrap two-col" style="padding-top:3rem">
    <div class="prose">
      <h2 style="margin-top:0">Purpose</h2><p>{d['purpose']}</p>
      {video_html(d)}
      <h2>Membership</h2><p>{d['members']}</p>
    </div>
    <div class="c-side">
    <aside class="side-box">
      <h2>Next Meeting</h2><p><b style="color:var(--night)">{d['next_date']}</b><br>{d['next_where']}</p><a class="btn btn-dark" href="event.html">Agenda and Join Link</a>
      <hr><dl><dt>Established</dt><dd>{d['since']}</dd><dt>Chair</dt><dd>{cn}, {ct}</dd>{f'<dt>Vice Chair</dt><dd>{d["vice"][0]}, {d["vice"][1]}</dd>' if d.get('vice') else ''}<dt>Staff contact</dt><dd>{sn}<br>{st}<br>727-570-5151</dd></dl>
      <hr><p>Interested in joining or presenting?</p><a class="btn btn-outline" href="get-involved.html">Get Involved</a>{f'<p style="margin:.9rem 0 0"><a href="{d["signup"]}">Get ABCM meeting notices by email</a></p>' if d.get('signup') else ''}
    </aside>
      {(lambda o: f'<section class="help-box" aria-labelledby="help-h"><h2 id="help-h">Member Benefits</h2><ul class="sub-offer">{"".join(f"<li>{x}</li>" for x in o)}</ul></section>' if o else '')([x for x in SUBCONTENT.get(('environment',key),{}).get('offerings',[]) if 'Committee' not in x] if key=='abcm' else None)}
    </div>
  </div>
  {f'<div class="wrap c-pair">' + ''.join(f'<div class="prose"><h2>{h}</h2>{x if x.lstrip().startswith("<") else "<p>"+x.replace("<ul","</p><ul",1)+("" if "<ul" in x else "</p>")}</div>' for h,x in d['extra']) + docs_html(d) + '</div>' if d.get('extra') else ''}{orgs_html(d)}
  {work_html(d)}
  <div class="wrap {'c-meet' if d.get('materials') else 'two-col'}" style="padding-top:3rem;padding-bottom:4rem">
    <div class="prose">
      <h2 style="margin-top:0">Meetings</h2><p>{d['when'].rstrip('.')}. {d['where']}. All meetings are open to the public; agendas post seven days ahead and recordings within two business days. <a href="attend.html">How to attend</a>.</p>
      {materials_html(d) if d.get('materials') else f'<h2>Recent Meetings</h2><ul style="list-style:none;padding:0;margin:0">{past}</ul>'}
      <p style="margin-top:1rem"><a href="videos.html">All {d['rec']}</a> · <a href="meeting-materials.html">Meeting materials archive</a>{f' · <a href="{d["series"]}">All upcoming ABCM meetings</a>' if d.get('series') else ''}</p>
    </div>
    <div aria-hidden="true"></div>
  </div>
"""
    hero=body[:body.index('</section>')+len('</section>')].lstrip()
    body=hero+committee_doc(key, d, past)
    # every committee page uses the same 1140px column as the ABCM Strategic Plan page
    css = GEN_CSS + '\n  .narrow-page .wrap{max-width:1140px;width:calc(100% - 2*clamp(20px,5vw,72px));padding-left:0;padding-right:0;margin-left:auto;margin-right:auto;box-sizing:border-box}\n  .narrow-page .page-hero h1,.narrow-page .page-hero p{max-width:none}\n'
    css += CW_CSS + VAL_CSS
    if key=='abcm':
        # one page for ABCM: it is a Council committee and part of Environmental Planning
        u='program-environment-abcm.html'
        (OUT/'committee-abcm.html').write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0; url={u}"></head><body><p>This page has moved to <a href="{u}">{d["title"]}</a>.</p></body></html>')
        (OUT/u).write_text(page(f"{d['title']} | Environmental Planning | TBRPC Concept B", "Concept B, ABCM page: one page for the committee and the Environmental Planning sub-program. Dates, chairs, and staff to be confirmed.", PROG_CSS + css, body + EMAIL_BAND, '', prog_sub('Environmental Planning')))
        return
    (OUT/f'committee-{key}.html').write_text(page(f"{d['title']} | TBRPC Concept B", f"Concept B, committee page for {d['short']}. Purpose and membership from the Initiatives Plan and live site; dates, chairs, and staff to be confirmed.", css, body, '', gov_sub('Council Meetings') if key=='council' else com_sub(d['sub']) if d['short'] not in ('The Coalition',) else com_sub('Resiliency Coalition')))
for k,d in COMMITTEES.items(): committee_page(k,d)
n_sub = 0
for k, d in PROGRAMS.items():
    for src_title, slug, tab in SUB_TABS[k]:
        sub_page(k, d, src_title, slug, tab); n_sub += 1
print(f'built {n_sub} sub-program pages')
print('built 6 committee pages')

# ============================================================ SINGLE TEMPLATES
SINGLE_CSS = GEN_CSS + r"""
  .art-head{padding-top:3rem;padding-bottom:1.5rem;max-width:860px}
  .art-head h1{color:var(--night);font-size:clamp(2rem,4vw,3.2rem)}
  .art-head .meta{color:var(--ink-2);margin:.75rem 0 0;display:flex;gap:1rem;flex-wrap:wrap;align-items:center}
  .art-img{border-radius:8px;width:100%;aspect-ratio:16/9;object-fit:cover}
  .art-img-wrap{max-width:1100px}
  .art-img-wrap figcaption{font-size:.85rem;color:var(--ink-2);margin-top:.5rem}
  .art-body{max-width:68ch;padding-top:2rem;padding-bottom:2rem}
  .art-body p{font-size:1.1rem;line-height:1.7}
  .art-body blockquote{margin:1.5rem 0;padding-left:1.25rem;border-left:4px solid var(--sun);font-size:1.2rem;color:var(--night)}
  .share{display:flex;gap:.5rem;flex-wrap:wrap;align-items:center;font-size:.9rem;color:var(--ink-2)}
  .share a{display:inline-grid;place-items:center;width:40px;height:40px;border:1.5px solid var(--line);border-radius:50%;color:var(--night)}
  .share svg{width:18px;height:18px}
  .tags a{display:inline-block;font-size:.85rem;font-weight:600;color:var(--teal);background:var(--mist);padding:.2rem .6rem;border-radius:3px;margin:0 .3rem .3rem 0;text-decoration:none}
  .player{position:relative;aspect-ratio:16/9;background:#000;border-radius:8px;overflow:hidden;display:grid;place-items:center}
  .player img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}
  .player button{position:relative;z-index:2;width:84px;height:84px;border-radius:50%;background:var(--sun);border:0;display:grid;place-items:center;cursor:pointer}
  .player button svg{width:32px;height:32px;margin-left:4px}
  .chapters{list-style:none;margin:0;padding:0}
  .chapters li{display:grid;grid-template-columns:70px 1fr;gap:1rem;padding-top:.6rem;padding-bottom:.6rem;border-bottom:1px solid var(--line)}
  .chapters a{font-weight:600;color:var(--teal);text-decoration:none;font-variant-numeric:tabular-nums}
  .chapters a:hover{text-decoration:underline}
  .transcript{border:1px solid var(--line);border-radius:8px;padding:1rem 1.25rem;margin-top:1.5rem}
  .transcript summary{font-weight:700;color:var(--night);cursor:pointer}
  .transcript p{font-size:.95rem;color:var(--ink-2);margin:.75rem 0 0}
  .ev-info{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;list-style:none;margin:0;padding:0}
  .ev-info li{background:var(--mist);border-radius:8px;padding:1rem 1.1rem}
  .ev-info b{display:block;color:var(--night);font-size:.85rem;text-transform:uppercase;letter-spacing:.04em;margin-bottom:.25rem}
  @media (max-width:700px){.ev-info{grid-template-columns:1fr}}
  .agenda{list-style:none;margin:0;padding:0}
  .agenda li{display:grid;grid-template-columns:50px 1fr auto;gap:1rem;padding-top:.7rem;padding-bottom:.7rem;border-bottom:1px solid var(--line);align-items:start}
  .agenda .n{font-weight:800;color:var(--night)}
  .agenda a{font-size:.9rem;font-weight:600}
"""
SHARE='<div class="share"><span>Share</span><a href="#" aria-label="Share on Facebook"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.4V14h2.8v8h3.3z"/></svg></a><a href="#" aria-label="Share on LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.5 8.5H3.6V21h2.9V8.5zM5 3.5a1.7 1.7 0 100 3.4 1.7 1.7 0 000-3.4zM21 13.3c0-3.3-1.8-5-4.3-5-1.9 0-2.8 1-3.3 1.8V8.5H10.5V21h2.9v-6.2c0-1.6.3-3.2 2.3-3.2s2.3 1.9 2.3 3.3V21H21v-7.7z"/></svg></a><a href="#" aria-label="Copy link"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1.5 1.5M14 10a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1.5-1.5"/></svg></a></div>'

ARTICLE = f"""
  <div class="wrap art-head">{crumbs(("Home","index.html"),("News and Events","news.html"),("News Releases","news.html"))}<span class="kind" style="color:var(--teal)">Award</span><h1>TBRPC Honored With 2026 Impact Award From the National Association of Development Organizations</h1><div class="meta"><time datetime="2026-11-23">November 23, 2026</time><span>·</span><span>3 min read</span><span>·</span><span>Contact: Maria Robles, 727-570-5151 ext. 11</span></div></div>
  <div class="wrap"><figure class="art-img-wrap"><img class="art-img" src="img/img9079.jpg" alt="Council staff at the TBRPC display table during the NADO annual conference" width="700" height="462"><figcaption>Council staff accept the Impact Award at the NADO Annual Training Conference in Savannah, Georgia.</figcaption></figure></div>
  <div class="wrap two-col">
    <div class="art-body">
      <p><strong>PINELLAS PARK, Fla.</strong> The Tampa Bay Regional Planning Council has received a 2026 Impact Award from the National Association of Development Organizations for the Data Center Resource Hub, an online guide that helps local governments evaluate data center proposals.</p>
      <p>The hub was built in response to a wave of proposals across the region in 2025 and 2026. It brings together zoning considerations, power and water demand estimates, fiscal impact tools, and model agreements, drawn from the experience of member governments that had already reviewed projects.</p>
      <blockquote>“Cities were getting the same questions at the same time and answering them alone. The hub gave them one place to start and one set of numbers to work from.”</blockquote>
      <p>NADO’s Impact Awards recognize regional development organizations whose projects produce measurable results for their communities. This year 86 projects from 29 states were honored.</p>
      <p>The Data Center Resource Hub is free to all local governments and is maintained by the Council’s Economic Development program. <a href="#">Visit the hub</a>.</p>
      <h2 style="font-size:1.1rem;margin-top:2rem">About the Tampa Bay Regional Planning Council</h2>
      <p style="font-size:1rem">Since 1962, the Tampa Bay Regional Planning Council has convened local governments and gubernatorial appointees to coordinate planning for the region’s future across Citrus, Hernando, Hillsborough, Manatee, Pasco, and Pinellas counties.</p>
      <div style="margin-top:1.5rem">{tagset(['Awards','Data Centers'],'Economic Development','','Data Center Resource Hub')}</div>
      <div style="margin-top:1.5rem">{SHARE}</div>
    </div>
    <aside class="side-box"><h2>Media Contact</h2><p>Maria Robles<br>Manager of Administration/Public Information<br>727-570-5151 ext. 11</p><a class="btn btn-outline" href="media.html">Media Resources</a><hr><h2>Related</h2><ul style="list-style:none;padding:0;margin:0;font-size:.95rem"><li style="padding-top:.4rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)"><a href="article.html">TBRPC Launches New Data Center Hub to Support Local Governments</a></li><li style="padding-top:.4rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)"><a href="article.html">Award of Merit for the Economic Analysis of Multi-Use Trails</a></li><li style="padding:.4rem 0"><a href="in-the-news.html">In the News: Tampa Bay Times coverage</a></li></ul></aside>
  </div>
"""
(OUT/'article.html').write_text(page('TBRPC Honored With 2026 Impact Award | TBRPC Concept B','Concept B, single news article template. Body text is illustrative, written from the headline on the live site.',SINGLE_CSS,ARTICLE,'news',NEWS_SUB))

EVENT = f"""
  <div class="wrap art-head">{crumbs(("Home","index.html"),("News and Events","news.html"),("Events","events.html"))}<span class="kind" style="color:var(--teal)">Council Meeting</span><h1><span class="mdate" style="display:inline-block;vertical-align:middle;background:#185568;color:#fff;border-radius:6px;padding:.3rem .6rem;line-height:1.05;text-align:center;margin-right:.75rem;font-family:var(--sans)"><small style="display:block;font-size:.75rem;letter-spacing:.06em;text-transform:uppercase">Dec</small><b style="font-size:1.6rem">14</b></span>Council Meeting, December 14, 2026</h1><div class="meta"><span>Monday, December 14, 2026 · 10:00 a.m. to about noon</span></div></div>
  <div class="wrap"><ul class="ev-info"><li><b>Where</b>Council Chambers, 4000 Gateway Centre Blvd., Suite 100, Pinellas Park<br><a href="#">Map and parking</a></li><li><b>Online</b>Live stream and remote public comment<br><a href="#">Join link (opens at 9:45 a.m.)</a></li><li><b>Public comment</b>Three minutes per speaker at the start of the meeting. <a href="attend.html">How it works</a></li></ul></div>
  <div class="wrap two-col" style="padding-top:2.5rem">
    <div class="prose">
      <h2 style="margin-top:0">Agenda</h2>
      <ol class="agenda">
        <li><span class="n">1</span><span>Call to order, roll call, public comment</span><span></span></li>
        <li><span class="n">2</span><span>Approval of October 12 minutes</span><a href="#">PDF</a></li>
        <li><span class="n">3</span><span>Executive Director’s report</span><a href="#">PDF</a></li>
        <li><span class="n">4</span><span>Regional tree canopy study: findings and recommendations</span><a href="#">Presentation</a></li>
        <li><span class="n">5</span><span>Resolution supporting the Tampa Bay Coastal Master Plan</span><a href="#">PDF</a></li>
        <li><span class="n">6</span><span>FY 2027 budget outlook and mid-year adjustments</span><a href="#">PDF</a></li>
        <li><span class="n">7</span><span>Nominating Committee report and election of 2027 officers</span><a href="#">PDF</a></li>
        <li><span class="n">8</span><span>Member reports and adjournment</span><span></span></li>
      </ol>
      <p style="margin-top:1rem"><a class="btn btn-dark" href="#">Full Agenda Packet (PDF, 14 MB)</a></p>
      <h2>Accessibility</h2><p>The chambers are wheelchair accessible. For sign language interpretation or materials in another format, contact the Council as early as you can at 727-570-5151 or info@tbrpc.org. Florida Relay: 711.</p>
    </div>
    <aside class="side-box"><h2>Add to Calendar</h2><a class="btn btn-outline" href="#">Google</a><a class="btn btn-outline" href="#">Outlook / iCal</a><hr><dl><dt>Body</dt><dd><a href="committee-council.html">Tampa Bay Regional Planning Council</a></dd><dt>Clerk</dt><dd>Name to be confirmed<br>727-570-5151</dd><dt>Materials</dt><dd>Agenda posted December 7. Minutes and recording follow the meeting.</dd></dl><hr><p>Missed a meeting?</p><a class="btn btn-dark" href="videos.html">Watch Past Meetings</a></aside>
  </div>
"""
(OUT/'event.html').write_text(page('Council Meeting, December 14, 2026 | TBRPC Concept B','Concept B, single event template for a public meeting. Agenda items are illustrative.',SINGLE_CSS,EVENT,'news',EV_SUB))

PROJECT = f"""
  <section class="page-hero" aria-labelledby="pj"><img src="img/hurricane-sat.jpg" alt="" width="700" height="462"><div class="wrap">{crumbs(("Home","index.html"),("Projects","projects.html"),("Project Phoenix 2.0",None))}<h1 id="pj">Project Phoenix 2.0 Hurricane Simulation</h1><p>A simulated Category 4 landfall on Tampa Bay, built from real storm data, used by local governments to rehearse evacuation, shelter, and recovery decisions before the season starts.</p></div></section>
  <div class="wrap two-col" style="padding-top:3rem">
    <div class="prose">
      <h2 style="margin-top:0">Overview</h2>
      <p>Project Phoenix began in 2010 as a tabletop scenario. Version 2.0, released in 2026, is a full regional simulation: a storm track modeled on Hurricane Ian’s intensity and Helene’s surge, run against the region’s actual road network, shelter inventory, hospital capacity, and critical facilities.</p>
      <p>Emergency managers from all six counties used the simulation in an April 2026 exercise to test evacuation timing, shelter openings, mutual aid requests, and the first 72 hours of recovery. The exercise produced 41 findings now being worked through the Local Mitigation Strategy groups.</p>
      <h2>What the Project Produced</h2>
      <ul><li>A 3D visualization of surge, wind, and flooding across the region, hour by hour, usable for public education.</li><li>An exercise package that any member county can run with its own staff.</li><li>An after-action report with findings and owners.</li><li>Estimated economic impact of the modeled storm, by county, from the Council’s regional economic model.</li></ul>
      <h2>Deliverables</h2>
      <ul class="cards3" style="margin-top:1rem"><li><img src="img/phoenix.jpg" alt="" width="700" height="462"><div class="body"><span class="kind">Video</span><h3><a href="recording.html">Project Phoenix 2.0: The Simulation</a></h3><p>12-minute visualization of the modeled storm.</p></div></li><li><img src="img/hurricane-sat.jpg" alt="" width="700" height="438"><div class="body"><span class="kind">Report</span><h3><a href="#">After-Action Report</a></h3><p>Findings from the April 2026 regional exercise.</p></div></li><li><img src="img/flooding.jpg" alt="" width="700" height="438"><div class="body"><span class="kind">Toolkit</span><h3><a href="#">Exercise Package</a></h3><p>Facilitator guide, injects, and evaluation forms.</p></div></li></ul>
    </div>
    <aside class="side-box"><h2>Project Details</h2><dl><dt>Status</dt><dd><span class="pill open">Active</span></dd><dt>Program</dt><dd><a href="program-emergency.html">Emergency Management</a>, <a href="program-data.html">Data &amp; Technology</a></dd><dt>Area</dt><dd>Region-wide, six counties</dd><dt>Years</dt><dd>2025 to 2027</dd><dt>Partners</dt><dd>County emergency management agencies, Florida Division of Emergency Management, National Weather Service Tampa Bay</dd><dt>Funding</dt><dd>HMEP grant and member contributions</dd><dt>Contact</dt><dd>Amy Bidwell, 727-570-5151 ext. 34</dd><dt>Tags</dt><dd>{tagset(['Hurricanes','Preparedness','Evacuation'],'Emergency Management','LEPC','Project Phoenix')}</dd></dl><hr><a class="btn btn-dark" href="request-assistance.html">Run Phoenix in Your County</a><a class="btn btn-outline" href="documents.html">Everything Tagged Project Phoenix</a></aside>
  </div>
"""
(OUT/'project.html').write_text(page('Project Phoenix 2.0 | TBRPC Concept B','Concept B, single project template. Narrative details are illustrative.',SINGLE_CSS,PROJECT,'',PROJ_SUB))

RECORDING = f"""
  <div class="wrap art-head" style="max-width:none">{crumbs(("Home","index.html"),("Resources","tools.html"),("Videos and Recordings","videos.html"))}<span class="kind" style="color:var(--teal)">Council Meeting</span><h1>Council Meeting, October 12, 2026</h1><div class="meta"><span>1 hr 42 min</span><span>·</span><span>Captions and transcript available</span><span>·</span><a href="event.html">Agenda and materials</a></div></div>
  <div class="wrap two-col">
    <div>
      <div class="player"><img src="img/council.jpg" alt="" width="900" height="594"><button type="button" aria-label="Play recording"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5 3l16 9-16 9z"/></svg></button></div>
      <p class="hint" style="margin-top:.75rem">Prototype: the live site embeds the YouTube or Vimeo player here with captions on by default.</p>
      <h2 style="font-size:1.3rem;margin:2rem 0 .5rem">Chapters</h2>
      <ul class="chapters"><li><a href="#">0:00</a><span>Call to order and public comment</span></li><li><a href="#">0:14:20</a><span>Executive Director’s report</span></li><li><a href="#">0:28:05</a><span>Regional tree canopy study: findings</span></li><li><a href="#">0:58:40</a><span>Resolution supporting the Tampa Bay Coastal Master Plan</span></li><li><a href="#">1:19:15</a><span>FY 2027 budget outlook</span></li><li><a href="#">1:36:02</a><span>Member reports and adjournment</span></li></ul>
      <details class="transcript"><summary>Transcript</summary><p>[0:00] CHAIR: Good morning. I’ll call the November meeting of the Tampa Bay Regional Planning Council to order. Madam Clerk, roll call please.</p><p>[0:00:41] CLERK: Citrus County... present. Hernando County... present. Hillsborough County... (transcript continues)</p></details>
    </div>
    <aside class="side-box"><h2>This Recording</h2><dl><dt>Body</dt><dd><a href="committee-council.html">Tampa Bay Regional Planning Council</a></dd><dt>Date</dt><dd>October 12, 2026</dd><dt>Materials</dt><dd><a href="#">Agenda packet (PDF)</a><br><a href="#">Approved minutes (PDF)</a><br><a href="#">Canopy study presentation</a></dd><dt>Tags</dt><dd>{tagset(['Tree Canopy','Budget','Shorelines'],'Council','Council','Tree Canopy Study')}</dd></dl><hr><a class="btn btn-outline" href="#">Download Audio (MP3)</a><a class="btn btn-outline" href="#">Download Transcript</a><hr><p>Request a copy of an older recording under Florida’s public records law.</p><a class="btn btn-dark" href="public-records.html">Request a Record</a></aside>
  </div>
  <section class="band" aria-labelledby="more-rec"><div class="wrap"><div class="sec-head"><h2 id="more-rec">More From the Council</h2><a href="videos.html">All Recordings</a></div><ul class="cards3">{card3('council.jpg','Council','Council Meeting, June 8, 2026','Data center guidance, CEDS progress report.','1:38:10','recording.html')}{card3('council.jpg','Council','Council Meeting, August 10, 2026','Hurricane season briefing and budget update.','2:04:22','recording.html')}{card3('summit.jpg','Coalition','Regional Resiliency Coalition Quarterly Meeting','October 15, 2026.','1:31:04','recording.html')}</ul></div></section>
"""
(OUT/'recording.html').write_text(page('Council Meeting Recording, October 12, 2026 | TBRPC Concept B','Concept B, single recording template. Chapters and transcript are illustrative.',SINGLE_CSS,RECORDING,'tools',[(t,h,t=='Videos') for t,h,_ in TOOLS_SUB]))
print('built single templates')


# Staff bios from the live Staff Directory (content/staff-bios.json)
import json as _jb
_BIOFILE = pathlib.Path(__file__).resolve().parents[2]/'content'/'staff-bios.json'
STAFF_BIOS = _jb.loads(_BIOFILE.read_text()) if _BIOFILE.exists() else {}
def _bio_key(name): return name.split(',')[0].strip()
# Management group as listed on tbrpc.org/about/staff-directory
MANAGEMENT = {'Wren Krahl','Cara Woods Serra','Maria Robles','Ashley Mott','Sarah Vitale','Amy Bidwell'}
def bio_dialogs():
    out = ''
    for role, name, org, prog in STAFF:
        paras = STAFF_BIOS.get(_bio_key(name))
        if not paras: continue
        slug = _re.sub(r'[^a-z]+', '-', _bio_key(name).lower()).strip('-')
        bits = [b.strip() for b in org.split('·')]
        ext = next((b for b in bits if b.startswith('ext.')), '')
        email = next((b for b in bits if '@' in b), '')
        focus = ' · '.join(b for b in bits if b not in (ext, email))
        ph = staff_photo(name)
        img = f'<img src="{ph}" alt="" width="480" height="480">' if ph else ''
        out += (f'<dialog class="bio" id="bio-{slug}" aria-labelledby="bio-{slug}-h"><div class="bio-in">'
                f'<div class="bio-side">{img}<h2 id="bio-{slug}-h">{name}</h2><p class="bio-role">{role}</p><p class="bio-focus">{focus}</p>'
                f'<p class="bio-c">727-570-5151 {ext}</p><p class="bio-c">{email}</p></div>'
                f'<div class="bio-text">{"".join(f"<p>{x}</p>" for x in paras)}</div>'
                f'<button type="button" class="bio-x" aria-label="Close">×</button></div></dialog>')
    return out
BIO_CSS = r"""
  .person .bio-btn{all:unset;cursor:pointer;color:var(--ink)}
  .person .bio-btn::after{content:"";position:absolute;inset:0}
  .person:hover .bio-btn{text-decoration:underline}
  .person .bio-btn:focus-visible{outline:none}
  .person:has(.bio-btn:focus-visible){box-shadow:var(--focus);border-radius:8px}
  .person .more{display:inline-block;margin-top:.35rem;font-size:.85rem;font-weight:700;color:var(--teal)}
  dialog.bio{border:0;padding:0;border-radius:10px;width:min(980px,calc(100vw - 2rem));max-height:calc(100vh - 2rem);box-shadow:0 20px 60px rgba(0,0,0,.45)}
  dialog.bio::backdrop{background:rgba(14,34,41,.6)}
  .bio-in{display:grid;grid-template-columns:300px minmax(0,1fr);position:relative}
  .bio-side{background:var(--mist);padding:2rem 1.75rem;text-align:left}
  .bio-side img{width:160px;height:160px;border-radius:50%;object-fit:cover;display:block;margin:0 0 1.1rem}
  .bio-side h2{font-size:1.5rem;color:var(--night);margin:0}
  .bio-role{font-weight:700;color:var(--teal);margin:.25rem 0 .75rem}
  .bio-focus{color:var(--ink-2);font-size:.95rem;margin:0 0 1rem}
  .bio-c{margin:.2rem 0;font-size:.95rem}
  .bio-text{padding:2.25rem 2.5rem 2rem;align-self:center}
  .bio-text p{line-height:1.6;color:var(--ink)}
  .bio-x{position:absolute;top:.6rem;right:.8rem;border:0;background:none;font-size:2rem;line-height:1;cursor:pointer;color:var(--ink-2);width:44px;height:44px}
  .bio-x:hover{color:var(--night)}
  @media (max-width:700px){.bio-in{grid-template-columns:1fr}.bio-side{padding:1.5rem 1.25rem}.bio-side img{width:110px;height:110px}.bio-text{padding:1.25rem 1.25rem 1.5rem}}
"""
BIO_SCRIPT = r"""<script>(function(){
  document.addEventListener('click',e=>{ const b=e.target.closest('.bio-btn'); if(b){ const d=document.getElementById(b.dataset.bio); if(d){ d.showModal(); d.querySelector('.bio-x').focus(); } return; }
    const x=e.target.closest('.bio-x'); if(x){ x.closest('dialog').close(); return; }
    if(e.target.matches('dialog.bio')) e.target.close(); });
})();</script>"""

# ============================================================ GOVERNANCE
GOV_SECS = [
 ('how', 'How the Council Governs', f"""
  <p>The Tampa Bay Regional Planning Council is governed by a board of local elected officials from its member counties and cities, joined by citizen members appointed by the Governor and non-voting ex officio members representing state and regional agencies. The Council was created in 1962 and operates under Chapter 186, Florida Statutes.</p>
  <p>The Council meets in public six times a year, and the Executive Director leads the staff.</p>
  <p class="doc-note">The Council’s powers and legal basis to be confirmed against its bylaws and governing documents.</p>
  <ul class="doc-grid"><li><b>6</b>Member counties</li><li><b>23</b>Member municipalities</li><li><b>3</b>Gubernatorial appointees</li><li><b>3</b>Ex officio members</li></ul>"""),
 ('board', 'Council Members and Officers', """
  <p>Each member county and city appoints its representatives from its own elected officials. Members elect a Chair, Vice Chair, and Secretary/Treasurer each year, who serve with the Immediate Past Chair as the Council's officers.</p>
  """ + doc_links([('Council Members and Leadership', 'leadership.html', 'The 2026 officers, every member, and the Executive Director.'),
                    ('Our Members', 'members.html', 'Member counties and cities, and who represents each one.'),
                    ('Membership Benefits', 'membership.html', 'What a city or county receives as a member, and how to join.')])),
 ('committees', 'Council Committees', """
  <p>Standing committees of the Council prepare business for the full board. Advisory committees bring partners, experts, and the public into the Council's work.</p>
  <h3>Standing Committees</h3>
  """ + doc_links([('Executive Budget Committee', 'budget.html', 'Prepares the annual budget and any amendments to it.'),
                    ('Nominating Committee', 'committee-council.html', 'Recommends a slate of officers each year.')]) + """
  <h3>Advisory Committees and Boards</h3>
  """ + doc_links([('Economic Prosperity Advisory Committee', 'program-economy-prosperity-committee.html', 'A new committee the Council is establishing to guide the regional economic development strategy.'),
                    ('Agency on Bay and Coastal Management', 'program-environment-abcm.html', 'A forum for agencies working on Tampa Bay and its coast.'),
                    ('Tampa Bay Regional Resiliency Coalition', 'committee-coalition.html', 'Local governments planning together for climate risk.'),
                    ('Local Emergency Planning Committee', 'committee-lepc.html', 'Hazardous materials planning for the region.')]) + """
  <p class="doc-note">Committee names and roles to be confirmed against the bylaws.</p>"""),
 ('documents', 'Bylaws and Governing Documents', """
  <p>These documents set out how the Council is organized, how it makes decisions, and what it is working toward.</p>
  """ + doc_links([('Bylaws', 'documents.html', 'Officers, meetings, voting, committees, and the duties of the Executive Director.'),
                    ('TBRPC Initiatives Plan 2025–2029', 'guides.html', 'The Council’s strategic plan, adopted April 2025.'),
                    ('Strategic Regional Policy Plan', 'documents.html', 'The long-range regional plan required by Florida law.'),
                    ('Council Member Handbook', 'documents.html', 'An orientation guide for new Council members.')]) + """
  <p class="doc-note">Document list to be confirmed with staff before publication.</p>"""),
 ('budget', 'Budget and Audits', """
  <p>The Executive Budget Committee prepares the Council’s annual budget and any amendments to it. Budgets, audits, and financial reports will be posted on the Budget page as staff supply them.</p>
  """ + doc_links([('Budget and Financial Reports', 'budget.html', 'The annual budget, audits, and financial reports.')])),
 ('meetings', 'Council Meetings', """
  <p>The Council meets on the second Monday of February, April, June, August, October, and December at 10:00 a.m., in Pinellas Park and online. Every meeting is open to the public under Florida's Sunshine Law.</p>
  """ + doc_links([('Council Meetings', 'committee-council.html', 'The next meeting, agendas, and recent actions.'),
                    ('How to Attend a Meeting', 'attend.html', 'Attend in person or online, and how to speak during public comment.'),
                    ('Agendas and Meeting Materials', 'meeting-materials.html', 'Agendas, packets, and minutes for the Council and its committees.'),
                    ('Meeting Recordings', 'videos.html', 'Recordings of past meetings.')])),
 ('policies', 'Policies', """
  """ + doc_links([('Non-Discrimination and Civil Rights', 'civil-rights.html', 'The Council’s non-discrimination policy and how to file a complaint.'),
                    ('Accessibility Statement', 'accessibility.html', 'How the Council makes its website and meetings accessible.'),
                    ('Public Records', 'public-records.html', 'How to request a public record.'),
                    ('Privacy Policy', 'privacy.html', 'What this website collects and why.')])),
]
GOV_ASIDE = """<h2>Board Liaison</h2><p>Maria Robles<br>Manager of Administration/Public Information and Board Liaison<br>727-570-5151 ext. 11<br>maria@tbrpc.org</p><a class="btn btn-dark" href="attend.html">Attend a Meeting</a><ul><li><a href="leadership.html">Council Members</a></li><li><a href="events.html?tag=council">Upcoming Meetings</a></li></ul>"""
GOVERNANCE = f"""
  <section class="page-hero" aria-labelledby="gov-h"><img src="img/council.jpg" alt="" width="900" height="594"><div class="wrap">{crumbs(("Home","index.html"),("Governance",None))}<h1 id="gov-h">Governance</h1><p>Members and officers, committees, governing documents, and how to take part in meetings.</p></div></section>
  {doc_layout(GOV_SECS, GOV_ASIDE)}
"""
(OUT/'governance.html').write_text(page('Governance | TBRPC Concept B','Concept B, Governance overview. Committee names and the document list are to be confirmed against the bylaws.',GEN_CSS,GOVERNANCE,'',gov_sub('Governance')))

# ============================================================ STAFF, CAREERS, RFPS, CONTACT
STAFF_PAGE = f"""
  {page_head('Staff Directory','Seventeen planners, emergency managers, economists, GIS analysts, designers, administrators, and fellows, from the live directory. Call the main line at 727-570-5151 and use the extension, or email first initial plus last name at tbrpc.org.',("About",None),("Staff Directory",None))}
  <div class="wrap"><ul class="lfilters" style="display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0 0 1.5rem;padding:0" aria-label="Filter staff"><li><button type="button" aria-pressed="true" data-f="all" class="btn btn-outline" style="min-height:42px;padding:.3rem 1rem;font-size:.92rem">All</button></li>{''.join(f'<li><button type="button" aria-pressed="false" data-f="{k}" class="btn btn-outline" style="min-height:42px;padding:.3rem 1rem;font-size:.92rem">{t}</button></li>' for k,t in [('management','Management'),('staff','Staff &amp; Fellows')])}</ul>
  {bio_dialogs()}
  <ul class="people" id="sgrid">{''.join(person_card(r,n,o,'management' if _bio_key(n) in MANAGEMENT else 'staff') for r,n,o,p in sorted(STAFF, key=lambda x: (x[1].split(',')[0].split()[-1].lower(), x[1].lower())))}</ul></div>
  <section class="band" aria-label="Liaisons"><div class="wrap"><div class="callout" style="max-width:none;margin:0"><b>Government Liaison Program</b>Every member government has a named Council staff liaison under the Initiatives Plan. To find yours, call 727-570-5151 or <a href="contact.html">send a note</a> and we will connect you the same day.</div></div></section>
  <script>(function(){{const bs=[...document.querySelectorAll('.lfilters button')];bs.forEach(b=>b.addEventListener('click',()=>{{bs.forEach(x=>{{x.setAttribute('aria-pressed',String(x===b));x.style.background=x===b?'var(--night)':'';x.style.color=x===b?'#fff':'';}});document.querySelectorAll('#sgrid .person').forEach(p=>p.hidden=!(b.dataset.f==='all'||p.dataset.program.split(' ').includes(b.dataset.f)));}}));bs[0].click();}})();</script>
"""
(OUT/'staff.html').write_text(page('Staff Directory | TBRPC Concept B','Concept B, Staff Directory. Titles and names beyond those on the live site are placeholders.',GEN_CSS+BIO_CSS,STAFF_PAGE+BIO_SCRIPT,'',about_sub('Staff Directory') if any(t=='Staff Directory' for t,_ in ABOUT_SUB) else [(t,h,False) for t,h in ABOUT_SUB]))

CAREERS_SECS = [
 ('difference', 'The Work', """
  <p class="doc-lead">Regional planning for six counties, done by a small staff.</p>
  <p>A planner here can lead a regional study, an analyst can brief elected officials, and a designer can build the model a whole county uses to plan for a storm. The team is small, so each person’s work is visible.</p>
  <figure class="doc-fig"><img src="img/council.jpg" alt="Council members and staff at a meeting of the Tampa Bay Regional Planning Council" width="900" height="594" loading="lazy"><figcaption>Council members and staff at a Council meeting in Pinellas Park.</figcaption></figure>"""),
 ('workplace', 'Office and Schedule', """
  <p class="doc-lead">An office in Pinellas Park, and fieldwork across six counties.</p>
  <p>The Council’s office is at Gateway Centre in Pinellas Park, a short drive from Tampa, St. Petersburg, and Clearwater, with free parking. Most roles are eligible for a hybrid schedule once you are settled in.</p>
  <p>Fieldwork, public meetings, and workshops take staff across all six counties, from Crystal River to Bradenton.</p>
  <p class="doc-note">Schedule details are illustrative and will be confirmed by the Council.</p>"""),
 ('grow', 'Training and Growth', """
  <p class="doc-lead">Training, certifications, and work across programs.</p>
  <p>Growth takes several forms: formal training, new responsibility, stretch projects, and work that crosses programs. A GIS analyst can contribute to a hurricane exercise and a planner can help build a 3D model.</p>
  <ul class="b">
   <li>Support for professional certifications, including AICP, GISP, and CFM, and the continuing education that keeps them current.</li>
   <li>Conferences and training, including the Regional Resiliency Summit the Council hosts each year.</li>
   <li>Presenting your work to the Council, member governments, and partner agencies.</li>
   <li>Fellowships and paid internships that bring students into real projects, with staff as mentors.</li>
  </ul>
  <p class="doc-note">Training, certification support, fellowships, and internships are illustrative and will be confirmed by the Council.</p>
  <figure class="doc-fig"><img src="img/img9079.jpg" alt="A Council staff member at the Council's exhibit at a national conference" width="700" height="462" loading="lazy"><figcaption>Council staff at the National Association of Development Organizations conference, where the Council received a 2026 Impact Award.</figcaption></figure>"""),
 ('benefits', 'Benefits', """
  <p class="doc-lead">Insurance, retirement, and paid leave for full-time staff.</p>
  <p>Full-time staff receive medical, dental, and vision insurance, with most of the employee premium paid by the Council, and membership in the Florida Retirement System, with a choice of a pension plan or an investment plan. Staff also receive paid holidays, annual and sick leave, and support for tuition and professional certifications.</p>
  <p class="doc-note">Benefit details are illustrative and will be confirmed with the Council’s human resources staff before publication.</p>"""),
 ('who', 'Who We Hire', """
  <p class="doc-lead">We hire from many fields.</p>
  <p>The Council hires planners, emergency managers, economists, GIS analysts, designers and technologists, and the administrative and finance staff who keep a public agency running. We look for people who explain complicated things plainly, who work well with elected officials and the public, and who are comfortable on a small team.</p>
  <figure class="doc-fig"><img src="img/resiliency.jpg" alt="A staff member taking a water measurement in a coastal marsh" width="900" height="311" loading="lazy"><figcaption>Fieldwork for the Council’s environmental and resiliency programs.</figcaption></figure>
  <p>The Tampa Bay Regional Planning Council is an equal opportunity employer. We do not discriminate on the basis of race, color, national origin, sex, religion, age, disability, marital status, veteran status, genetic information, or any other status protected by law. Read the Council’s <a href="civil-rights.html">non-discrimination policy</a>.</p>"""),
 ('how', 'How We Hire', """
  <p class="doc-lead">The steps from application to offer.</p>
  <p>Staff review every application against the qualifications in the posting. Selected applicants interview with a panel, and some roles include a short work exercise. Finalists are asked for references and complete a background check, and the selected applicant receives a written offer. We let every interviewed applicant know the outcome.</p>
  <p>If you need an accommodation at any point, call 727-570-5151 or use Florida Relay at 711, and we will make arrangements.</p>
  <p class="doc-note">The process shown is illustrative and will follow the Council’s adopted personnel policies.</p>"""),
 ('conduct', 'Expectations on Candidate Conduct', """
  <p>We expect candidates to represent themselves accurately and honestly throughout the process, in applications, work exercises, and interviews. You are welcome to use any resource to prepare, including AI tools, but the work and answers you give should be your own.</p>
  <p>Hiring scams sometimes use the names of public agencies. The Council will never ask you to pay a fee or send money, messages about a job come from a tbrpc.org email address, and every open position is listed on this page. If you are unsure whether a message is real, call 727-570-5151.</p>
  <p>Under Florida’s public records law, applications and résumés submitted to the Council are public records, except for information the law exempts.</p>
  <p class="doc-note">Hiring practices described here will be confirmed with the Council’s human resources staff.</p>"""),
 ('openings', 'Job Openings', """
  <p>If no current opening fits your experience, sign up for job alerts to hear about new positions first.</p>
  <table class="tbl"><thead><tr><th>Position</th><th>Program</th><th>Type</th><th>Closes</th></tr></thead><tbody>
   <tr><td><a href="job.html">Resiliency Planner</a></td><td>Resiliency and Emergency Management</td><td>Full time</td><td>January 9, 2027</td></tr>
   <tr><td><a href="job.html">GIS Analyst</a></td><td>Data &amp; Technology</td><td>Full time</td><td>January 16, 2027</td></tr>
   <tr><td><a href="job.html">Planning Intern, Spring 2027</a></td><td>All programs</td><td>Paid internship</td><td>December 19, 2026</td></tr>
  </tbody></table>
  <p style="margin-top:1rem">Paid internships are offered each semester for students in planning, GIS, public administration, environmental science, and communications.</p>
  <p class="doc-note">Positions and internships shown are illustrative.</p>
  <p><a class="btn btn-dark" href="subscribe.html">Get Job Alerts by Email</a> <a class="btn btn-outline" href="contact.html" style="margin-left:.5rem">Ask About a Position</a></p>"""),
]
CAREERS_INTRO = """<p>The Tampa Bay Regional Planning Council helps six counties and their cities plan together for hurricanes and sea level rise, the health of the bay, regional jobs and growth, and the data behind them.</p>"""
CAREERS = f"""
  <section class="page-hero" aria-labelledby="car-h"><img src="img/summit.jpg" alt="" width="1000" height="666"><div class="wrap">{crumbs(("Home","index.html"),("About","about.html"),("Careers",None))}<h1 id="car-h">Careers</h1><p>Open positions, benefits, and how hiring works at the Council.</p></div></section>
  {doc_layout(CAREERS_SECS, intro=CAREERS_INTRO, cls='doc-story')}
"""
(OUT/'careers.html').write_text(page('Careers | TBRPC Concept B','Concept B, Careers page modeled on bloomberg.org/about/careers. Openings, schedule, and benefits are illustrative.',GEN_CSS,CAREERS,'',about_sub('Careers')))

RFPS = f"""
  {page_head('Requests for Proposals','Current and past solicitations for consultants, contractors, and vendors. The Council follows Florida procurement law and its adopted purchasing policy.',("About",None),("Requests for Proposals",None))}
  <div class="wrap"><table class="tbl"><thead><tr><th>Solicitation</th><th>Type</th><th>Issued</th><th>Due</th><th>Status</th></tr></thead><tbody>
    <tr><td><a href="rfp.html">RFP 2027-01: Tampa Bay Coastal Master Plan engineering support</a></td><td>RFP</td><td>Nov 20, 2026</td><td>Jan 8, 2027, 2:00 p.m.</td><td><span class="pill open">Open</span></td></tr>
    <tr><td><a href="rfp.html">RFQ 2027-02: Regional Resiliency Summit event production</a></td><td>RFQ</td><td>Dec 1, 2026</td><td>Dec 18, 2026, 2:00 p.m.</td><td><span class="pill open">Open</span></td></tr>
    <tr><td><a href="rfp.html">RFP 2026-04: Website redesign and accessibility remediation</a></td><td>RFP</td><td>Aug 4, 2026</td><td>Sep 5, 2026</td><td><span class="pill closed">Awarded</span></td></tr>
    <tr><td><a href="rfp.html">RFP 2026-03: Economic impact modeling software</a></td><td>RFP</td><td>May 12, 2026</td><td>Jun 13, 2026</td><td><span class="pill closed">Awarded</span></td></tr>
    <tr><td><a href="rfp.html">ITB 2026-02: Audio-visual upgrade, Council chambers</a></td><td>ITB</td><td>Feb 3, 2026</td><td>Mar 6, 2026</td><td><span class="pill closed">Awarded</span></td></tr>
  </tbody></table><p class="hint">Entries are illustrative. Questions about a solicitation go in writing to the procurement contact named in the document; the cone of silence applies from issue to award.</p></div>
  <section class="band" aria-label="Vendor registration"><div class="wrap"><div class="callout" style="max-width:none;margin:0"><b>Get Notified of Future Solicitations</b>Register as a vendor to receive email notice when the Council issues an RFP, RFQ, or bid in your category. <a href="subscribe.html">Register</a>.</div></div></section>
"""
(OUT/'rfps.html').write_text(page('Requests for Proposals | TBRPC Concept B','Concept B, RFPs page. Solicitations are illustrative.',GEN_CSS,RFPS,'',about_sub('Requests for Proposals')))

CONTACT = f"""
  {page_head('Contact TBRPC','Tell us what you need and we will route it to the right person.',("Contact",None))}
  <div class="wrap two-col">
    <div><form class="form" id="cform" novalidate>
      <div><label for="c-name">Your name</label><input id="c-name" autocomplete="name" required></div><div><label for="c-email">Email</label><input id="c-email" type="email" autocomplete="email" required></div>
      <div><label for="c-org">Organization (optional)</label><input id="c-org" autocomplete="organization"></div><div><label for="c-topic">What is this about?</label><select id="c-topic"><option>General question</option><option>Technical assistance for my government</option><option>A meeting or public comment</option><option>Media inquiry</option><option>Public records request</option><option>Accessibility or civil rights</option><option>Website problem</option></select></div>
      <div class="full"><label for="c-msg">Message</label><textarea id="c-msg" required></textarea></div>
      <div class="full"><button class="btn btn-dark" type="submit">Send Message</button><p class="hint">Email addresses sent to the Council are public records under Florida law. If you prefer, call or write instead.</p></div>
    </form>{form_ok('cform','cok','<b>Message sent.</b> We reply within two business days.')}</div>
    <aside class="side-box"><h2>Office</h2><p>4000 Gateway Centre Blvd., Suite 100<br>Pinellas Park, Florida 33782<br>Monday to Friday, 8:00 a.m. to 5:00 p.m.</p><p><b style="color:var(--night)">727-570-5151</b><br>info@tbrpc.org<br>Florida Relay: 711</p><a class="btn btn-outline" href="#">Directions and Parking {EXT}</a><hr><dl><dt>Media</dt><dd>Maria Robles, ext. 11 · <a href="media.html">Media resources</a></dd><dt>Accessibility and Civil Rights</dt><dd>Maria Robles, ext. 11 · <a href="accessibility.html">Accessibility statement</a></dd><dt>Public Records</dt><dd>Clerk to the Council · <a href="public-records.html">Request a record</a></dd><dt>Reserve the Chambers</dt><dd><a href="meeting-space.html">Request a reservation</a></dd></dl></aside>
  </div>
  <div class="wrap" style="margin:3rem auto 0"><div style="min-height:200px;padding:1rem;text-align:center;background:var(--mist);border-radius:8px;display:grid;place-items:center;color:var(--ink-2)">Map embed (Google Maps or ArcGIS) in the production site</div></div>
"""
(OUT/'contact.html').write_text(page('Contact | TBRPC Concept B','Concept B, Contact page with a routing form that would connect to Gravity Forms.',GEN_CSS,CONTACT,'',about_sub('Contact')))
print('built staff + careers + rfps + contact')

# ============================================================ MEETING MATERIALS LIBRARY
MM_MEETINGS = [
 ('2026-10-12','Tampa Bay Regional Planning Council','Council'),('2026-11-12','Agency on Bay and Coastal Management','ABCM'),('2026-10-19','Tampa Bay Local Emergency Planning Committee','LEPC'),
 ('2026-10-15','Regional Resiliency Coalition','Coalition'),('2026-10-14','Tampa Bay Regional Planning Council','Council'),('2026-10-08','Agency on Bay and Coastal Management','ABCM'),
 ('2026-09-21','Executive Budget Committee','Budget'),('2026-09-14','Tampa Bay Regional Planning Council','Council'),('2026-09-10','Agency on Bay and Coastal Management','ABCM'),
 ('2026-08-25','Stormwater Education and Training Committee','Stormwater'),('2026-08-10','Tampa Bay Regional Planning Council','Council'),('2026-07-16','Tampa Bay Local Emergency Planning Committee','LEPC'),
 ('2026-07-16','Regional Resiliency Coalition','Coalition'),('2026-06-08','Tampa Bay Regional Planning Council','Council'),('2026-05-28','Courtney Campbell Scenic Highway Corridor Advisory Committee','Scenic'),
]
def _mmrow(d, name, short):
    dt = _dt.date.fromisoformat(d)
    rec = '<a href="recording.html">Recording</a>' if short in ('Council', 'ABCM', 'Coalition') else '<span class="hint" style="margin:0">Not recorded</span>'
    return (f'<tr data-c="{short}" data-y="{dt.year}"><td data-label="Date"><time datetime="{d}">{dt.strftime("%B %d, %Y").replace(" 0", " ")}</time></td>'
            f'<td data-label="Meeting"><b style="border-left:5px solid {ev_style(name)[0]};padding-left:.6rem">{name}</b></td><td data-label="Agenda"><a href="#">Agenda</a> <span class="hint" style="margin:0">PDF</span></td>'
            f'<td data-label="Packet"><a href="#">Packet</a></td><td data-label="Minutes"><a href="#">Minutes</a></td><td data-label="Recording">{rec}</td></tr>')
MM_OPTS = ''.join(f'<option value="{c}">{n}</option>' for c, n in [('Council','Council'),('ABCM','Agency on Bay and Coastal Management'),('Coalition','Regional Resiliency Coalition'),('LEPC','Local Emergency Planning Committee'),('Stormwater','Stormwater Education and Training'),('Scenic','Scenic Highway Advisory Committee'),('Budget','Executive Budget Committee')])
MM_CSS = GEN_CSS + r"""
  .mm-tools{display:flex;gap:.75rem;flex-wrap:wrap;margin:0 0 1.25rem}
  .mm-tools select,.mm-tools input{min-height:46px;padding:.4rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff}
  .tbl-wrap{overflow-x:auto}
  @media (max-width:760px){
    .tbl.stack thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
    .tbl.stack tr{display:grid;grid-template-columns:1fr 1fr;gap:.25rem 1rem;padding:.9rem 0;border-bottom:1px solid var(--line)}
    .tbl.stack tr[hidden]{display:none}
    .tbl.stack td{border:0;padding:.15rem 0}
    .tbl.stack td:nth-child(1),.tbl.stack td:nth-child(2){grid-column:1/-1}}
"""
MM = f"""
  {page_head('Agendas and Meeting Materials','Agendas, packets, minutes, and recordings for the Council and its committees. Agendas post at least seven days before each meeting.',("Governance","governance.html"),("Agendas and Meeting Materials",None))}
  <div class="wrap" style="padding-bottom:4rem">
    <div class="mm-tools" role="search"><label class="visually-hidden" for="mm-c">Committee</label><select id="mm-c"><option value="">All committees</option>{MM_OPTS}</select>
      <label class="visually-hidden" for="mm-y">Year</label><select id="mm-y"><option value="">All years</option><option>2026</option><option>2025</option></select></div>
    <div class="tbl-wrap"><table class="tbl stack" id="mm"><caption class="visually-hidden">Meeting materials</caption><thead><tr><th scope="col">Date</th><th scope="col">Meeting</th><th scope="col">Agenda</th><th scope="col">Packet</th><th scope="col">Minutes</th><th scope="col">Recording</th></tr></thead>
    <tbody>{''.join(_mmrow(*m) for m in sorted(MM_MEETINGS, reverse=True))}</tbody></table></div>
    <p class="hint" id="mm-n" aria-live="polite"></p>
    <p class="hint">Older materials are in the <a href="documents.html">Document Library</a> or available by <a href="public-records.html">public records request</a>. Need a document in another format or language? <a href="accessibility.html">Ask for an accessible version</a>.</p>
  </div>
  <script>
    (function(){{ const c=document.getElementById('mm-c'), y=document.getElementById('mm-y'), rows=[...document.querySelectorAll('#mm tbody tr')], n=document.getElementById('mm-n');
      function f(){{ let k=0; rows.forEach(r=>{{ const on=(!c.value||r.dataset.c===c.value)&&(!y.value||r.dataset.y===y.value); r.hidden=!on; if(on)k++; }}); n.textContent=k+' meetings shown'; }}
      c.addEventListener('change',f); y.addEventListener('change',f); f(); }})();
  </script>
"""
(OUT/'meeting-materials.html').write_text(page('Agendas and Meeting Materials | TBRPC Concept B','Concept B, meeting materials library: one place for every agenda, packet, minutes, and recording, filterable by committee and year. Dates are illustrative.',MM_CSS,MM,'',gov_sub('Agendas & Materials')))

# ============================================================ JOB POSTING (template)
JOB = f"""
  {page_head('Resiliency Planner','Planning and Resiliency · Full time · Pinellas Park, hybrid eligible',("About","about.html"),("Careers","careers.html"),("Resiliency Planner",None))}
  <div class="wrap two-col" style="padding-bottom:4rem">
    <div class="prose">
      <h2>About the Role</h2><p>The Resiliency Planner supports the Tampa Bay Regional Resiliency Coalition and the Council's vulnerability assessments, coordinates work groups, and helps member governments plan for flooding, sea level rise, and extreme heat.</p>
      <h2>Responsibilities</h2><ul><li>Staff Coalition work groups and prepare agendas, summaries, and follow-up</li><li>Manage vulnerability assessment tasks with consultants and county staff</li><li>Draft sections of plans, grant applications, and reports</li><li>Present findings to elected officials, staff, and the public</li></ul>
      <h2>Qualifications</h2><ul><li>A degree in planning, environmental science, geography, or a related field</li><li>Experience with GIS and public engagement</li><li>Clear writing for technical and general audiences</li></ul>
      <h2>How to Apply</h2><p>Send a cover letter, resume, and one writing sample. Applications are reviewed as they arrive until the position is filled.</p>
    </div>
    <aside class="side-box"><h2>At a Glance</h2><p><b style="color:var(--night)">Salary</b><br>To be confirmed by staff</p><p><b style="color:var(--night)">Closes</b><br>Open until filled</p><a class="btn btn-dark" href="#" style="width:100%;justify-content:center">Apply Now</a><p class="hint">The Tampa Bay Regional Planning Council is an equal opportunity employer. <a href="civil-rights.html">Non-discrimination policy</a>.</p></aside>
  </div>
"""
(OUT/'job.html').write_text(page('Resiliency Planner | Careers | TBRPC Concept B','Concept B, job posting template. Duties and qualifications are illustrative and must come from the adopted position description.',GEN_CSS,JOB,'',[(t,h,t=='Careers') for t,h in ABOUT_SUB]))

# ============================================================ SOLICITATION (template)
RFP_DETAIL = f"""
  {page_head('RFP 2027-01: Tampa Bay Coastal Master Plan Engineering Support','Request for Proposals · Open · Responses due January 8, 2027, 2:00 p.m.',("About","about.html"),("Requests for Proposals","rfps.html"),("RFP 2027-01",None))}
  <div class="wrap two-col" style="padding-bottom:4rem">
    <div class="prose">
      <h2>Scope</h2><p>The Council seeks a qualified firm to provide coastal engineering support for the Tampa Bay Coastal Master Plan, including review of shoreline conditions, evaluation of project concepts, and cost estimates for priority projects.</p>
      <h2>Key Dates</h2>
      <table class="tbl"><tbody><tr><th scope="row">Issued</th><td>November 20, 2026</td></tr><tr><th scope="row">Questions due</th><td>December 11, 2026, 5:00 p.m.</td></tr><tr><th scope="row">Responses due</th><td>January 8, 2027, 2:00 p.m.</td></tr><tr><th scope="row">Public opening</th><td>January 8, 2027, 2:15 p.m., Council Chambers</td></tr></tbody></table>
      <h2>Documents</h2><ul><li><a href="#">RFP 2027-01 solicitation (PDF)</a></li><li><a href="#">Addendum 1 (PDF)</a></li><li><a href="#">Questions and answers (PDF)</a></li></ul>
      <h2>Cone of Silence</h2><p>From issue until award, respondents may contact only the procurement contact named below about this solicitation, in writing.</p>
    </div>
    <aside class="side-box"><h2>Procurement Contact</h2><p>Administration and Finance<br>727-570-5151</p><a class="btn btn-dark" href="#" style="width:100%;justify-content:center">Register as a Vendor</a><p class="hint">All dates and documents on this page are illustrative.</p></aside>
  </div>
"""
(OUT/'rfp.html').write_text(page('RFP 2027-01 | Requests for Proposals | TBRPC Concept B','Concept B, solicitation template. The solicitation shown is illustrative.',GEN_CSS,RFP_DETAIL,'',[(t,h,t=='Requests for Proposals') for t,h in ABOUT_SUB]))
print('built meeting-materials + job + rfp')

# ============================================================ WEBCAMS
CAM_CSS = r"""
  body{background:var(--night);color:#fff} h2{color:#fff} a{color:#fff}
  .ch{padding-top:3.5rem;padding-bottom:1.5rem}
  .ch h1{font-size:clamp(2.2rem,4.5vw,3.6rem)}
  .ch p{color:#C9D9DE;max-width:46em;font-size:1.1rem;margin:.75rem 0 0}
  .cam-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .cam{background:var(--night-2);border-radius:8px;overflow:hidden}
  .cam .frame{position:relative;aspect-ratio:16/9;background:#000}
  .cam .frame img,.cam .frame iframe,.cam .frame video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0}
  .cam .frame img{opacity:1}
  .cam .open{position:absolute;inset:0;z-index:3;display:block}
  .cam .open:focus-visible{box-shadow:inset 0 0 0 4px var(--sun)}
  .cam .badge{z-index:4}
  .cam .frame iframe,.cam .frame video{z-index:2;background:#000}
  .cam .preview-tag{position:absolute;right:.6rem;bottom:.6rem;z-index:4;background:rgba(0,0,0,.65);color:#fff;font-size:.72rem;padding:.15rem .45rem;border-radius:3px}
  .cam .preview-tag[hidden]{display:none}
  .cam h3 a{color:#fff;text-decoration:none;display:inline-flex;align-items:center;gap:.4rem}
  .cam h3 a:hover{text-decoration:underline;text-decoration-color:var(--sun)}
  .cam h3 svg{width:14px;height:14px;opacity:.7}
  .cam .badge{position:absolute;left:.6rem;top:.6rem;background:#E3A538;color:#15262C;font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;font-size:.7rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;padding:.2rem .5rem;border-radius:2px;display:inline-flex;align-items:center;line-height:1;padding:.38rem .55rem .32rem;box-shadow:0 1px 2px rgba(14,34,41,.28),0 3px 10px rgba(14,34,41,.22)}
  .cam .stamp{position:absolute;right:.6rem;bottom:.6rem;background:rgba(0,0,0,.7);color:#fff;font-size:.75rem;padding:.15rem .45rem;border-radius:3px;font-variant-numeric:tabular-nums}
  .cam .body{padding:.9rem 1.1rem 1.1rem}
  .cam h3{font-size:1.05rem}
  .cam .src{display:block;font-size:.82rem;color:#B9CDD3;margin-top:.3rem}
  .cam .src a{color:#A9CBD1}
  .cam[hidden]{display:none}
  @media (max-width:900px){.cam-grid{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.cam-grid{grid-template-columns:1fr}}
  .chips{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:1.5rem 0 1.5rem;padding:0}
  .chips button{min-height:44px;padding:.4rem 1.1rem;border-radius:999px;border:1.5px solid rgba(255,255,255,.4);background:transparent;color:#fff;font:600 .95rem var(--sans);cursor:pointer}
  .chips button[aria-pressed="true"]{background:#fff;color:var(--night);border-color:#fff}
  .note{background:var(--night-2);border-radius:8px;padding:1.1rem 1.3rem;color:#D5E4E8;font-size:.95rem;margin-top:2.5rem}
"""

WEBCAMS=f"""
  <div class="wrap ch"><p class="crumbs"><a href="index.html">Home</a> <span class="sep" aria-hidden="true">›</span> <a href="information-center.html">Regional Information Center</a> <span class="sep" aria-hidden="true">›</span> Cameras</p><h1>Live Cameras</h1><p>Live views of the region's landmarks: beaches, piers, bridges, downtowns, rivers, and the bay, from cameras run by cities, counties, state agencies, and partners. Each feed pulls directly from its operator. The Council hosts none of these cameras.</p>
  <ul class="chips" aria-label="Filter by place"><li><button type="button" aria-pressed="true" data-f="all">All</button></li><li><button type="button" aria-pressed="false" data-f="beaches">Beaches and Piers</button></li><li><button type="button" aria-pressed="false" data-f="bay">The Bay and Wildlife</button></li><li><button type="button" aria-pressed="false" data-f="bridges">Bridges</button></li><li><button type="button" aria-pressed="false" data-f="cities">Downtowns</button></li><li><button type="button" aria-pressed="false" data-f="rivers">Rivers and Springs</button></li><li><button type="button" aria-pressed="false" data-f="transport">Port</button></li></ul></div>
  <div class="wrap"><ul class="cam-grid">{''.join(f'<li class="cam" data-f="{f}"><div class="frame">{cam_embed(emb,img,t)}<a class="open" href="{u}" target="_blank" rel="noopener" aria-label="Open {t} at {src}"></a><span class="badge">LIVE</span><span class="preview-tag" hidden>Preview still · stream plays on the live site</span></div><div class="body"><h3><a href="{u}" target="_blank" rel="noopener">{t} {EXT}</a></h3><span class="src">{d} · Source: <a href="{u}" target="_blank" rel="noopener">{src}</a></span></div></li>' for i,(img,t,d,f,src,u,emb) in enumerate(CAMS))}</ul>
  <div class="note"><b style="color:#fff">About these feeds.</b> These are the operators\u2019 own public streams, playing muted in each tile and credited; click a tile or its title to open the source site in a new tab. Note for reviewers: the Claude preview blocks third-party video, so streams play on the real site, not in this preview. To add a camera, <a href="contact.html">contact us</a>.</div></div>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/hls.js/1.5.17/hls.min.js"></script>
  <script>(function(){{const bs=[...document.querySelectorAll('.chips button')];bs.forEach(b=>b.addEventListener('click',()=>{{bs.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));document.querySelectorAll('.cam').forEach(c=>c.hidden=!(b.dataset.f==='all'||c.dataset.f===b.dataset.f));}}));
  const PREVIEW=/claude|anthropic|usercontent/i.test(location.hostname);
  if(PREVIEW){{document.querySelectorAll('.preview-tag').forEach(t=>t.hidden=false);}}
  else{{const mount=ph=>{{if(ph.dataset.done)return;ph.dataset.done='1';const k=ph.dataset.kind,src=ph.dataset.src,t=ph.dataset.title;let el;
    if(k==='hls'){{el=document.createElement('video');el.muted=true;el.playsInline=true;el.autoplay=true;el.loop=true;el.setAttribute('aria-label',t+' live camera');el.setAttribute('tabindex','-1');const fail=()=>{{el.remove();}};const timer=setTimeout(fail,10000);el.addEventListener('playing',()=>clearTimeout(timer),{{once:true}});el.addEventListener('error',fail);if(el.canPlayType('application/vnd.apple.mpegurl')){{el.src=src;}}else if(window.Hls&&Hls.isSupported()){{const h=new Hls({{maxBufferLength:10}});h.on(Hls.Events.ERROR,(e,d)=>{{if(d.fatal){{h.destroy();fail();}}}});h.loadSource(src);h.attachMedia(el);}}else{{fail();}}el.play().catch(()=>{{}});}}
    else{{el=document.createElement('iframe');el.src=src;el.title=t+' live camera';el.allow='autoplay; encrypted-media';el.setAttribute('tabindex','-1');el.referrerPolicy='strict-origin-when-cross-origin';el.loading='lazy';}}
    ph.replaceWith(el);}};
    const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{mount(e.target);io.unobserve(e.target);}}}}),{{rootMargin:'300px'}});
    document.querySelectorAll('.cam .embed').forEach(ph=>io.observe(ph));}}
  }})();</script>
"""
(OUT/'webcams.html').write_text(page('Live Cameras | Live Data | TBRPC Concept B','Concept B, Live Cameras page under Live Data. Camera list and operators are illustrative; stills stand in for streams.',CAM_CSS,WEBCAMS,'ric',ric_sub('Cameras')))

# ============================================================ DOCUMENTS (Plans, Documents and Reports)
DOCS=[
 ('TBRPC Initiatives Plan 2025\u20132029','Strategic Plan','Council','2025','cover-initiatives.jpg',['Governance'],'Council',''),
 ('Strategic Regional Policy Plan','Statutory Plan','Council','2024','cover-region.jpg',['Growth','Governance'],'Council',''),
 ('Comprehensive Economic Development Strategy 2026','Economic Strategy','Economic Development','2026','skyline.jpg',['Economy','Jobs'],'Economic Prosperity Advisory Committee','CEDS'),
 ('Regional Resiliency Action Plan, 2nd Edition','Plan','Resiliency','2025','cover-ready.jpg',['Sea Level Rise','Flooding','Heat'],'Resiliency Coalition','RRAP'),
 ('Tampa Bay Regional Tree Canopy Study','Report','Environment','2026','oaks.jpg',['Tree Canopy','Heat'],'ABCM','Tree Canopy Study'),
 ('Economic Analysis of Multi-Use Trails in Hillsborough County','Report','Economic Development','2026','cover-trails.jpg',['Trails','Economy'],'','Hillsborough Trails Analysis'),
 ('2025 Hernando County Vulnerability Assessment','Assessment','Resiliency','2025','safety-harbor.jpg',['Flooding','Sea Level Rise','Hernando'],'Resiliency Coalition','Vulnerability Assessments'),
 ('2025 Citrus County Vulnerability Assessment','Assessment','Resiliency','2025','pier.jpg',['Flooding','Sea Level Rise','Citrus'],'Resiliency Coalition','Vulnerability Assessments'),
 ('Hazardous Materials Emergency Plan','Plan','Emergency Management','2025','standing-water.jpg',['Hazardous Materials','Preparedness'],'LEPC','HMEP'),
 ('Debby, Helene, Milton Post-Hurricanes Session: Final Report','Report','Emergency Management','2025','hurricane-sat.jpg',['Hurricanes','Recovery'],'LEPC','Post-Hurricane Debrief'),
 ('Clean Air Tampa Bay Climate Action Plan','Plan','Environment','2025','heron.jpg',['Air Quality','Climate'],'ABCM','Clean Air Tampa Bay'),
 ('Data Center White Paper','White Paper','Economic Development','2026','datacenter.jpg',['Data Centers','Energy','Water'],'','Data Center Resource Hub'),
 ('Coast to Coast Trail Economic Impact','Report','Economic Development','2024','cover-coast.jpg',['Trails','Economy'],'',''),
 ('Project Phoenix 2.0 After-Action Report','Report','Emergency Management','2026','phoenix.jpg',['Hurricanes','Preparedness'],'LEPC','Project Phoenix'),
 ('Annual Report 2025','Annual Report','Council','2026','img9079.jpg',['Governance'],'Council',''),
 ('Adopted Budget FY 2026\u20132027','Budget','Council','2026','council.jpg',['Governance','Budget'],'Executive Budget Committee',''),
 ('Audited Financial Statements FY 2025','Financial Report','Council','2026','council.jpg',['Governance','Budget'],'Executive Budget Committee',''),
 ('Bylaws and Interlocal Agreement','Governance','Council','2024','council.jpg',['Governance'],'Council',''),
 ('Public Participation Plan','Policy','Council','2026','pines.jpg',['Governance','Public Comment'],'Council',''),
 ('Non-Discrimination Policy','Policy','Council','2026','pines.jpg',['Governance','Civil Rights'],'Council',''),
 ('Bay Soundings, Fall 2026','Magazine','Environment','2026','cover-baysoundings.jpg',['Tampa Bay','Seagrass'],'ABCM','Bay Soundings'),
 ('Tampa Bay Coastal Master Plan: Phase 1 Findings','Report','Resiliency','2026','seagrass.jpg',['Flooding','Shorelines','Tampa Bay'],'Resiliency Coalition','Coastal Master Plan'),
]
DOCS_PAGE=f"""
  {page_head('Plans, Documents and Reports','Adopted plans, studies, reports, budgets, and policies published by the Council. Current documents are uploaded here as accessible PDFs; the archive is available on request.',("Resources","tools.html"),("Plans, Documents and Reports",None))}
  <div class="wrap">
    <div class="ftools"><label class="visually-hidden" for="dq">Search documents</label><input id="dq" type="search" placeholder="Search titles"><label class="visually-hidden" for="dt">Type</label><select id="dt"><option value="">All types</option>{''.join(f'<option>{t}</option>' for t in sorted(set(d[1] for d in DOCS)))}</select><label class="visually-hidden" for="dp">Program</label><select id="dp"><option value="">All programs</option>{''.join(f'<option>{t}</option>' for t in sorted(set(d[2] for d in DOCS)))}</select><label class="visually-hidden" for="dy">Year</label><select id="dy"><option value="">All years</option>{''.join(f'<option>{t}</option>' for t in sorted(set(d[3] for d in DOCS),reverse=True))}</select></div>
    <p class="hint" style="margin:0 0 1rem"><span id="dcount">{len(DOCS)}</span> documents</p>
    <div class="tag-key"><span>Tags:</span><span class="tag">Topic</span><span class="tag t-prog">Program</span><span class="tag t-comm">Committee</span><span class="tag t-proj">Project</span><span>Click any tag to filter. The same tags appear on news, videos, projects, and meetings.</span></div>
    <p class="hint" style="margin:0 0 .75rem" id="activetag" hidden>Showing items tagged <b id="activetagname"></b>. <a href="#" id="cleartag">Clear</a></p>
    <table class="tbl"><thead><tr><th style="width:38%">Document</th><th>Type</th><th>Year</th><th>Tags</th><th>Download</th></tr></thead><tbody>{''.join(f'<tr data-t="{t}" data-p="{p}" data-y="{y}" data-tags="{"|".join(tp+[p,c,pj])}"><td><a href="resource.html">{n}</a></td><td>{t}</td><td>{y}</td><td>{tagset(tp,p,c,pj)}</td><td><a href="#">PDF</a> · <a href="#">HTML</a></td></tr>' for n,t,p,y,_,tp,c,pj in DOCS)}</tbody></table>
    <p class="hint">Entries are illustrative. Every PDF published after April 2026 meets WCAG 2.1 AA; older documents are being remediated in order of use and can be requested in an accessible format at any time.</p>
  </div>
  <section class="band" aria-labelledby="fin-h"><div class="wrap two-col" style="grid-template-columns:1fr 1fr"><div class="prose"><h2 id="fin-h" style="margin-top:0">Budgets and Financial Reports</h2><p>Budgets, audits, and financial reports are listed here as staff supply them.</p><table class="tbl"><thead><tr><th>Fiscal year</th><th>Adopted budget</th><th>Audited statements</th></tr></thead><tbody><tr><td>FY 2026–2027</td><td><a href="#">PDF</a></td><td>Spring 2027</td></tr><tr><td>FY 2025–2026</td><td><a href="#">PDF</a></td><td><a href="#">PDF</a></td></tr><tr><td>FY 2024–2025</td><td><a href="#">PDF</a></td><td><a href="#">PDF</a></td></tr></tbody></table></div><div class="prose"><h2 style="margin-top:0">Meeting Materials</h2><p>Agendas, packets, and minutes for the Council and every committee, by body and date.</p><ul style="list-style:none;padding:0"><li style="padding-top:.5rem;padding-bottom:.5rem;border-bottom:1px solid var(--line)"><a href="committee-council.html">Tampa Bay Regional Planning Council</a></li><li style="padding-top:.5rem;padding-bottom:.5rem;border-bottom:1px solid var(--line)"><a href="program-environment-abcm.html">Agency on Bay and Coastal Management</a></li><li style="padding-top:.5rem;padding-bottom:.5rem;border-bottom:1px solid var(--line)"><a href="committee-coalition.html">Regional Resiliency Coalition</a></li><li style="padding-top:.5rem;padding-bottom:.5rem;border-bottom:1px solid var(--line)"><a href="committee-lepc.html">Local Emergency Planning Committee</a></li><li style="padding:.5rem 0"><a href="committee-stormwater.html">Stormwater Education and Training Committee</a></li></ul></div></div></section>
  <script>(function(){{const q=document.getElementById('dq'),t=document.getElementById('dt'),p=document.getElementById('dp'),y=document.getElementById('dy');let tag='';function f(){{const s=q.value.trim().toLowerCase();let n=0;document.querySelectorAll('.tbl tbody tr[data-t]').forEach(r=>{{const ok=(!t.value||r.dataset.t===t.value)&&(!p.value||r.dataset.p===p.value)&&(!y.value||r.dataset.y===y.value)&&(!tag||r.dataset.tags.split('|').includes(tag))&&(!s||r.textContent.toLowerCase().includes(s));r.hidden=!ok;if(ok)n++;}});document.getElementById('dcount').textContent=n;document.getElementById('activetag').hidden=!tag;document.getElementById('activetagname').textContent=tag;}}[q,t,p,y].forEach(e=>e.addEventListener('input',f));document.querySelectorAll('.tbl .tag.t-topic').forEach(a=>a.addEventListener('click',e=>{{e.preventDefault();tag=a.dataset.tag;f();window.scrollTo({{top:document.querySelector('.ftools').offsetTop-120,behavior:'smooth'}});}}));document.getElementById('cleartag').addEventListener('click',e=>{{e.preventDefault();tag='';f();}});}})();</script>
"""
(OUT/'documents.html').write_text(page('Plans, Documents and Reports | TBRPC Concept B','Concept B, document library under Resources with shared topic, program, committee, and project tags. Entries are illustrative.',GEN_CSS,DOCS_PAGE,'tools',[(t,h,t=='Plans, Documents and Reports') for t,h,_ in TOOLS_SUB]))

# ============================================================ DOCUMENT LIBRARY (concept v2, real entries from tbrpc.org)
# Data: content/library.json, exported from the live Document Library Pro entries by content/library_export.py
_LIBFILE = pathlib.Path(__file__).resolve().parents[2]/'content'/'library.json'
LIB = _json0.loads(_LIBFILE.read_text()) if _LIBFILE.exists() else {'documents': [], 'exported': ''}
LIB_TYPES = [('Plans and Strategies', 'Plans & Strategies'), ('Reports and Studies', 'Reports & Studies'), ('Guides and Toolkits', 'Guides & Toolkits'),
             ('Funding and Grants', 'Funding & Grants'), ('Governance and Membership', 'Governance & Membership'), ('Meeting Materials', 'Meeting Materials')]
LIB_TYPE_COLOR = {'Plans and Strategies': '#185568', 'Reports and Studies': '#3F7F88', 'Guides and Toolkits': '#B5651D', 'Funding and Grants': '#6B5B95',
                  'Governance and Membership': '#0E2229', 'Meeting Materials': '#8A6D1A'}
LIB_COMM_COLOR = {c: ev_style(c)[0] for d in LIB['documents'] for c in d['committees']}
LIB_COMM_COLOR.update({'Council': '#185568', 'CEDS Committee': '#5C6B8A', 'Clean Air Tampa Bay': '#5C9DA5', 'Courtney Campbell Scenic Highway': '#4F7A3A'})
_lib_by_title = {d['title']: d for d in LIB['documents']}
LIB_FEATURED = [
    ('TBRPC Initiatives Plan 2025-2029', 'cover-initiatives.jpg', 'The Council’s five-year plan: mission, vision, values, and the priorities that guide its work.'),
    ('Tampa Bay Comprehensive Economic Development Strategy (CEDS)', 'skyline.jpg', 'The region’s economic development strategy, kept current with the CEDS Committee.'),
    ('2025 Hazardous Materials Emergency Plan', 'standing-water.jpg', 'How the region prepares for and responds to hazardous materials releases.'),
    ('Data Center White Paper, 2026', 'datacenter.jpg', 'Guidance for local governments weighing data center proposals.'),
]
NEWTAB = '<span class="visually-hidden"> (opens in a new tab)</span>'

def _lib_feat(title, img, blurb):
    d = _lib_by_title.get(title)
    if not d: return ''
    when = _dt.date.fromisoformat(d['date']).strftime('%B %Y')
    shown = title.replace('-', '–') if re.search(r'\d{4}-\d{4}', title) else title
    return (f'<li class="lf-card"><div class="lf-thumb"><img src="img/{img}" alt="" loading="lazy" width="640" height="360"><span class="lf-type">{dict(LIB_TYPES)[d["type"]]}</span></div>'
            f'<div class="lf-body"><h3><a href="{d["link"]}" target="_blank" rel="noopener">{shown}{NEWTAB}</a></h3><p>{blurb}</p><p class="lf-meta">Updated {when}</p></div></li>')

_lib_types_count = {t: sum(1 for d in LIB['documents'] if d['type'] == t) for t, _ in LIB_TYPES}
_lib_years = sorted({(d.get('meeting_date') or d['date'])[:4] for d in LIB['documents']}, reverse=True)
LIB_CSS = GEN_CSS + r"""
  .lib-head{padding-top:3.5rem;padding-bottom:2rem}
  .lib-head h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .lib-head p.lede{color:var(--ink-2);max-width:46em;font-size:1.1rem;margin:.75rem 0 0}
  .lib-stats{display:flex;flex-wrap:wrap;gap:.5rem 1.5rem;margin:1.25rem 0 0;padding:0;list-style:none;color:var(--ink-2);font-size:.95rem}
  .lib-stats b{color:var(--night);font-size:1.15rem;margin-right:.25rem}
  /* Most requested */
  .lf{padding-bottom:3rem}
  .lf h2,.lib-browse h2{font-size:clamp(1.5rem,2.4vw,2rem);color:var(--night);margin:0 0 1.1rem}
  .lf ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1.25rem}
  .lf-card{position:relative;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
  .lf-card:hover{border-color:var(--teal)}
  .lf-thumb{position:relative;aspect-ratio:16/9;background:var(--night);overflow:hidden}
  .lf-thumb img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;object-position:center top}
  .lf-type{position:absolute;left:.6rem;top:.6rem;background:#fff;color:var(--night);font-size:.72rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;padding:.2rem .5rem;border-radius:3px;display:inline-flex;align-items:center;line-height:1;padding:.38rem .55rem .32rem;box-shadow:0 1px 2px rgba(14,34,41,.28),0 3px 10px rgba(14,34,41,.22)}
  @supports (text-box:trim-both cap alphabetic){.tcard .badge,.pcard .st,.cam .badge,.lf-type{text-box:trim-both cap alphabetic;padding:.42rem .55rem}}
  .lf-body{padding:1rem 1.1rem 1.1rem;display:flex;flex-direction:column;gap:.35rem;flex:1}
  .lf-body h3{font-size:1.05rem;line-height:1.3}
  .lf-body h3 a{color:var(--ink);text-decoration:none}
  .lf-body h3 a::after{content:"";position:absolute;inset:0}
  .lf-card:hover h3 a{text-decoration:underline}
  .lf-body p{margin:0;color:var(--ink-2);font-size:.92rem}
  .lf-body .lf-meta{margin-top:auto;padding-top:.4rem;font-size:.85rem}
  @media (max-width:1000px){.lf ol{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:540px){.lf ol{grid-template-columns:minmax(0,1fr)}}
  /* Browse */
  .lib-browse{border-top:1px solid var(--line);padding-top:2.5rem;padding-bottom:3rem}
  .lib-search{display:flex;align-items:center;gap:.5rem;max-width:760px;height:58px;padding:0 .4rem 0 1.2rem;border:2px solid var(--night);border-radius:999px;background:#fff;margin:0 0 1.25rem}
  .lib-search:focus-within{box-shadow:var(--focus)}
  .lib-search svg{width:20px;height:20px;flex:none;color:var(--ink-2)}
  .lib-search input{flex:1;min-width:0;height:100%;border:0;background:transparent;font:500 1.1rem var(--sans);color:var(--ink);outline:none}
  .lib-search button{flex:none;min-height:44px;padding:0 1rem;border:0;border-radius:999px;background:transparent;color:var(--ink-2);font:600 .95rem var(--sans);cursor:pointer}
  .lib-search button[hidden]{display:none}
  .lib-pop{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem .5rem;margin:-.35rem 0 1.5rem;font-size:.92rem;color:var(--ink-2)}
  .lib-pop button{border:0;background:none;padding:.25rem .1rem;color:var(--teal);font:600 .92rem var(--sans);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
  .lib-tabs{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0 0 1.75rem;padding:0}
  .lib-tabs button{min-height:44px;padding:.4rem 1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .95rem var(--sans);cursor:pointer;display:inline-flex;align-items:center;gap:.45rem}
  .lib-tabs button .n{font-weight:500;color:var(--ink-2);font-size:.85rem}
  .lib-tabs button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .lib-tabs button[aria-pressed="true"] .n{color:#cfe0e3}
  .lib-main{display:grid;grid-template-columns:260px minmax(0,1fr);gap:2.5rem;align-items:start}
  .lib-rail{position:sticky;top:1.5rem;display:flex;flex-direction:column;gap:1.5rem}
  .lib-rail fieldset{border:0;margin:0;padding:0}
  .lib-rail legend{font-weight:800;font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;color:var(--night);margin:0 0 .6rem;padding:0}
  .lib-rail label.ck{display:flex;align-items:flex-start;gap:.55rem;padding:.3rem 0;font-size:.95rem;cursor:pointer;line-height:1.3}
  .lib-rail label.ck input{width:18px;height:18px;margin:.1rem 0 0;flex:none;accent-color:var(--teal)}
  .lib-rail label.ck .n{margin-left:auto;color:var(--ink-2);font-size:.85rem;padding-left:.5rem}
  .lib-rail label.ck.zero{color:#93a3a8}
  .lib-rail .sw{width:10px;height:10px;border-radius:2px;flex:none;margin-top:.3rem}
  .lib-rail .yr{display:grid;grid-template-columns:1fr 1fr;gap:.5rem}
  .lib-rail .yr>div{min-width:0}
  .lib-rail .yr select{width:100%}
  .lib-rail .done{display:none}
  .lib-rail .yr label{font-size:.82rem;color:var(--ink-2);display:block;margin-bottom:.2rem}
  .lib-rail select{width:100%;min-height:44px;padding:.3rem .6rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff}
  .lib-rail .more{border:0;background:none;padding:.2rem 0;color:var(--teal);font:600 .9rem var(--sans);text-decoration:underline;cursor:pointer}
  .lib-filter-btn{display:none}
  .lib-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.75rem 1rem;margin:0 0 .9rem}
  .lib-bar .count{margin:0;color:var(--ink-2)}
  .lib-bar .count b{color:var(--night)}
  .lib-bar label{font-size:.9rem;color:var(--ink-2);display:flex;align-items:center;gap:.5rem}
  .lib-bar select{min-width:10.5rem;min-height:40px;padding:.2rem .6rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff;color:var(--ink)}
  .lib-chips{display:flex;flex-wrap:wrap;gap:.4rem;margin:0 0 1rem;padding:0;list-style:none}
  .lib-chips:empty{display:none}
  .lib-chips button{display:inline-flex;align-items:center;gap:.4rem;min-height:34px;padding:.2rem .75rem;border-radius:999px;border:1.5px solid var(--teal-pale);background:var(--mist);color:var(--night);font:600 .85rem var(--sans);cursor:pointer}
  .lib-chips button svg{width:10px;height:10px}
  .lib-chips .clear{background:none;border-color:transparent;color:var(--teal);text-decoration:underline}
  .lib-list{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
  .lr{display:grid;grid-template-columns:56px minmax(0,1fr) auto;gap:1rem;align-items:start;padding:1.1rem 0;border-bottom:1px solid var(--line);position:relative}
  .lr:hover{background:linear-gradient(90deg,var(--mist),#fff 70%)}
  .lr-ico{width:48px;height:58px;border-radius:4px 14px 4px 4px;display:grid;place-items:center;color:#fff;font:800 .55rem/1 var(--sans);letter-spacing:0;padding:0 2px;text-align:center;overflow:hidden}
  .lr-ico svg{width:22px;height:22px}
  .lr-date{width:56px;text-align:center;border-radius:6px;padding:.35rem 0 .4rem;color:#fff;line-height:1.05}
  .lr-date span{display:block;font:800 .7rem var(--sans);letter-spacing:.06em;text-transform:uppercase}
  .lr-date b{display:block;font:800 1.45rem var(--sans)}
  .lr-date i{display:block;font:600 .7rem var(--sans);font-style:normal;opacity:.9}
  .lr-kind{font-size:.75rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;margin:0 0 .2rem}
  .lr h3{font-size:1.08rem;line-height:1.35;margin:0}
  .lr h3 a{color:var(--ink);text-decoration:none}
  .lr h3 a::after{content:"";position:absolute;inset:0}
  .lr:hover h3 a{text-decoration:underline;color:var(--teal)}
  .lr h3 mark{background:#FCE7B4;color:inherit;padding:0 .05em}
  .lr-meta{display:flex;flex-wrap:wrap;gap:.35rem .5rem;margin:.45rem 0 0;font-size:.85rem;color:var(--ink-2);align-items:center}
  .lr-meta button{position:relative;z-index:1;border:1px solid var(--line);background:#fff;border-radius:4px;padding:.1rem .45rem;font:600 .78rem var(--sans);color:var(--ink-2);cursor:pointer}
  .lr-meta button:hover{border-color:var(--teal);color:var(--teal)}
  .lr-meta .cm{border-left:4px solid var(--c)}
  .lr-newer{margin:.45rem 0 0;font-size:.88rem;color:#8A5A00;font-weight:600}
  .lr-open{align-self:center;font:700 .85rem var(--sans);color:var(--teal);white-space:nowrap;display:inline-flex;align-items:center;gap:.3rem}
  .lr-open svg{width:14px;height:14px}
  .lib-more{display:flex;justify-content:center;margin:1.5rem 0 0}
  .lib-more[hidden]{display:none}
  .lib-empty{padding:2rem;border:1px dashed var(--line);border-radius:8px;color:var(--ink-2);margin-top:1rem}
  .lib-empty[hidden]{display:none}
  .lib-help{background:var(--mist)}
  .lib-help ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.25rem}
  .lib-help li{background:#fff;border-radius:8px;padding:1.4rem 1.4rem 1.5rem;border-top:4px solid var(--sun)}
  .lib-help h3{font-size:1.1rem;margin:0 0 .4rem;color:var(--night)}
  .lib-help p{margin:0 0 .75rem;color:var(--ink-2);font-size:.95rem}
  .lib-help a{font-weight:700}
  @media (max-width:900px){
    .lib-main{grid-template-columns:minmax(0,1fr)}
    .lib-rail{position:static;display:none;border:1px solid var(--line);border-radius:8px;padding:1.1rem}
    .lib-rail.open{display:flex}
    .lib-rail .done{display:inline-flex;justify-content:center}
    .lib-filter-btn{display:inline-flex;align-items:center;gap:.5rem;min-height:44px;padding:.3rem 1rem;border-radius:999px;border:1.5px solid var(--night);background:#fff;color:var(--night);font:700 .95rem var(--sans);cursor:pointer;margin:0 0 1rem}
    .lib-help ul{grid-template-columns:minmax(0,1fr)}
  }
  @media (max-width:540px){
    .lr{grid-template-columns:48px minmax(0,1fr);gap:.8rem}
    .lr-ico{width:42px;height:50px}.lr-date{width:48px}
    .lr-open{display:none}
    .lib-tabs{flex-wrap:nowrap;overflow-x:auto;margin-left:calc(-1 * var(--gutter));margin-right:calc(-1 * var(--gutter));padding:0 var(--gutter) .25rem;scrollbar-width:none}
    .lib-tabs button{white-space:nowrap}
  }
"""
_lib_data = _json0.dumps({'docs': LIB['documents'], 'typeColor': LIB_TYPE_COLOR, 'commColor': LIB_COMM_COLOR, 'labels': dict(LIB_TYPES)}, ensure_ascii=False).replace('</', '<\\/')
_n_docs = sum(1 for d in LIB['documents'] if d['kind'] == 'document')
_n_meet = len(LIB['documents']) - _n_docs
_first_year = min((d.get('meeting_date') or d['date'])[:4] for d in LIB['documents']) if LIB['documents'] else ''
LIB_PAGE = f"""
  <div class="wrap lib-head">{crumbs(("Home","index.html"),("Resources","tools.html"),("Document Library",None))}
    <h1>Document Library</h1>
    <p class="lede">Plans, reports, guides, and meeting materials published by the Council and its committees. Search by title, or narrow by type, program, committee, and year.</p>
    <ul class="lib-stats"><li><b>{_n_docs}</b>plans, reports &amp; guides</li><li><b>{_n_meet}</b>sets of meeting materials</li><li><b>{_first_year}</b>oldest document</li></ul>
  </div>
  <section class="wrap lf" aria-labelledby="lf-h"><h2 id="lf-h">Most Requested</h2>
    <ol>{''.join(_lib_feat(*f) for f in LIB_FEATURED)}</ol>
  </section>
  <section class="wrap lib-browse" aria-labelledby="lb-h"><h2 id="lb-h">Browse the Library</h2>
    <form class="lib-search" role="search" onsubmit="return false"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>
      <label class="visually-hidden" for="lq">Search the library</label><input id="lq" type="search" placeholder="Search {len(LIB['documents'])} documents by title" autocomplete="off"><button type="button" id="lq-x" hidden>Clear</button></form>
    <p class="lib-pop"><span>Popular:</span><button type="button" data-q="CEDS">CEDS</button><button type="button" data-q="Hurricane">Hurricane</button><button type="button" data-q="Sea Level Rise">Sea Level Rise</button><button type="button" data-q="Stormwater">Stormwater</button><button type="button" data-q="Economic Impact">Economic Impact</button><button type="button" data-q="Pasco">Pasco</button></p>
    <ul class="lib-tabs" aria-label="Document type"><li><button type="button" data-type="" aria-pressed="true">All <span class="n">{len(LIB['documents'])}</span></button></li>{''.join(f'<li><button type="button" data-type="{t}" aria-pressed="false">{lbl} <span class="n">{_lib_types_count[t]}</span></button></li>' for t, lbl in LIB_TYPES)}</ul>
    <button type="button" class="lib-filter-btn" aria-expanded="false" aria-controls="lib-rail">Filters <span id="lf-n"></span></button>
    <div class="lib-main">
      <div class="lib-rail" id="lib-rail">
        <fieldset><legend>Program</legend><div id="f-prog"></div></fieldset>
        <fieldset><legend>Committee</legend><div id="f-comm"></div></fieldset>
        <fieldset><legend>Year</legend><div class="yr"><div><label for="y1">From</label><select id="y1"><option value="">Any</option>{''.join(f'<option>{y}</option>' for y in reversed(_lib_years))}</select></div><div><label for="y2">To</label><select id="y2"><option value="">Any</option>{''.join(f'<option>{y}</option>' for y in _lib_years)}</select></div></div></fieldset>
        <fieldset><legend>Editions</legend><label class="ck"><input type="checkbox" id="f-old">Include replaced editions <span class="n" id="old-n"></span></label></fieldset>
        <button type="button" class="btn btn-dark done" id="lib-done">Show Results</button>
      </div>
      <div>
        <div class="lib-bar"><p class="count" id="lcount" aria-live="polite"></p><label for="lsort">Sort by <select id="lsort"><option value="new">Newest first</option><option value="old">Oldest first</option><option value="az">Title A–Z</option></select></label></div>
        <ul class="lib-chips" id="lchips" aria-label="Active filters"></ul>
        <ol class="lib-list" id="llist"></ol>
        <div class="lib-empty" id="lempty" hidden><p style="margin:0 0 .5rem"><b>No documents match.</b> Try fewer words, or clear a filter.</p><p style="margin:0">Looking for something older? <a href="public-records.html">Request it under Florida’s public records law</a>.</p></div>
        <div class="lib-more" id="lmore" hidden><button type="button" class="btn btn-outline" id="lmore-btn">Show More</button></div>
      </div>
    </div>
  </section>
  <section class="band lib-help" aria-labelledby="lh-h"><div class="wrap"><h2 id="lh-h" style="margin:0 0 1.25rem;color:var(--night)">Can’t Find What You Need?</h2>
    <ul>
      <li><h3>Need Another Format?</h3><p>Ask for any document in large print, plain text, an accessible PDF, or another language. Staff reply within two business days.</p><a href="accessibility.html">Request an Accessible Version</a></li>
      <li><h3>Looking for Older Records?</h3><p>Documents not listed here, including older agendas and correspondence, are available under Florida’s public records law.</p><a href="public-records.html">Make a Public Records Request</a></li>
      <li><h3>Get New Documents by Email</h3><p>Choose a program or committee and get an email when new plans, reports, or agendas are posted.</p><a href="subscribe.html">Subscribe to Updates</a></li>
    </ul></div></section>
  <script type="application/json" id="lib-data">{_lib_data}</script>
"""
LIB_SCRIPT = r"""<script>(()=>{
  const D=JSON.parse(document.getElementById('lib-data').textContent), docs=D.docs;
  const $=id=>document.getElementById(id), q=$('lq'), list=$('llist'), PAGE=25;
  const ARW='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3H3v10h10v-3M9 3h4v4M13 3L7 9" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const X='<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 1l8 8M9 1L1 9" stroke="currentColor" stroke-width="1.8"/></svg>';
  const ICON={'Plans and Strategies':'PLAN','Reports and Studies':'REPORT','Guides and Toolkits':'GUIDE','Funding and Grants':'FUND','Governance and Membership':'GOV'};
  const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const pretty=s=>s.replace(/(\d{4})-(\d{4})/g,'$1–$2').replace(/ - /g,' – ');
  const when=d=>d.meeting_date||d.date, yr=d=>when(d).slice(0,4);
  const fmt=iso=>new Date(iso+'T12:00:00').toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'});
  const S={q:'',type:'',prog:new Set(),comm:new Set(),y1:'',y2:'',old:false,sort:'new',shown:PAGE};
  // read a shared link: ?q=&type=&program=&committee=&from=&to=  (and ?tag= from tags elsewhere on the site)
  const P=new URLSearchParams(location.search);
  S.q=P.get('q')||''; S.type=P.get('type')||''; S.y1=P.get('from')||''; S.y2=P.get('to')||'';
  P.getAll('program').forEach(v=>S.prog.add(v)); P.getAll('committee').forEach(v=>S.comm.add(v));
  const ALIAS={lepc:'Local Emergency Planning Committee',abcm:'Agency on Bay and Coastal Management',coalition:'Regional Resiliency Coalition',council:'Council',ceds:'CEDS Committee','resiliency coalition':'Regional Resiliency Coalition','stormwater committee':'Stormwater Education and Training Committee'};
  const tag=(t=>t&&(ALIAS[t.toLowerCase()]||t))(P.get('tag')); if(tag){ const all=docs.flatMap(d=>d.programs.concat(d.committees)); const hit=all.find(v=>v.toLowerCase()===tag.toLowerCase()); if(hit){ (docs.some(d=>d.programs.includes(hit))?S.prog:S.comm).add(hit);} else S.q=tag; }
  const words=()=>S.q.toLowerCase().split(/\s+/).filter(Boolean);
  const match=(d,skip)=>{
    if(!S.old && d.newer) return false;
    if(skip!=='type' && S.type && d.type!==S.type) return false;
    if(skip!=='prog' && S.prog.size && !d.programs.some(p=>S.prog.has(p))) return false;
    if(skip!=='comm' && S.comm.size && !d.committees.some(c=>S.comm.has(c))) return false;
    const y=yr(d); if(S.y1 && y<S.y1) return false; if(S.y2 && y>S.y2) return false;
    const t=d.title.toLowerCase(); return words().every(w=>t.includes(w));
  };
  function facet(box,key,skip,set,colors){
    const vals=[...new Set(docs.flatMap(d=>d[key]))].sort((a,b)=>a==='Council'?-1:b==='Council'?1:a.localeCompare(b));
    box.innerHTML=vals.map((v,i)=>`<label class="ck" data-v="${esc(v)}"${i>5?' data-extra':''}><input type="checkbox" value="${esc(v)}"${set.has(v)?' checked':''}>${colors?`<span class="sw" style="background:${colors[v]||'#185568'}"></span>`:''}<span>${esc(v)}</span><span class="n"></span></label>`).join('')+(vals.length>6?'<button type="button" class="more" aria-expanded="false">Show all</button>':'');
    const more=box.querySelector('.more'); const fold=open=>box.querySelectorAll('[data-extra]').forEach(l=>l.hidden=!open&&!l.querySelector('input').checked);
    if(more){ fold(false); more.addEventListener('click',()=>{ const o=more.getAttribute('aria-expanded')!=='true'; more.setAttribute('aria-expanded',o); more.textContent=o?'Show fewer':'Show all'; fold(o); }); }
    box.addEventListener('change',e=>{ const v=e.target.value; e.target.checked?set.add(v):set.delete(v); S.shown=PAGE; run(); });
    box._count=()=>box.querySelectorAll('label.ck').forEach(l=>{ const v=l.dataset.v, n=docs.filter(d=>d[key].includes(v)&&match(d,skip)).length; l.querySelector('.n').textContent=n; l.classList.toggle('zero',!n); });
  }
  const fp=$('f-prog'), fc=$('f-comm'); facet(fp,'programs','prog',S.prog); facet(fc,'committees','comm',S.comm,D.commColor);
  const hi=s=>{ let h=esc(pretty(s)); words().forEach(w=>{ const r=new RegExp('('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig'); h=h.replace(r,'<mark>$1</mark>'); }); return h; };
  function row(d){
    const meet=d.kind==='meeting', c=d.committees[0], col=meet?(D.commColor[c]||'#185568'):D.typeColor[d.type];
    const dt=new Date(when(d)+'T12:00:00');
    const lead=meet?`<div class="lr-date" style="background:${col}" aria-hidden="true"><span>${dt.toLocaleDateString('en-US',{month:'short'})}</span><b>${dt.getDate()}</b><i>${dt.getFullYear()}</i></div>`
      :`<div class="lr-ico" style="background:${col}" aria-hidden="true">${ICON[d.type]||'DOC'}</div>`;
    const tags=d.programs.map(p=>`<button type="button" data-f="prog" data-v="${esc(p)}" aria-label="Filter by program: ${esc(p)}">${esc(p)}</button>`).join('')
      +d.committees.map(c=>`<button type="button" class="cm" style="--c:${D.commColor[c]||'#185568'}" data-f="comm" data-v="${esc(c)}" aria-label="Filter by committee: ${esc(c)}">${esc(c)}</button>`).join('');
    const dateTxt=meet?(d.meeting_date?'Meeting '+fmt(d.meeting_date):'Posted '+fmt(d.date)):'Published '+fmt(d.date);
    return `<li class="lr">${lead}<div><p class="lr-kind" style="color:${col}">${D.labels[d.type]}</p><h3><a href="${d.link}" target="_blank" rel="noopener">${hi(d.title)}<span class="visually-hidden"> (opens in a new tab)</span></a></h3>
      <div class="lr-meta"><span>${dateTxt}</span>${tags}</div>${d.newer?`<p class="lr-newer">A newer edition is available: ${esc(pretty(d.newer))}</p>`:''}</div><span class="lr-open" aria-hidden="true">View ${ARW}</span></li>`;
  }
  function chips(){
    const c=[]; if(S.q) c.push(['q','','“'+S.q+'”']); if(S.type) c.push(['type','',D.labels[S.type]]);
    S.prog.forEach(v=>c.push(['prog',v,v])); S.comm.forEach(v=>c.push(['comm',v,v]));
    if(S.y1||S.y2) c.push(['yr','',(S.y1||'Any')+' to '+(S.y2||'now')]); if(S.old) c.push(['old','','Replaced editions']);
    $('lchips').innerHTML=c.map(([k,v,l])=>`<li><button type="button" data-k="${k}" data-v="${esc(v)}" aria-label="Remove filter: ${esc(l)}">${esc(l)} ${X}</button></li>`).join('')+(c.length>1?'<li><button type="button" class="clear" data-k="all">Clear all</button></li>':'');
    const n=S.prog.size+S.comm.size+(S.y1||S.y2?1:0)+(S.old?1:0); $('lf-n').textContent=n?'('+n+')':'';
  }
  function sync(){ const u=new URLSearchParams(); if(S.q)u.set('q',S.q); if(S.type)u.set('type',S.type); S.prog.forEach(v=>u.append('program',v)); S.comm.forEach(v=>u.append('committee',v)); if(S.y1)u.set('from',S.y1); if(S.y2)u.set('to',S.y2);
    history.replaceState(null,'',location.pathname+(u.toString()?'?'+u:'')); }
  function run(){
    let r=docs.filter(d=>match(d));
    r.sort(S.sort==='az'?(a,b)=>a.title.localeCompare(b.title):S.sort==='old'?(a,b)=>a.date.localeCompare(b.date):(a,b)=>b.date.localeCompare(a.date));  // by date posted, so a meeting scheduled far ahead does not sit on top
    list.innerHTML=r.slice(0,S.shown).map(row).join('');
    $('lcount').innerHTML=r.length?`Showing <b>${Math.min(S.shown,r.length)}</b> of <b>${r.length}</b> ${r.length===1?'document':'documents'}`:'';
    $('lempty').hidden=!!r.length; $('lmore').hidden=r.length<=S.shown;
    document.querySelectorAll('.lib-tabs button').forEach(b=>{ b.setAttribute('aria-pressed',String(b.dataset.type===S.type)); const n=docs.filter(d=>(!b.dataset.type||d.type===b.dataset.type)&&match(d,'type')).length; b.querySelector('.n').textContent=n; });
    fp._count(); fc._count(); $('old-n').textContent=docs.filter(d=>d.newer).length;
    $('lq-x').hidden=!S.q; chips(); sync();
  }
  let t; q.value=S.q; q.addEventListener('input',()=>{ clearTimeout(t); t=setTimeout(()=>{ S.q=q.value.trim(); S.shown=PAGE; run(); },120); });
  $('lq-x').addEventListener('click',()=>{ q.value=''; S.q=''; run(); q.focus(); });
  document.querySelectorAll('.lib-pop button').forEach(b=>b.addEventListener('click',()=>{ q.value=b.dataset.q; S.q=b.dataset.q; S.shown=PAGE; run(); }));
  document.querySelector('.lib-tabs').addEventListener('click',e=>{ const b=e.target.closest('button'); if(!b) return; S.type=b.dataset.type; S.shown=PAGE; run(); });
  ['y1','y2'].forEach(k=>{ $(k).value=S[k]; $(k).addEventListener('change',()=>{ S[k]=$(k).value; S.shown=PAGE; run(); }); });
  $('f-old').addEventListener('change',e=>{ S.old=e.target.checked; run(); });
  $('lsort').addEventListener('change',e=>{ S.sort=e.target.value; run(); });
  $('lmore-btn').addEventListener('click',()=>{ const first=S.shown; S.shown+=PAGE; run(); const a=list.children[first]?.querySelector('a'); if(a) a.focus(); });
  const box=k=>k==='prog'?fp:fc;
  list.addEventListener('click',e=>{ const b=e.target.closest('button[data-f]'); if(!b) return; const set=b.dataset.f==='prog'?S.prog:S.comm; set.add(b.dataset.v);
    const cb=box(b.dataset.f).querySelector(`input[value="${CSS.escape(b.dataset.v)}"]`); if(cb){ cb.checked=true; cb.closest('label').hidden=false; } S.shown=PAGE; run(); });
  $('lchips').addEventListener('click',e=>{ const b=e.target.closest('button'); if(!b) return; const k=b.dataset.k, v=b.dataset.v;
    const unck=(f,val)=>{ const cb=box(f).querySelector(`input[value="${CSS.escape(val)}"]`); if(cb) cb.checked=false; };
    if(k==='q'||k==='all'){ S.q=''; q.value=''; } if(k==='type'||k==='all') S.type='';
    if(k==='prog'){ S.prog.delete(v); unck('prog',v); } if(k==='comm'){ S.comm.delete(v); unck('comm',v); }
    if(k==='all'){ S.prog.forEach(x=>unck('prog',x)); S.comm.forEach(x=>unck('comm',x)); S.prog.clear(); S.comm.clear(); }
    if(k==='yr'||k==='all'){ S.y1=S.y2=''; $('y1').value=$('y2').value=''; } if(k==='old'||k==='all'){ S.old=false; $('f-old').checked=false; }
    S.shown=PAGE; run(); q.focus(); });
  const fb=document.querySelector('.lib-filter-btn'); const panel=o=>{ fb.setAttribute('aria-expanded',o); $('lib-rail').classList.toggle('open',o); };
  fb.addEventListener('click',()=>panel(fb.getAttribute('aria-expanded')!=='true'));
  $('lib-done').addEventListener('click',()=>{ panel(false); $('lcount').scrollIntoView({block:'start'}); fb.focus({preventScroll:true}); });
  run();
})();</script>"""
(OUT/'documents.html').write_text(page('Document Library | TBRPC Concept B', f'Concept B, Document Library: every entry from the live tbrpc.org library ({len(LIB["documents"])} items, exported {LIB["exported"]}), sorted into types, programs, and committees. Titles open the live entry. Modeled on nasa.gov/missions search and filters.', LIB_CSS, LIB_PAGE + LIB_SCRIPT, 'tools', [(t, h, t == 'Plans, Documents and Reports') for t, h, _ in TOOLS_SUB]))
print('built document library concept')

# ============================================================ NEWSLETTERS, MEDIA, BRAND, ACCESSIBILITY, PRIVACY
NEWSL=f"""
  {page_head('Newsletters','Four newsletters, each on its own schedule. Subscribe to any of them or read past issues here.',("News and Events","news.html"),("Newsletters",None))}
  <div class="wrap"><ul class="cards3">{card3('council.jpg','Monthly','Council Newsletter','Meeting recaps, project launches, and what is coming next, about twice a month.','Latest: November 2026','#')}{card3('hurricane-sat.jpg','Quarterly','Emergency Management Newsletter','Preparedness, hazardous materials compliance, and recovery resources for local emergency managers.','Latest: Fall 2026','#')}{card3('map.jpg','Quarterly','GIS and Technology Newsletter','Data, planning tools, workflows, and methodologies, new under the Initiatives Plan.','Latest: Q4 2026','#')}</ul>
  <p style="margin:1.5rem 0 0"><a class="btn btn-dark" href="subscribe.html">Subscribe</a></p></div>
  <section class="band" aria-labelledby="bs-h"><div class="wrap two-col"><div class="prose"><h2 id="bs-h" style="margin-top:0">Bay Soundings</h2><p>The Council’s magazine about Tampa Bay since 1999, covering news and issues affecting the bay and its people, places, and wildlife. Published quarterly online and in print.</p><p><a class="btn btn-outline" href="#">Read Bay Soundings {EXT}</a></p></div><img src="img/cover-baysoundings.jpg" alt="Bay Soundings cover showing marsh grass and open water" width="700" height="438" style="border-radius:8px"></div></section>
  <section class="band" style="padding-top:0" aria-labelledby="arch-h"><div class="wrap"><div class="sec-head"><h2 id="arch-h">Archive</h2></div><table class="tbl"><thead><tr><th>Issue</th><th>Newsletter</th><th>Date</th></tr></thead><tbody>{''.join(f'<tr><td><a href="#">{t}</a></td><td>{n}</td><td>{d}</td></tr>' for t,n,d in [('Canopy study, summit registration, data center award','Council Newsletter','November 2026'),('Dengue debrief, Phoenix findings','Council Newsletter','October 2026'),('Hurricane season wrap-up','Emergency Management Newsletter','Fall 2026'),('Resilience Roadmap launch','Council Newsletter','September 2026'),('GeoHub refresh, 3D service menu','GIS and Technology Newsletter','Q3 2026')])}</tbody></table></div></section>
"""
(OUT/'newsletters.html').write_text(page('Newsletters | TBRPC Concept B','Concept B, Newsletters page modeled on nasa.gov/newsletters.',GEN_CSS,NEWSL,'news',[(t,h,t=='Council Newsletter') for t,h,_ in NEWS_SUB]))

MEDIA=f"""
  {page_head('Media Resources','Contacts, logos, boilerplate, and photos for journalists and partners covering the Council’s work.',("News and Events","news.html"),("Media Resources",None))}
  <div class="wrap two-col">
    <div class="prose">
      <h2 style="margin-top:0">Media Contact</h2><p><b>Maria Robles</b><br>Manager of Administration/Public Information<br>727-570-5151 ext. 11 · maria@tbrpc.org</p><p>We respond to deadline requests the same business day and can arrange interviews with program staff, data pulls, and maps.</p>
      <h2>Boilerplate</h2><p>Since 1962, the Tampa Bay Regional Planning Council has convened local governments and gubernatorial appointees to coordinate planning for the region’s future. The Council provides a forum for analyzing issues, resolving problems, and sharing solutions among the jurisdictions in Citrus, Hernando, Hillsborough, Manatee, Pasco, and Pinellas counties.</p>
      <h2>Photo Library</h2><p>Regional photography free for editorial and member-government use with credit to “Tampa Bay Regional Planning Council.”</p>
      <ul class="cards3" style="margin-top:1rem">{card3('hero-skyway.jpg','Photo','Sunshine Skyway Bridge','Aerial, 6000 x 4000','Download','#')}{card3('plant-park.jpg','Photo','Plant Park, Tampa','8000 x 5333','Download','#')}{card3('council.jpg','Photo','Council Members, 2026','Group photo in the chambers','Download','#')}</ul><p><a href="#">Browse all 140 photos</a></p>
    </div>
    <aside class="side-box"><h2>Downloads</h2><a class="btn btn-outline" href="brand.html">Logos and Brand Center</a><a class="btn btn-outline" href="#">Fact Sheet (PDF)</a><a class="btn btn-outline" href="#">Leadership Headshots</a><hr><h2>Recent Releases</h2><ul style="list-style:none;padding:0;margin:0;font-size:.95rem"><li style="padding-top:.4rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)"><a href="article.html">TBRPC Honored With 2026 Impact Award</a></li><li style="padding-top:.4rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)"><a href="article.html">Registration Opens for 2027 Summit</a></li><li style="padding:.4rem 0"><a href="news.html">All news releases</a></li></ul></aside>
  </div>
"""
(OUT/'media.html').write_text(page('Media Resources | TBRPC Concept B','Concept B, Media Resources page modeled on nasa.gov/news/media-contacts.',GEN_CSS,MEDIA,'news',[(t,h,t=='Media Resources') for t,h,_ in NEWS_SUB]))

BRAND_CSS=GEN_CSS+r"""
  .swatches{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:1rem}
  .swatches li{border-radius:8px;overflow:hidden;border:1px solid var(--line)}
  .swatches .c{height:90px}
  .swatches .b{padding:.7rem .9rem;font-size:.9rem}
  .swatches b{display:block;color:var(--night)}
  .swatches code{font-size:.85rem;color:var(--ink-2)}
  @media (max-width:800px){.swatches{grid-template-columns:repeat(2,1fr)}}
  .logos{display:grid;grid-template-columns:1fr 1fr;gap:1.25rem;list-style:none;margin:0;padding:0}
  .logos li{border:1px solid var(--line);border-radius:8px;padding:1.5rem;display:grid;gap:.75rem;justify-items:center}
  .logos li.dark{background:var(--night)}
  .logos img{max-height:80px;width:auto}
  .logos a{font-size:.9rem;font-weight:600}
  .type-sample{border:1px solid var(--line);border-radius:8px;padding:1.5rem}
  .type-sample .m{font-family:var(--serif);font-size:2.2rem;font-weight:900;color:var(--night);line-height:1.1}
  .type-sample .ps{font-size:1.1rem;margin-top:.75rem}
"""
BRAND=f"""
  {page_head('Brand Center','The Council’s logo, colors, and type, with the rules for using them. For partners, member governments, and media.',("About",None),("Brand Center",None))}
  <section class="band" style="padding-top:1rem" aria-labelledby="logo-h"><div class="wrap"><div class="sec-head"><h2 id="logo-h">Logo</h2><p>Use the horizontal logo wherever space allows, the stacked logo in square spaces, and the icon alone only at small sizes. Keep clear space equal to the height of the sun on every side.</p></div>
    <ul class="logos"><li><img src="logo-horizontal-white.png" alt="TBRPC horizontal logo, white" style="filter:invert(1) hue-rotate(180deg)"><a href="#">Download color PNG, SVG, EPS</a></li><li class="dark"><img src="logo-horizontal-white.png" alt="TBRPC horizontal logo, white on dark"><a href="#" style="color:#fff">Download white PNG, SVG</a></li><li><img src="logo-icon.png" alt="TBRPC icon"><a href="#">Download icon</a></li><li><div style="height:80px;display:grid;place-items:center;color:var(--ink-2)">Stacked logo</div><a href="#">Download stacked logo</a></li></ul>
    <div class="callout" style="margin-top:1.5rem"><b>Do not</b>Stretch, recolor, outline, rotate, or place the logo on busy photos without the white or dark version. Do not use the logo to imply the Council’s endorsement without written permission.</div></div></section>
  <section class="band" style="padding-top:0" aria-labelledby="col-h"><div class="wrap"><div class="sec-head"><h2 id="col-h">Colors</h2><p>All text pairings below meet WCAG 2.1 AA. Yellow is a background or accent, never a text color on white.</p></div>
    <ul class="swatches"><li><div class="c" style="background:#185568"></div><div class="b"><b>Teal</b><code>#185568</code></div></li><li><div class="c" style="background:#0E2229"></div><div class="b"><b>Night</b><code>#0E2229</code></div></li><li><div class="c" style="background:#5C9DA5"></div><div class="b"><b>Light Teal</b><code>#5C9DA5</code> · decorative</div></li><li><div class="c" style="background:#E3A538"></div><div class="b"><b>Sun</b><code>#E3A538</code> · dark text only</div></li><li><div class="c" style="background:#F1F6F7;border-bottom:1px solid var(--line)"></div><div class="b"><b>Mist</b><code>#F1F6F7</code></div></li></ul></div></section>
  <section class="band" style="padding-top:0" aria-labelledby="type-h"><div class="wrap two-col" style="grid-template-columns:1fr 1fr"><div><div class="sec-head"><h2 id="type-h">Typography</h2></div><div class="type-sample"><div class="m">Merriweather for headlines</div><p class="ps">Public Sans for everything else: body copy, navigation, labels, and data. Both are open-source and free, and Public Sans is the typeface of the U.S. Web Design System.</p></div></div><div class="prose"><h2 style="margin-top:0">Writing Style</h2><ul><li>Title Case for headings, navigation, and buttons.</li><li>“The Council” on second reference. “TBRPC” in headlines and where space is tight.</li><li>Plain language. Say what a program does before what it is called.</li><li>Counties in alphabetical order: Citrus, Hernando, Hillsborough, Manatee, Pasco, Pinellas.</li></ul><p><a class="btn btn-outline" href="#">Download the Style Guide (PDF)</a></p></div></div></section>
"""
(OUT/'brand.html').write_text(page('Brand Center | TBRPC Concept B','Concept B, Brand Center modeled on nasa.gov/nasa-brand-center.',BRAND_CSS,BRAND,'',about_sub('Brand Center')))

ACCESS=f"""
  {page_head('Accessibility Statement','The Tampa Bay Regional Planning Council is committed to making its website and digital services usable by everyone and to meeting the Web Content Accessibility Guidelines 2.1 at Level AA as required of state and local governments under Title II of the Americans with Disabilities Act.',("Accessibility",None))}
  {{ACC_DOC}}<div class="prose">
    <h2 style="margin-top:0">What We Do</h2><ul><li>Build every page to WCAG 2.1 AA: keyboard operable, screen-reader labeled, captioned video, sufficient contrast, no content that flashes.</li><li>Test with automated tools and manually with keyboard and screen readers before publishing new templates and review published content quarterly.</li><li>Publish documents as accessible PDFs or HTML. Documents created before April 2026 are being remediated in order of use.</li><li>Provide captions on all meeting recordings and transcripts on request.</li><li>Offer meeting accommodations, including sign language interpretation and alternative formats, with advance notice.</li></ul>
    <h2>Known Limitations</h2><ul><li>Some PDFs in the document archive published before April 2026 do not yet meet WCAG. Request an accessible version and we will provide one within five business days.</li><li>Third-party content embedded on this site, such as webcam streams, interactive maps from ArcGIS, and data from partner agencies, is controlled by its provider. We choose providers with accessible players where they exist and provide an alternative where they do not.</li></ul>
    <h2>Tell Us About a Problem</h2><p>If you cannot access something on this site, contact the accessibility coordinator. We respond within two business days and fix confirmed problems as quickly as we can.</p>
    <h2>Formal Complaints</h2><p>If you believe the Council has not met its obligations under the ADA or Section 504, you may file a grievance with the Civil Rights Coordinator at the address below or with the U.S. Department of Justice. The Council’s <a href="civil-rights.html">non-discrimination policy</a> describes how to file a complaint.</p>
    <p class="hint">Statement last reviewed December 1, 2026. Conformance claims to be verified by audit before launch.</p>
  </div><aside class="side-box"><h2>Accessibility Coordinator</h2><p>Maria Robles<br>Manager of Administration/Public Information<br>727-570-5151 ext. 11<br>Florida Relay: 711<br>maria@tbrpc.org</p><p>4000 Gateway Centre Blvd., Suite 100<br>Pinellas Park, Florida 33782</p><a class="btn btn-dark" href="contact.html">Report an Accessibility Problem</a></aside></div>
"""
_a0 = ACCESS.index('{ACC_DOC}'); _a1 = ACCESS.index('<aside class="side-box">'); _a2 = ACCESS.index('</aside>', _a1)
_abody = ACCESS[_a0 + len('{ACC_DOC}<div class="prose">'):_a1].rsplit('</div>', 1)[0]
_abody = _abody.replace('<p class="hint">', '<p class="doc-note">')
ACCESS = ACCESS[:_a0] + doc_layout(h2_sections(_abody), ACCESS[_a1 + len('<aside class="side-box">'):_a2]) + '\n'
(OUT/'accessibility.html').write_text(page('Accessibility Statement | TBRPC Concept B','Concept B, Accessibility Statement. Required under the DOJ Title II web rule; wording to be reviewed by counsel.',GEN_CSS,ACCESS,''))

PRIVACY=f"""
  {page_head('Privacy Policy','What this site collects, why, and what Florida law requires us to tell you.',("Privacy",None))}
  {{PRIV_DOC}}<div class="prose">
    <h2 style="margin-top:0">Public Records</h2><p>The Council is a public agency. Under Chapter 119, Florida Statutes, email and other communications sent to the Council are public records available for inspection unless exempted by law. If you do not want your email address released in response to a public records request, do not send electronic mail to this entity. Instead, contact this office by phone or in writing.</p>
    <h2>What We Collect</h2><ul><li><b>Forms.</b> Information you enter in a contact, subscription, reservation, or records request form, used to respond to you.</li><li><b>Analytics.</b> Aggregate page views and usage through Google Analytics and Microsoft Clarity, with IP addresses anonymized, used to improve the site.</li><li><b>Cookies.</b> Functional cookies for site features and analytics cookies you can decline.</li></ul>
    <h2>What We Do Not Do</h2><ul><li>Sell or share personal information with anyone for marketing.</li><li>Track you across other websites.</li></ul>
    <h2>Third Parties</h2><p>Live data, webcams, maps, and video on this site come from other agencies and services, each with its own privacy policy. Links to them are marked.</p>
    <h2>Questions</h2><p>Clerk to the Council, 727-570-5151, info@tbrpc.org.</p><p class="hint">Draft for review by counsel.</p>
  </div></div>
"""
_p0 = PRIVACY.index('{PRIV_DOC}')
_pbody = PRIVACY[_p0 + len('{PRIV_DOC}<div class="prose">'):].rsplit('</div></div>', 1)[0].replace('<p class="hint">', '<p class="doc-note">')
PRIVACY = PRIVACY[:_p0] + doc_layout(h2_sections(_pbody), '<h2>Questions?</h2><p>Clerk to the Council<br>727-570-5151<br>info@tbrpc.org</p><ul><li><a href="public-records.html">Request a Public Record</a></li><li><a href="accessibility.html">Accessibility Statement</a></li></ul>') + '\n'
(OUT/'privacy.html').write_text(page('Privacy Policy | TBRPC Concept B','Concept B, Privacy Policy draft.',GEN_CSS,PRIVACY,''))
print('built webcams + documents + newsletters + media + brand + accessibility + privacy')

# ============================================================ RESOURCE DETAIL
RES = f"""
  <div class="wrap art-head">{crumbs(("Home","index.html"),("Resources","tools.html"),("Plans, Documents and Reports","documents.html"))}<span class="kind" style="color:var(--teal)">Report · 2026</span><h1>Tampa Bay Regional Tree Canopy Study</h1><div class="meta"><span>Published October 12, 2026</span><span>·</span><span>84 pages</span><span>·</span><span>Accessible PDF and HTML</span></div></div>
  <div class="wrap two-col">
    <div class="prose"><img class="art-img" src="img/oaks.jpg" alt="A road shaded by a canopy of live oaks" width="900" height="594" style="margin-bottom:1.5rem"><h2 style="margin-top:0">Summary</h2><p>The first region-wide assessment of tree canopy across the six counties, built from 2024 satellite imagery and county inventories. The study finds canopy cover of 29 percent in the urban core, down two points since 2016, with the steepest losses in fast-growing suburbs of Pasco and Manatee counties. It recommends canopy goals for each member government, a shared planting priority map, and a regional nursery agreement.</p><h2>Contents</h2><ol><li>Methods and data sources</li><li>Canopy cover by county and municipality</li><li>Change since 2016</li><li>Heat, stormwater, and property value benefits</li><li>Management practices in use today</li><li>Opportunities for growth and recommendations</li></ol><p><a class="btn btn-dark" href="#">Download PDF (12 MB)</a> <a class="btn btn-outline" href="#" style="margin-left:.5rem">Read as HTML</a></p>
    <h2>Related</h2><ul class="cards3" style="margin-top:1rem">{card3('council.jpg','Recording','Council Meeting, October 12, 2026','Canopy study findings presented to the Council.','1:42:10','recording.html')}{card3('oaks.jpg','StoryMap','The Regional Tree Canopy','Where the canopy is growing and thinning.','Resources','tools.html')}{card3('vital-signs.html'.replace('vital-signs.html','heron.jpg'),'Indicator','Tree Canopy, Urban Core','29%, down 2 points since 2016.','Regional Information Center','vital-signs.html')}</ul></div>
    <aside class="side-box"><h2>Details</h2><dl><dt>Type</dt><dd>Report</dd><dt>Program</dt><dd><a href="program-environment.html">Environmental Planning</a>, <a href="program-data.html">Data &amp; Technology</a></dd><dt>Committee</dt><dd><a href="program-environment-abcm.html">Agency on Bay and Coastal Management</a></dd><dt>Project</dt><dd><a href="project.html">Tree Canopy Study</a></dd><dt>Partners</dt><dd>Six county governments, University of South Florida</dd><dt>Author</dt><dd>TBRPC Environmental Planning and GIS</dd><dt>Tags</dt><dd>{tagset(['Tree Canopy','Heat','Stormwater'],'Environment','ABCM','Tree Canopy Study')}</dd></dl><hr><a class="btn btn-outline" href="documents.html">Everything Tagged Tree Canopy</a><a class="btn btn-outline" href="#">Cite This Report</a></aside>
  </div>
"""
(OUT/'resource.html').write_text(page('Tampa Bay Regional Tree Canopy Study | TBRPC Concept B','Concept B, single resource template showing the shared tag model: topic, program, committee, and project tags link across the site.',SINGLE_CSS,RES,'tools',[(t,h,t=='Plans, Documents and Reports') for t,h,_ in TOOLS_SUB]))

# ============================================================ SEARCH, SUMMIT, AWARDS, HUB, SITEMAP, FORMS
SEARCH_ITEMS=''.join(f'<li style="border-top:1px solid var(--line);padding:1rem 0"><span class="kind" style="color:var(--teal)">{k}</span><h3 style="font-size:1.1rem;margin-top:.2rem"><a href="{h}" style="text-decoration:none;color:var(--ink)">{t}</a></h3><p style="margin:.3rem 0 0;color:var(--ink-2);font-size:.95rem">{d}</p></li>' for k,t,d,h in [('Report','Tampa Bay Regional Tree Canopy Study','The first region-wide assessment of tree canopy across the six counties...','resource.html'),('News','Tampa Bay\u2019s Regional Tree Canopy: Current Management and Opportunities for Growth','October 12, 2026','article.html'),('Recording','Council Meeting, October 12, 2026','Canopy study findings presented at 0:28:05','recording.html'),('Indicator','Tree Canopy, Urban Core','29%, down 2 points since 2016. Source: TBRPC canopy study','vital-signs.html'),('StoryMap','The Regional Tree Canopy','Where the canopy is growing, where it is thinning...','tools.html'),('Project','Tree Canopy Change Detection','Satellite analysis behind the regional canopy study','project.html'),('In the News','Study: Tampa Bay\u2019s tree canopy is shrinking in its fastest-growing suburbs','Bay News 9, October 14, 2026','in-the-news.html')])
SEARCH = f"""
  {page_head('Search','Search pages, news, documents, recordings, projects, events, staff, and live data.',("Search",None))}
  <div class="wrap"><form class="form" style="grid-template-columns:1fr auto;max-width:860px" onsubmit="event.preventDefault()"><div><label class="visually-hidden" for="sq">Search</label><input id="sq" type="search" value="tree canopy"></div><div><button class="btn btn-dark" type="submit" style="min-height:48px">Search</button></div></form>
  <div class="ftools" style="margin-top:1rem">{''.join(f'<button type="button" class="btn btn-outline" style="min-height:40px;padding:.3rem .9rem;font-size:.9rem" aria-pressed="{str(i==0).lower()}">{t}</button>' for i,t in enumerate(['All (14)','Documents (4)','News (3)','Recordings (2)','Projects (2)','Pages (2)','Live Data (1)']))}</div>
  <p class="hint">Sample results for <b>tree canopy</b>. Illustrative; production uses WordPress search with Relevanssi or SearchWP across all post types.</p>
  <ul class="news-list" style="list-style:none;padding:0;margin:1rem 0 0;max-width:860px">{SEARCH_ITEMS}</ul></div>
"""
(OUT/'search.html').write_text(page('Search | TBRPC Concept B','Concept B, search results template.',PROG_CSS,SEARCH,''))

SUMMIT = f"""
  <section class="page-hero" aria-labelledby="sh" style="min-height:min(60vh,560px)"><img src="img/summit.jpg" alt="" width="1000" height="667"><div class="wrap">{crumbs(("Home","index.html"),("News and Events","news.html"),("Regional Resiliency Summit",None))}<h1 id="sh">2027 Regional Resiliency Leadership Summit</h1><p>March 18 and 19, 2027 · Tampa Convention Center. Two days of sessions on Tampa Bay’s response to flooding, heat, and storms.</p><p><a class="btn btn-sun" href="#">Register</a> <a class="btn btn-ghost" href="#" style="margin-left:.5rem">Call for Speakers</a></p></div></section>
  <div class="wrap" style="padding-top:2.5rem"><ul class="facts"><li><b>600+</b><span>Attendees in 2026</span></li><li><b>40</b><span>Sessions and workshops</span></li><li><b>7</b><span>Counties represented</span></li><li><b>10th</b><span>Annual summit</span></li></ul></div>
  <section class="band" aria-labelledby="tr-h"><div class="wrap"><div class="sec-head"><h2 id="tr-h">2027 Tracks</h2></div><ul class="cards3">{card3('flooding.jpg','Track','After the Storms','Lessons from 2024 on evacuation, recovery, and rebuilding.','8 sessions')}{card3('seagrass.jpg','Track','The Coastal Master Plan','Living shorelines, surge barriers, and the unified regional strategy.','6 sessions')}{card3('heron.jpg','Track','Heat and Health','Canopy, cooling centers, and extreme heat planning.','5 sessions')}{card3('datacenter.jpg','Track','Paying for Resilience','FEMA, Resilient Florida, bonds, and the private sector.','7 sessions')}{card3('clearwater.jpg','Track','Seeing the Future','3D, AR, and simulation for public decisions.','4 sessions')}{card3('council.jpg','Track','Leadership Forum','Elected officials only: regional priorities for 2027.','Invitation')}</ul></div></section>
  <section class="band dark-band" aria-labelledby="past-h"><div class="wrap"><div class="sec-head"><h2 id="past-h">Past Summits</h2><a href="videos.html">All Session Recordings</a></div><ul class="cards3" style="color:var(--ink)">{card3('summit.jpg','2026','9th Summit, St. Petersburg','Opening plenary, 38 session recordings, presentations.','March 2026','recording.html')}{card3('summit-collage.jpg','2025','8th Summit, Tampa','Recordings and presentations.','March 2025','recording.html')}{card3('council.jpg','2024','7th Summit, Clearwater','Recordings and presentations.','March 2024','recording.html')}</ul></div></section>
  <section class="band" aria-labelledby="sp-h"><div class="wrap two-col" style="grid-template-columns:1fr 1fr"><div class="prose"><h2 id="sp-h" style="margin-top:0">Sponsor the Summit</h2><p>Sponsorship packages start at $2,500. Member governments attend at member rates.</p><p><a class="btn btn-dark" href="#">Sponsorship Prospectus (PDF)</a></p></div><div class="prose"><h2 style="margin-top:0">Logistics</h2><p>Tampa Convention Center, 333 S. Franklin St. Room block at the Embassy Suites Downtown through February 20. Registration includes meals, materials, and recordings.</p><p>Accommodation requests: 727-570-5151 or summit@tbrpc.org by March 4.</p></div></div></section>
"""
(OUT/'summit.html').write_text(page('Regional Resiliency Leadership Summit | TBRPC Concept B','Concept B, Summit page. Dates, counts, and tracks are illustrative.',GEN_CSS,SUMMIT,'news',[(t,h,t=='Resiliency Summit') for t,h,_ in NEWS_SUB]))

AWARDS = f"""
  <section class="page-hero" aria-labelledby="ah" style="min-height:min(60vh,560px)"><img src="img/summit-collage.jpg" alt="" width="700" height="438"><div class="wrap">{crumbs(("Home","index.html"),("News and Events","news.html"),("Future of the Region Awards",None))}<h1 id="ah">Future of the Region Awards</h1><p>Recognizing projects, programs, and people in the Tampa Bay region since 1993. Nominations for the 33rd awards open January 12, 2027.</p><p><a class="btn btn-sun" href="#">Nominate a Project</a></p></div></section>
  <section class="band" aria-labelledby="cat-h"><div class="wrap"><div class="sec-head"><div><h2 id="cat-h">Categories</h2><p>Nominations are open to any public, private, or nonprofit organization in the six counties. Projects must be complete or substantially complete.</p></div></div><ul class="benefits" style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:1.25rem">{''.join(f'<li style="background:var(--mist);border-radius:8px;padding:1.3rem 1.4rem"><h3 style="font-size:1.1rem;color:var(--night)">{t}</h3><p style="margin:.4rem 0 0;color:var(--ink-2);font-size:.95rem">{d}</p></li>' for t,d in [('Community Service','Programs that serve residents and neighborhoods.'),('Development and Infrastructure','Projects that shape how the region grows and moves.'),('Environmental','Protection and restoration of natural resources.'),('Public Safety and Resilience','Preparedness, response, and adaptation.'),('Planning and Technology','Plans, tools, and visualizations that inform public decisions.'),('Charles A. McIntosh Jr. Award','The top award, for one project that reflects all of the above.')])}</ul></div></section>
  <section class="band" style="padding-top:0" aria-labelledby="win-h"><div class="wrap"><div class="sec-head"><h2 id="win-h">2026 Winners</h2><a href="#">All Past Winners</a></div><ul class="cards3">{card3('cover-trails.jpg','Planning and Technology','Hillsborough Trails Economic Analysis','Hillsborough TPO and TBRPC.','2026 winner')}{card3('safety-harbor.jpg','Environmental','Safety Harbor Living Shoreline','City of Safety Harbor.','2026 winner')}{card3('phoenix.jpg','Public Safety and Resilience','Pinellas Evacuation Zone Redesign','Pinellas County Emergency Management.','2026 McIntosh Award')}</ul></div></section>
  <section class="band dark-band" aria-labelledby="lunch-h"><div class="wrap two-col" style="grid-template-columns:1fr 1fr;align-items:center"><div><h2 id="lunch-h">Awards Luncheon</h2><p style="margin-top:.75rem">Friday, June 4, 2027 · Hilton Tampa Downtown. Tables and individual seats available in April.</p><a class="btn btn-sun" href="#">Join the Mailing List</a></div><ul class="facts" style="grid-template-columns:1fr 1fr"><li style="border-top-color:var(--sun)"><b style="color:#fff">32</b><span style="color:#C9D9DE">Years of awards</span></li><li><b style="color:#fff">400+</b><span style="color:#C9D9DE">Projects honored</span></li></ul></div></section>
"""
(OUT/'awards.html').write_text(page('Future of the Region Awards | TBRPC Concept B','Concept B, Awards page. Categories, winners, and dates are illustrative.',GEN_CSS,AWARDS,'news',[(t,h,t=='Future of the Region Awards') for t,h,_ in NEWS_SUB]))

HUB = f"""
  <section class="page-hero" aria-labelledby="hh" style="min-height:min(50vh,440px)"><img src="img/palms-wind.jpg" alt="" width="700" height="438"><div class="wrap">{crumbs(("Home","index.html"),("Regional Information Center","information-center.html"),("Hurricane Resource Hub",None))}<h1 id="hh">Hurricane Resource Hub</h1><p>Live conditions and the region’s official resources, updated through the season.</p></div></section>
  <div class="wrap" style="padding-top:2rem"><div class="callout" style="max-width:none;border-left-color:#D8402B"><b>Current status: no active tropical threat to Tampa Bay</b>National Hurricane Center, updated 1:00 p.m. During a watch or warning this box shows evacuation orders, shelter openings, and county emergency lines, pulled from each county’s feed.</div></div>
  <section class="band" aria-labelledby="live-h"><div class="wrap"><div class="sec-head"><h2 id="live-h">Live Conditions</h2><a href="live-data.html">All Live Data</a></div><ul class="cards3">{card3('hurricane-sat.jpg','NHC · Live','Tropical Outlook','Atlantic basin, next 7 days.','Source: National Hurricane Center')}{card3('seagrass.jpg','NOAA · Live','Tides and Surge, St. Petersburg','Observed and predicted water levels.','Source: NOAA station 8726520')}{card3('hero-skyway.jpg','FDOT · Live','Bridges and Evacuation Routes','Skyway, Howard Frankland, Gandy, Courtney Campbell.','Source: FL511')}</ul></div></section>
  <section class="band" style="padding-top:0" aria-labelledby="prep-h"><div class="wrap two-col" style="grid-template-columns:1fr 1fr 1fr"><div class="prose"><h2 id="prep-h" style="margin-top:0">Prepare</h2><ul><li><a href="#">Know your evacuation zone</a> (by county)</li><li><a href="#">Build a kit and a plan</a></li><li><a href="#">Flood insurance and the 30-day wait</a></li><li><a href="#">Special needs registry</a></li><li><a href="#">Project Phoenix: what a Category 4 would do</a></li></ul></div><div class="prose"><h2 style="margin-top:0">Respond</h2><ul><li><a href="#">County emergency management lines</a></li><li><a href="#">Shelter status</a> (live during events)</li><li><a href="#">Sandbag locations</a></li><li><a href="#">Power outage maps</a></li><li><a href="#">Report hazardous materials releases</a></li></ul></div><div class="prose"><h2 style="margin-top:0">Recover</h2><ul><li><a href="#">FEMA Individual Assistance</a></li><li><a href="#">Disaster Recovery Hub</a> for local governments</li><li><a href="#">Debris pickup schedules</a></li><li><a href="#">Permits for repairs and the 50 percent rule</a></li><li><a href="#">Mental health and legal aid</a></li></ul></div></div></section>
  <section class="band dark-band" aria-labelledby="gov-h"><div class="wrap"><div class="sec-head"><div><h2 id="gov-h">For Local Governments</h2><p>Resources from the Council’s emergency management program.</p></div></div><ul class="cards3" style="color:var(--ink)">{card3('phoenix.jpg','Exercise','Project Phoenix 2.0','Run the regional simulation with your staff.','','project.html')}{card3('hurricane-sat.jpg','Report','Debby, Helene, Milton Post-Hurricanes Session','Findings and recommendations.','','resource.html')}{card3('standing-water.jpg','Committee','Local Emergency Planning Committee','Hazardous materials planning and training.','','committee-lepc.html')}</ul></div></section>
"""
(OUT/'hub-hurricane.html').write_text(page('Hurricane Resource Hub | TBRPC Concept B','Concept B, resource hub template under Live Data with live status feeds. Links are placeholders.',GEN_CSS,HUB,'ric',ric_sub('')))

SUB = f"""
  {page_head('Subscribe','Choose the lists you want. You can unsubscribe at any time.',("Subscribe",None))}
  <div class="wrap"><form class="form" id="subf" novalidate><div><label for="s-email">Email</label><input id="s-email" type="email" autocomplete="email" required></div><div><label for="s-name">Name (optional)</label><input id="s-name" autocomplete="name"></div><div><label for="s-org">Organization (optional)</label><input id="s-org" autocomplete="organization"></div><div><label for="s-role">I am a</label><select id="s-role"><option>Resident</option><option>Local government staff or official</option><option>Business or nonprofit</option><option>Student or educator</option><option>Media</option><option>Vendor</option></select></div>
  <fieldset><legend>Lists</legend><div class="chk"><label><input type="checkbox" checked>Council Newsletter (twice monthly)</label><label><input type="checkbox">Meeting notices and agendas</label><label><input type="checkbox">Emergency Management Newsletter (quarterly)</label><label><input type="checkbox">GIS and Technology Newsletter (quarterly)</label><label><input type="checkbox">Bay Soundings (quarterly)</label><label><input type="checkbox">Regional Resiliency Summit</label><label><input type="checkbox">Future of the Region Awards</label><label><input type="checkbox">Requests for proposals (vendors)</label><label><input type="checkbox">News releases (media)</label></div></fieldset>
  <div class="full"><button class="btn btn-dark" type="submit">Subscribe</button><p class="hint">Delivered through Constant Contact. Email addresses are public records under Florida law.</p></div></form>{form_ok('subf','subok','<b>Check your inbox.</b> Confirm your address in the email we just sent to finish subscribing.')}</div>
"""
(OUT/'subscribe.html').write_text(page('Subscribe | TBRPC Concept B','Concept B, subscription preferences form.',GEN_CSS,SUB,'news',[(t,h,t=='Subscribe') for t,h,_ in NEWS_SUB]))

PRF = f"""
  {page_head('Request a Public Record','The Council’s records are public under Chapter 119, Florida Statutes. Most are already online. For anything else, tell us what you need.',("Public Records",None))}
  <div class="wrap two-col"><div><form class="form" id="prf" novalidate><div><label for="p-name">Your name (optional under Florida law)</label><input id="p-name" autocomplete="name"></div><div><label for="p-email">Email or phone for delivery</label><input id="p-email" required></div><div class="full"><label for="p-desc">Describe the records</label><textarea id="p-desc" placeholder="Dates, meeting, or project names, document types. The more specific, the faster." required></textarea></div><div><label for="p-fmt">Preferred format</label><select id="p-fmt"><option>Electronic (PDF or original format)</option><option>Accessible format (specify below)</option><option>Paper copies</option><option>Inspect in person</option></select></div><div><label for="p-date">Needed by (optional)</label><input id="p-date" type="date"></div><div class="full"><button class="btn btn-dark" type="submit">Submit Request</button><p class="hint">Routine requests are filled within five business days at no charge. Extensive requests may incur a fee at the statutory rate; we will estimate it before starting.</p></div></form>{form_ok('prf','prok','<b>Request received.</b> The Records Custodian will acknowledge within one business day.')}</div>
  <aside class="side-box"><h2>Already Online</h2><p>Most requests can be answered from these pages.</p><ul style="list-style:none;padding:0;margin:0;font-size:.95rem"><li style="padding-top:.4rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)"><a href="documents.html">Plans, documents, and reports</a></li><li style="padding-top:.4rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)"><a href="committee-council.html">Agendas and minutes</a></li><li style="padding-top:.4rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)"><a href="videos.html">Meeting recordings</a></li><li style="padding-top:.4rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)"><a href="dri.html">DRI records</a></li><li style="padding:.4rem 0"><a href="rfps.html">Procurement</a></li></ul><hr><h2>Records Custodian</h2><p>Clerk to the Council<br>4000 Gateway Centre Blvd., Suite 100<br>Pinellas Park, FL 33782<br>727-570-5151 · info@tbrpc.org</p></aside></div>
"""
(OUT/'public-records.html').write_text(page('Request a Public Record | TBRPC Concept B','Concept B, public records request form.',GEN_CSS,PRF,''))

TA = f"""
  {page_head('Request Technical Assistance','Member governments and public agencies can contract directly with the Council for planning support without a procurement process. Start here, and Council staff will contact you to discuss your project.',("Services","services.html"),("Request Technical Assistance",None))}
  <div class="wrap two-col ta-layout"><div><form class="form" id="taf" novalidate><div><label for="t-name">Your name</label><input id="t-name" autocomplete="name" required></div><div><label for="t-title">Title</label><input id="t-title" autocomplete="organization-title"></div><div><label for="t-gov">Government or agency</label><input id="t-gov" autocomplete="organization" required></div><div><label for="t-email">Email</label><input id="t-email" type="email" required></div><div><label for="t-phone">Phone</label><input id="t-phone" type="tel"></div><div><label for="t-when">When do you need it?</label><select id="t-when"><option>Exploring, no deadline</option><option>Within 3 months</option><option>Within 1 month</option><option>Urgent</option></select></div>
  <fieldset><legend>What kind of help?</legend><div class="chk"><label><input type="checkbox">Planning or policy</label><label><input type="checkbox">Economic or fiscal analysis</label><label><input type="checkbox">Vulnerability assessment</label><label><input type="checkbox">GIS or mapping</label><label><input type="checkbox">3D, AR, or visualization</label><label><input type="checkbox">Grant writing</label><label><input type="checkbox">Emergency exercise</label><label><input type="checkbox">Public engagement</label><label><input type="checkbox">Not sure yet</label></div></fieldset>
  <div class="full"><label for="t-desc">Tell us about the project</label><textarea id="t-desc" placeholder="What decision are you trying to make and what would help you make it?" required></textarea></div><div><label for="t-budget">Budget range (optional)</label><select id="t-budget"><option>Not sure</option><option>Under $10,000</option><option>$10,000 to $50,000</option><option>$50,000 to $150,000</option><option>Over $150,000</option></select></div><div><label for="t-fund">Funding source (optional)</label><input id="t-fund" placeholder="General fund, grant, CDBG-DR..."></div><div class="full"><button class="btn btn-dark" type="submit">Send Request</button><p class="hint">Nonprofits and businesses can also contract with the Council at standard rates using this form.</p></div></form>{form_ok('taf','taok','<b>Request received.</b> Council staff will contact you to discuss your project.')}</div>
  <aside class="side-box"><h2>How It Works</h2><ol class="steps" style="font-size:.95rem"><li><div><b>You describe the need.</b>A sentence or a page.</div></li><li><div><b>We scope the project.</b>A short call, then a written estimate at member rates.</div></li><li><div><b>You approve the estimate.</b>Your manager or board signs; no RFP.</div></li><li><div><b>We get started.</b>Most projects start within a month.</div></li></ol><hr><a class="btn btn-outline" href="services.html">All Services</a><a class="btn btn-outline" href="projects.html">Past Projects</a></aside></div>
"""
(OUT/'request-assistance.html').write_text(page('Request Technical Assistance | TBRPC Concept B','Concept B, technical assistance intake form.',GEN_CSS,TA,'',[(t,h,t=='All Services') for t,h in PROG_SUB_ALL]))

# ============================================================ REGIONAL INFORMATION CENTER (landing)
RICH_CSS = GEN_CSS + r"""
  .ric-doors{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.25rem}
  .ric-door{position:relative;border-radius:var(--radius);overflow:hidden;background:var(--mist);display:flex;flex-direction:column}
  .ric-door img{aspect-ratio:16/9;object-fit:cover;width:100%}
  .ric-door .body{padding:1rem 1.2rem 1.2rem;display:flex;flex-direction:column;gap:.35rem}
  .ric-door .k{font-size:.78rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--teal)}
  .ric-door h3{font-size:1.15rem;margin:0}
  .ric-door h3 a{color:var(--night);text-decoration:none}
  .ric-door h3 a::after{content:"";position:absolute;inset:0}
  .ric-door p{margin:0;color:var(--ink-2);font-size:.96rem;line-height:1.5}
  .ric-door:hover{background:#E3EDF0}
  .ric-door:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .ric-door:has(a:focus-visible){box-shadow:var(--focus)}
  .ric-then{width:100%;border-collapse:collapse;font-size:.95rem;margin:.5rem 0 1rem}
  .ric-then th,.ric-then td{text-align:left;vertical-align:top;padding:.7rem .8rem .7rem 0;border-bottom:1px solid var(--line)}
  .ric-then th{font-size:.8rem;letter-spacing:.04em;text-transform:uppercase;color:var(--ink-2)}
  .ric-then td:first-child{width:42%;color:var(--ink)}
  .ric-then a{font-weight:600}
  .ric-then svg{width:12px;height:12px;margin-left:.2rem;vertical-align:-1px}
  .ric-topics{list-style:none;margin:.5rem 0 1rem;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}
  .ric-topics>li{background:var(--mist);border-radius:8px;padding:1rem 1.1rem;margin:0}
  .ric-topics h3{font-size:1.02rem;margin:0 0 .4rem;color:var(--night)}
  .ric-topics ul{list-style:none;margin:0;padding:0;font-size:.93rem}
  .ric-topics ul li{margin:.3rem 0}
  .ric-topics svg{width:12px;height:12px;margin-left:.2rem;vertical-align:-1px}
  .ric-ask{background:var(--mist)}
  .ric-ask .two-col>.side-box{order:0}
  @media (max-width:1000px){.ric-doors{grid-template-columns:1fr 1fr}}
  @media (max-width:640px){.ric-doors,.ric-topics{grid-template-columns:1fr}.ric-then td:first-child{width:auto}.ric-then th:first-child{width:45%}}
"""
def _x(t,u): return f'<a href="{u}">{t} {EXT}</a>'
RIC_DOORS=[
 ('live-data.html','palms-wind.jpg','Live','Live Data','Weather, tides, traffic, ports, the economy, and disaster recovery, pulled from source agencies as they update.'),
 ('vital-signs.html','skyline.jpg','Indicators','Regional Indicators','Population, jobs, income, housing, environment, and resilience, with the source and date on every number.'),
 ('#census','plant-park.jpg','Census','Census and Population Data','County and city profiles, current estimates, and historic census counts back to 1970.'),
 ('program-data-geohub.html','map.jpg','Maps','Maps and GIS Data','Regional GIS layers, web maps, flood maps, and topographic maps, free to view and download.'),
 ('documents.html','cover-region.jpg','Library','Plans, Documents and Reports','Every Council plan, study, and report, searchable and ready to download.'),
 ('dri.html','oaks.jpg','Archive','DRI Records','Developments of Regional Impact reviewed by the Council, with development orders and monitoring reports.'),
]
RIC_THEN=[
 ('Books, periodicals, and reports in the library catalog', f'<a href="documents.html">Plans, Documents and Reports</a>, searchable by program, county, and year'),
 ('Development of Regional Impact applications', '<a href="dri.html">DRI Records</a>, plus the state database at FloridaCommerce'),
 ('Local government comprehensive plans', '<a href="members.html">Our Members</a>, with a link to each government’s current plan (links to be confirmed)'),
 ('FEMA floodplain maps', _x('FEMA Flood Map Service Center','https://msc.fema.gov/portal/home')+' and the <a href="program-data-geohub.html">GeoHub</a> flood layers'),
 ('U.S. Geological Survey quad maps', _x('USGS topoView','https://ngmdb.usgs.gov/topoview/')+', current and historic quads for the region'),
 ('Geographic Information System (GIS) maps', '<a href="program-data-geohub.html">GeoHub</a> and <a href="program-data-web-maps.html">Web Maps</a>'),
 ('Home Mortgage Disclosure Act reports', _x('FFIEC HMDA Data Browser','https://ffiec.cfpb.gov/data-browser/')+', filterable by county and lender'),
 ('Census volumes and census maps', '<a href="#census">Census and Population Data</a> below'),
 ('Staff data service for custom requests', '<a href="#ask">Ask the RIC</a>, by form, email, or phone'),
]
RIC_TOPICS=[
 ('Aging',[('Regional Indicators: People','vital-signs.html'),('Florida Department of Elder Affairs','https://elderaffairs.org/')]),
 ('Environment',[('Environmental Planning','program-environment.html'),('Tampa Bay Estuary Program','https://tbep.org/'),('Tampa Bay Water Atlas','https://tampabay.wateratlas.usf.edu/')]),
 ('Economy',[('Economic Development','program-economy.html'),('Tampa Bay CEDS','project-tampa-bay-ceds.html'),('Economy and Growth, Live','live-data.html#econ-h')]),
 ('Disaster Preparedness',[('Hurricane Resource Hub','hub-hurricane.html'),('Regional Evacuation Study','project-regional-evacuation-study.html'),('Florida Division of Emergency Management','https://www.floridadisaster.org/')]),
 ('Housing',[('Regional Indicators: Housing','vital-signs.html'),('Florida Housing Data Clearinghouse','https://flhousingdata.shimberg.ufl.edu/'),('HMDA Data Browser','https://ffiec.cfpb.gov/data-browser/')]),
 ('Planning',[('Projects','projects.html'),('Developments of Regional Impact','dri.html'),('Comprehensive Plans by Member','members.html')]),
 ('Public Facilities',[('GeoHub Data','program-data-geohub.html'),('Resilience Roadmap','program-data-roadmap.html')]),
 ('Transportation',[('Traffic, Transit and Ports, Live','live-data.html#move-h'),('Florida Department of Transportation','https://www.fdot.gov/')]),
]
def _tl(t,u): return _x(t,u) if u.startswith('http') else f'<a href="{u}">{t}</a>'
RIC_CENSUS=doc_links([
 ('QuickFacts by County and City','https://www.census.gov/quickfacts/','The fastest way to get population, income, housing, and education figures for any county or city.'),
 ('data.census.gov','https://data.census.gov/','Full tables from the decennial census and the American Community Survey, down to the block group.'),
 ('Florida Population Estimates','https://www.bebr.ufl.edu/population/','Official annual estimates and projections for Florida counties and cities from the University of Florida.'),
 ('Florida Office of Economic and Demographic Research','https://edr.state.fl.us/','State demographic and economic data, including Florida census products.'),
 ('Historic Census, 1970 to 1990','https://www.nhgis.org/','NHGIS has the census tables and boundary files the RIC once kept in print, free with an account.'),
]).replace('<a href="http','<a target="_blank" rel="noopener" href="http')
RICH = f"""
  {page_head('Regional Information Center','The Council’s research library, now fully online. Find data, maps, plans, and records about the Tampa Bay region, or ask staff for help finding what you need.',("Regional Information Center",None))}
  <section class="band" aria-label="Start here" style="padding-top:1rem"><div class="wrap"><ul class="ric-doors">{''.join(f'<li class="ric-door"><img src="img/{i}" alt="" width="700" height="394" loading="lazy"><div class="body"><span class="k">{k}</span><h3><a href="{h}">{t}</a></h3><p>{d}</p></div></li>' for h,i,k,t,d in RIC_DOORS)}</ul></div></section>
  {doc_layout([
    ('collection','What the Library Held, Now Online',f'<p>The Regional Information Center began as a library at the Council office, with books, census volumes, and maps on the shelves and staff to help with custom data requests. Everything in the old collection now has an online home.</p><table class="ric-then"><thead><tr><th scope="col">In the Library</th><th scope="col">Online Now</th></tr></thead><tbody>{"".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in RIC_THEN)}</tbody></table>'),
    ('census','Census and Population Data','<p>The RIC was an affiliate of the Florida State Data Center, which gave the region direct access to census products for the state (current affiliation to be confirmed). Today the same data is free online. Start with these sources, or <a href="#ask">ask the RIC</a> for a custom table.</p>'+RIC_CENSUS),
    ('topics','Find Information by Topic','<p>The library was organized around the questions people brought to it. These guides point to the best Council and outside sources for each.</p><ul class="ric-topics">'+''.join(f'<li><h3>{t}</h3><ul>{"".join(f"<li>{_tl(a,u)}</li>" for a,u in ls)}</ul></li>' for t,ls in RIC_TOPICS)+'</ul>'),
  ], '<h2>Ask the RIC</h2><p>Can’t find it? Council staff can pull a custom table, map, or report for you.</p><a class="btn btn-dark" href="#ask">Ask a Question</a><ul><li><a href="live-data.html">Live Data</a></li><li><a href="documents.html">Document Library</a></li><li><a href="public-records.html">Request a Public Record</a></li></ul>')}
  <section class="band ric-ask" id="ask" aria-labelledby="ask-h" style="margin-top:3rem"><div class="wrap two-col">
    <div><h2 id="ask-h" style="margin-top:0">Ask the RIC</h2><p style="color:var(--ink-2);max-width:40em">The data service from the old library continues online. Tell us what you are looking for and a staff member will follow up by email. There is no charge for most requests.</p>
    <form class="form" id="ricf" novalidate><div><label for="r-name">Your name</label><input id="r-name" autocomplete="name" required></div><div><label for="r-email">Email</label><input id="r-email" type="email" autocomplete="email" required></div><div><label for="r-org">Organization (optional)</label><input id="r-org" autocomplete="organization"></div><div><label for="r-topic">What do you need?</label><select id="r-topic"><option>Census or population data</option><option>Economic or housing data</option><option>A map or GIS data</option><option>A plan or report</option><option>DRI records</option><option>Something else</option></select></div><div><label for="r-area">Area</label><select id="r-area"><option>The whole region</option><option>Citrus County</option><option>Hernando County</option><option>Hillsborough County</option><option>Manatee County</option><option>Pasco County</option><option>Pinellas County</option><option>A city or neighborhood</option></select></div><div><label for="r-fmt">Preferred format (optional)</label><select id="r-fmt"><option>No preference</option><option>Spreadsheet</option><option>Map or GIS file</option><option>PDF report</option></select></div><div class="full"><label for="r-msg">Your question</label><textarea id="r-msg" placeholder="What are you trying to find out, and for what area and years?" required></textarea></div><div class="full"><button class="btn btn-dark" type="submit">Send Question</button><p class="hint">Email addresses sent to the Council are public records under Florida law.</p></div></form>{form_ok('ricf','ricok','<b>Question sent.</b> A staff member will follow up by email.')}</div>
    <aside class="side-box"><h2>Other Ways to Ask</h2><p>727-570-5151<br>info@tbrpc.org</p><p>Requests for copies of Council records go through <a href="public-records.html">public records</a>. Larger research projects for member governments go through <a href="request-assistance.html">technical assistance</a>.</p></aside>
  </div></section>
"""
(OUT/'information-center.html').write_text(page('Regional Information Center | TBRPC Concept B','Concept B, Regional Information Center: the Council’s former research library rebuilt online. Outside links are real; the State Data Center affiliation and comprehensive plan links need staff confirmation.',RICH_CSS,RICH,'ric',ric_sub('Overview')))

SITEMAP_DATA = [
 ('About',[('Who We Are','about.html'),('What Guides Us','guides.html'),('Our Members','members.html'),('Membership Benefits','membership.html'),('Leadership','leadership.html'),('Staff Directory','staff.html'),('Careers','careers.html'),('Requests for Proposals','rfps.html'),('Brand Center','brand.html'),('Reserve the Council Chambers','meeting-space.html'),('Contact','contact.html')]),
 ('What We Do',[('Services','services.html'),('Resiliency Planning','program-resiliency.html'),('Emergency Management','program-emergency.html'),('Environmental Planning','program-environment.html'),('Economic Development','program-economy.html'),('Data & Technology','program-data.html'),('Projects','projects.html'),('Request Technical Assistance','request-assistance.html')]),
 ('Committees',[('Agency on Bay and Coastal Management','program-environment-abcm.html'),('Regional Resiliency Coalition','committee-coalition.html'),('Local Emergency Planning Committee','committee-lepc.html'),('Stormwater Education and Training Committee','committee-stormwater.html'),('Courtney Campbell Scenic Highway','committee-scenic.html'),('Get Involved','get-involved.html')]),
 ('News and Events',[('News Releases','news.html'),('Recently Published','recent.html'),('In the News','in-the-news.html'),('Newsletters','newsletters.html'),('Events and Meetings','events.html'),('Regional Resiliency Summit','summit.html'),('Future of the Region Awards','awards.html'),('Media Resources','media.html'),('Subscribe','subscribe.html')]),
 ('Resources',[('Resources','tools.html'),('Plans, Documents and Reports','documents.html'),('Videos and Recordings','videos.html'),('Example Recording','recording.html'),('Example Resource','resource.html')]),
 ('Regional Information Center',[('Regional Information Center','information-center.html'),('Live Data','live-data.html'),('Regional Indicators','vital-signs.html'),('Live Cameras','webcams.html'),('Hurricane Resource Hub','hub-hurricane.html'),('Developments of Regional Impact','dri.html')]),
 ('Utility',[('Search','search.html'),('Accessibility Statement','accessibility.html'),('Privacy Policy','privacy.html'),('Request a Public Record','public-records.html'),('Example Article','article.html'),('Example Event','event.html'),('Example Project','project.html')]),
]
# extend the sitemap with the sub-pages and new pages
_sm = dict(SITEMAP_DATA)
_gov = [('Governance','governance.html'),('Council Meetings','committee-council.html'),('Agendas and Meeting Materials','meeting-materials.html'),('Leadership','leadership.html'),('Our Members','members.html'),('Membership Benefits','membership.html'),('How to Attend a Meeting','attend.html'),('Budget and Financial Reports','budget.html'),('Non-Discrimination and Civil Rights','civil-rights.html')]
_sm['About'] = [x for x in _sm['About'] if x[1] not in {h for _, h in _gov}]
_sm = dict([('About', _sm['About']), ('Governance', _gov)] + [(k, v) for k, v in _sm.items() if k != 'About'])
_wwd = []
for t,h in _sm['What We Do']:
    _wwd.append((t,h))
    k = h[len('program-'):-len('.html')] if h.startswith('program-') else None
    if k in SUB_TABS: _wwd += [(title, sub_href(k, slug), 2) for title, slug, _tab in SUB_TABS[k]]
_sm['What We Do'] = _wwd
_wwd2 = []
for t,h,*lv in _sm['What We Do']:
    _wwd2.append((t,h,*lv))
    if h == 'projects.html':
        _wwd2 += sorted(((d['title'], 'project.html' if sl == 'project-phoenix' else f'project-{sl}.html', 2) for sl, d in PROJECTS_RES.items()), key=lambda x: x[0])
_sm['What We Do'] = _wwd2
_sm['Regional Information Center'] += [('Disaster Recovery Hub','hub-recovery.html'),('Red Tide Resource Hub','hub-redtide.html'),('Resilient Shorelines Resource Hub','hub-reach.html'),('Data Center Resource Hub','hub-datacenter.html')]
_sm['Utility'] += [('Example Job Posting','job.html'),('Example Solicitation','rfp.html')]
SITEMAP_DATA = [(('Resources' if g=='Resources' else g), v) for g,v in _sm.items()]
def _smcol(g,items):
    lis=''.join(f'<li style="padding:.3rem 0{";padding-left:1.1rem;font-size:.93rem" if len(x)>2 else ""}"><a href="{x[1]}">{x[0]}</a></li>' for x in items)
    return f'<div><h2 style="font-size:1.1rem;margin-bottom:.5rem">{g}</h2><ul style="list-style:none;padding:0;margin:0">{lis}</ul></div>'
SITEMAP_COLS=''.join(_smcol(g,i) for g,i in SITEMAP_DATA)
SITEMAP = f"""
  {page_head('Sitemap','Every page in the prototype, grouped by section.',("Sitemap",None))}
  <div class="wrap sitemap-cols">{SITEMAP_COLS}</div>
"""
(OUT/'sitemap.html').write_text(page('Sitemap | TBRPC Concept B','Concept B, sitemap of all prototype pages.',GEN_CSS,SITEMAP,''))
print('built resource + search + summit + awards + hub + subscribe + public-records + request-assistance + sitemap')

# ============================================================ VIDEOS AND RECORDINGS (Resources)
VID_CSS = RIC_CSS
VIDEOS = f"""
  <div class="wrap ric-head">
    <p class="crumbs"><a href="index.html">Home</a> <span class="sep" aria-hidden="true">›</span> <a href="tools.html">Resources</a> <span class="sep" aria-hidden="true">›</span> Videos and Recordings</p>
    <h1>Videos and Recordings</h1>
    <p>Every public meeting of the Council and its committees, recorded with captions and chapters, plus project films, simulations, and explainers. Live data is on the <a href="information-center.html" style="color:#fff">Regional Information Center</a>.</p>
    <ul class="chips" aria-label="Filter by type">
      <li><button type="button" aria-pressed="true" data-filter="all">All</button></li>
      <li><button type="button" aria-pressed="false" data-filter="recording">Meeting Recordings</button></li>
      <li><button type="button" aria-pressed="false" data-filter="film">Project Films</button></li>
      <li><button type="button" aria-pressed="false" data-filter="hub">Summit Sessions</button></li>
    </ul>
    <article class="stage" aria-label="Latest recording">
      <img src="img/council.jpg" alt="" width="900" height="594">
      <div class="t">
        <span class="kind">Latest Council Meeting</span>
        <h2>Council Meeting, October 12, 2026</h2>
        <p>Regional canopy study findings, the 2027 budget outlook, and a resolution supporting the Tampa Bay Coastal Master Plan. Chaptered, with captions and a transcript.</p>
        <a class="btn btn-sun play" href="recording.html"><span class="disc"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 1l9 5-9 5z" fill="currentColor"/></svg></span>Watch Recording <span style="font-weight:500">· 1 hr 42 min</span></a>
        <a class="btn btn-ghost" href="event.html" style="margin-left:.5rem">Agenda and Materials</a>
      </div>
    </article>
  </div>
  {row('recent','Latest Meeting Recordings','Every public meeting, searchable by body and date.',[
    vcard('Council','council.jpg','Council Meeting','October 12, 2026','1:42:10'),
    vcard('LEPC','phoenix.jpg','Tampa Bay Local Emergency Planning Committee','November 18, 2026','1:05:33'),
    vcard('Work Group','standing-water.jpg','Resilient Infrastructure and Stormwater Work Group','November 18, 2026','58:20'),
    vcard('ABCM','tarpon.jpg','Agency on Bay and Coastal Management','November 12, 2026','2:10:45'),
    vcard('Committee','river.jpg','Stormwater Education and Training Committee','October 27, 2026','49:12'),
    vcard('Coalition','summit.jpg','Regional Resiliency Coalition Quarterly Meeting','October 15, 2026','1:31:04')])}


  {row('films','Project Films and Explainers','Short videos about the Council\u2019s work.',[
    vcard('Film','phoenix.jpg','Project Phoenix 2.0: The Simulation','12-minute visualization of the modeled storm','12:08','film'),
    vcard('Film','clearwater.jpg','Visualizing Downtown Clearwater','3D flythrough','6:48','film'),
    vcard('Explainer','oaks.jpg','What the Tree Canopy Study Found','Four minutes with the lead planner','4:12','film'),
    vcard('Film','seagrass.jpg','The Coastal Master Plan, Explained','Why the region needs one shoreline strategy','5:30','film')])}

  {row('summitv','Summit Sessions','Recordings from the Regional Resiliency Leadership Summit.',[
    vcard('2026 Summit','summit.jpg','Opening Plenary','March 2026','54:30','hub'),
    vcard('2026 Summit','flooding.jpg','After the Storms: Lessons From 2024','Panel','1:02:15','hub'),
    vcard('2026 Summit','datacenter.jpg','Paying for Resilience','Panel','58:40','hub'),
    vcard('2025 Summit','summit-collage.jpg','Keynote: The Next Fifty Years of the Bay','March 2025','49:05','hub')])}
  <section class="row" aria-labelledby="bodies-h">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="bodies-h">Browse Recordings by Body</h2></div></div>
      <ul class="bodies">
        <li><a href="#"><span>Tampa Bay Regional Planning Council<small>Second Monday, every other month</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Agency on Bay and Coastal Management<small>Monthly, second Thursday</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Local Emergency Planning Committee<small>Quarterly</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Regional Resiliency Coalition<small>Quarterly, plus work groups</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Stormwater Education and Training Committee<small>Quarterly</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Executive Budget Committee<small>As scheduled</small></span>{SVG_ARROW}</a></li>
      </ul>
    </div>
  </section>


  <section class="req">
    <div class="wrap">
      <p>Recordings from before 2024 are available on request under Florida's public records law.</p>
      <a class="btn btn-sun" href="public-records.html">Request a Record</a>
    </div>
  </section>
"""
(OUT/'videos.html').write_text(page('Videos and Recordings | Resources | TBRPC Concept B','Concept B, Videos and Recordings under Resources: meeting recordings, project films, and summit sessions. Durations are placeholders.',VID_CSS,VIDEOS+RIC_SCRIPT,'tools',[(t,h,t=='Videos') for t,h,_ in TOOLS_SUB]))
print('built videos')


# ============================================================ RECENTLY PUBLISHED
RECENT_CSS = PAGE_HEAD_CSS + r"""
  .ifilters{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0 0 1.5rem;padding:0}
  .tagnote{margin:-.5rem 0 1.5rem;font-weight:600;color:var(--night)}
  .ifilters button{min-height:40px;padding:.3rem 1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .9rem var(--sans);cursor:pointer}
  .ifilters button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .feed{list-style:none;margin:0;padding:0;max-width:960px}
  .feed li{display:grid;grid-template-columns:120px 150px 1fr;gap:1.5rem;align-items:center;padding-top:1rem;padding-bottom:1rem;border-bottom:1px solid var(--line);position:relative}
  .feed li[hidden]{display:none}
  .feed time{font-size:.92rem;color:var(--ink-2)}
  .feed img{border-radius:6px;aspect-ratio:16/10;object-fit:cover;width:100%}
  .feed .kind{color:var(--teal)}
  .feed h3{font-size:1.08rem;margin-top:.2rem}
  .feed h3 a{color:var(--ink);text-decoration:none}
  .feed h3 a::after{content:"";position:absolute;inset:0}
  .feed li:hover h3 a{text-decoration:underline}
  .feed .meta{font-size:.88rem;color:var(--ink-2);margin-top:.25rem;display:block}
  .day{font-size:1.1rem;font-weight:800;color:var(--night);margin:2rem 0 .25rem;padding-bottom:.4rem;border-bottom:2px solid var(--night);max-width:960px}
  @media (max-width:640px){.feed li{grid-template-columns:100px 1fr}.feed time{grid-column:2}}
"""
import datetime as _dt2
def _feed():
    out=''; cur=None
    for d,k,t,m,h,img in sorted(RECENT_ITEMS, key=lambda x: x[0], reverse=True):
        dt=_dt2.date.fromisoformat(d)
        if d!=cur:
            if cur: out+='</ul>'
            out+=f'<h2 class="day">{dt.strftime("%A, %B %d, %Y").replace(" 0"," ")}</h2><ul class="feed">'; cur=d
        out+=f'<li data-kind="{k}" data-tags="{" ".join(post_tags(t))}"><time datetime="{d}">{dt.strftime("%b %d").replace(" 0"," ")}</time><img src="img/{img}" alt="" width="700" height="438" loading="lazy"><div><span class="kind">{k}</span><h3><a href="{h}">{t}</a></h3>{f"<span class=\"meta\">{m}</span>" if m else ""}</div></li>'
    return out+'</ul>'
KINDS=sorted(set(k for _,k,*_ in RECENT_ITEMS))
RECENT = f"""
  {page_head('Recently Published','Everything the Council has posted, newest first: news, recordings, reports, projects, meeting materials, maps, and newsletters.',("News and Events","news.html"),("Recently Published",None))}
  <div class="wrap"><ul class="ifilters" aria-label="Filter by type"><li><button type="button" aria-pressed="true" data-k="all">All</button></li>{''.join(f'<li><button type="button" aria-pressed="false" data-k="{k}">{k}</button></li>' for k in KINDS)}</ul>{_feed()}
  <p style="margin:2rem 0 0"><a class="btn btn-outline" href="#">Load Older Updates</a> <a class="btn btn-outline" href="subscribe.html" style="margin-left:.5rem">Subscribe by Email</a> <a href="#" style="margin-left:1rem">RSS feed</a></p></div>
  <script>(function(){{const tag=new URLSearchParams(location.search).get('tag'); if(!tag) return; const names={{about:'About',council:'Governance',committees:'Committee',services:'Services',resiliency:'Resiliency Planning',emergency:'Emergency Management',environment:'Environmental Planning',economy:'Economic Development',data:'Data & Technology',resources:'Resources',ric:'Information Center',news:'News and Events'}};
  document.querySelectorAll('[data-tags]').forEach(li=>{{ if(!li.dataset.tags.split(' ').includes(tag)) li.hidden=true; }});
  document.querySelectorAll('.feed').forEach(f=>{{ if(![...f.querySelectorAll('li')].some(l=>!l.hidden)){{ const h=f.previousElementSibling; if(h&&/^H[23]$/.test(h.tagName)) h.hidden=true; f.hidden=true; }} }});
  const box=document.querySelector('.ifilters'); if(box){{ const p=document.createElement('p'); p.className='tagnote'; p.innerHTML='Showing '+(names[tag]||'tagged')+' updates · <a href="recent.html">Show all updates</a>'; box.after(p); }} }})();</script>
  <script>(function(){{const bs=[...document.querySelectorAll('.ifilters button')];bs.forEach(b=>b.addEventListener('click',()=>{{bs.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));const k=b.dataset.k;document.querySelectorAll('.feed li').forEach(li=>li.hidden=!(k==='all'||li.dataset.kind===k));document.querySelectorAll('.day').forEach(h=>{{h.hidden=![...h.nextElementSibling.children].some(li=>!li.hidden);}});}}));}})();</script>
"""
(OUT/'recent.html').write_text(page('Recently Published | TBRPC Concept B','Concept B, Recently Published: one chronological feed across all content types, modeled on nasa.gov/news/recently-published. Entries are illustrative.',RECENT_CSS,RECENT,'news',[(t,h,t=='Recently Published') for t,h,_ in NEWS_SUB]))
print('built recent')


# ============================================================ RESEARCHED CONTENT PAGES
CONTENT_CSS = GEN_CSS + r"""
  .cp-grid{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:4rem;align-items:start;padding-top:3rem;padding-bottom:4rem}
  .cp-main h2{font-size:clamp(1.4rem,2vw,1.75rem);color:var(--night);margin:2.25rem 0 .75rem}
  .cp-main section:first-child h2{margin-top:0}
  .cp-main p{max-width:68ch}
  .cp-main ul.b{padding-left:1.2rem;max-width:68ch}
  .cp-main ul.b li{margin:.3rem 0;line-height:1.5}
  .res-groups{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.25rem;margin-top:.5rem}
  .res-group{background:var(--mist);border-radius:8px;padding:1.2rem 1.3rem}
  .res-group h2{font-size:1.15rem!important;margin:0 0 .5rem!important;font-family:var(--sans);font-weight:800}
  .res-group p{font-size:.95rem;line-height:1.45;color:var(--ink-2);margin:0 0 .5rem}
  .res-group ul{list-style:none;margin:0;padding:0}
  .res-group li{border-top:1px solid var(--line)}
  .res-group li a{display:flex;justify-content:space-between;gap:.75rem;align-items:center;padding:.55rem 0;color:var(--ink);font-weight:600;text-decoration:none;line-height:1.35}
  .res-group li a:hover{color:var(--teal);text-decoration:underline}
  .res-group svg{width:14px;height:14px;flex:none;color:var(--teal)}
  .cp-links{list-style:none;margin:.75rem 0 0;padding:0;max-width:68ch}
  .cp-links li{border-top:1px solid var(--line)}
  .cp-links li:last-child{border-bottom:1px solid var(--line)}
  .cp-links a{display:flex;justify-content:space-between;gap:.75rem;align-items:center;padding:.6rem 0;font-weight:600;text-decoration:none;color:var(--ink)}
  .cp-links a:hover{color:var(--teal);text-decoration:underline}
  .cp-links svg{width:14px;height:14px;flex:none;color:var(--teal)}
  .cp-links li>span{display:block;padding:.6rem 0;color:var(--ink)}
  .cp-aside{position:sticky;top:100px}
  @media (max-width:980px){.cp-grid{grid-template-columns:1fr;gap:2rem}.cp-aside{position:static}}
  @media (max-width:700px){.res-groups{grid-template-columns:1fr}}
"""
def _linklist(links, cls):
    if not links: return ''
    lis = ''.join(f'<li><a href="{l["href"]}">{l["text"]}{SVG_ARROW}</a></li>' for l in links)
    return f'<ul class="{cls}">{lis}</ul>'
DOC_CONTENT = {'civil-rights', 'budget'}
def render_content(d, hero, crumb_parts, current='', subnav=None, note='', hub=False):
    lang = d.get('lang', 'en')
    secs = d['sections']
    if hub:
        intro = [x for x in secs if not x.get('links')]
        groups = [x for x in secs if x.get('links')]
        main = ''.join(f'<section><h2>{x["heading"]}</h2>{para(*x["paragraphs"])}{"<ul class=b>" + "".join(f"<li>{b}</li>" for b in x["bullets"]) + "</ul>" if x["bullets"] else ""}</section>' for x in intro)
        main += '<div class="res-groups">' + ''.join(f'<section class="res-group"><h2>{x["heading"]}</h2>{para(*x["paragraphs"])}{_linklist(x["links"], "")}</section>' for x in groups) + '</div>'
    else:
        main = ''.join(f'<section><h2>{x["heading"]}</h2>{para(*x["paragraphs"])}{"<ul class=b>" + "".join(f"<li>{b}</li>" for b in x["bullets"]) + "</ul>" if x["bullets"] else ""}{_linklist(x["links"], "cp-links")}</section>' for x in secs)
    a = d['aside']
    aside = f'<aside class="side-box cp-aside"><h2>{a["heading"]}</h2><p>{a["text"]}</p>{_linklist(a["links"], "cp-links")}</aside>'
    if d['slug'] in DOC_CONTENT:
        dsecs = [(_doc_slug(x['heading']), x['heading'], para(*x['paragraphs']) + ('<ul class=b>' + ''.join(f'<li>{b}</li>' for b in x['bullets']) + '</ul>' if x['bullets'] else '') + (doc_links([(l['text'], l['href'], '') for l in x['links']]) if x.get('links') else '')) for x in secs]
        dside = f'<h2>{a["heading"]}</h2><p>{a["text"]}</p>' + (('<ul>' + ''.join(f'<li><a href="{l["href"]}">{l["text"]}</a></li>' for l in a['links']) + '</ul>') if a.get('links') else '')
    body = f"""
  <div lang="{lang}">
  <section class="page-hero" aria-labelledby="cp-h" style="min-height:min(46vh,420px)"><img src="img/{hero}" alt="" width="900" height="594"><div class="wrap">{crumbs(*crumb_parts)}<h1 id="cp-h">{d['title']}</h1><p>{d['lede']}</p></div></section>
  {doc_layout(dsecs, dside) if d['slug'] in DOC_CONTENT else f'<div class="wrap cp-grid"><div class="cp-main">{main}</div>{aside}</div>'}
  </div>
"""
    (OUT/f"{d['slug']}.html").write_text(page(f"{d['title']} | TBRPC Concept B", note or f"Concept B, {d['title']}. Content researched from tbrpc.org and official sources; items needing staff review are listed in the build notes.", CONTENT_CSS, body, current, subnav))
_PAGEFILE = pathlib.Path(__file__).resolve().parents[2]/'content'/'pages.json'
CONTENT_PAGES = _json.loads(_PAGEFILE.read_text()) if _PAGEFILE.exists() else {}
CONTENT_SETUP = {
 'civil-rights': dict(hero='council.jpg', crumbs=(("Home","index.html"),("Governance","governance.html"),("Non-Discrimination and Civil Rights",None)), current='', subnav=gov_sub('Civil Rights'), hub=False),
 'budget': dict(hero='council.jpg', crumbs=(("Home","index.html"),("Governance","governance.html"),("Budget and Financial Reports",None)), current='', subnav=gov_sub('Budget'), hub=False),
 'hub-recovery': dict(hero='pines.jpg', crumbs=(("Home","index.html"),("Regional Information Center","information-center.html"),("Disaster Recovery Hub",None)), current='ric', subnav='ric', hub=True),
 'hub-redtide': dict(hero='tarpon.jpg', crumbs=(("Home","index.html"),("Regional Information Center","information-center.html"),("Red Tide Resource Hub",None)), current='ric', subnav='ric', hub=True),
 'hub-reach': dict(hero='mangrove.jpg', crumbs=(("Home","index.html"),("Regional Information Center","information-center.html"),("Resilient Shorelines Resource Hub",None)), current='ric', subnav='ric', hub=True),
 'hub-datacenter': dict(hero='datacenter.jpg', crumbs=(("Home","index.html"),("Regional Information Center","information-center.html"),("Data Center Resource Hub",None)), current='ric', subnav='ric', hub=True),
}
_HOLD = {'civil-rights':('Non-Discrimination and Civil Rights','en','The Council’s non-discrimination policy and how to file a complaint.'),
 'budget':('Budget and Financial Reports','en','The annual budget, audits, and financial reports.'),'hub-recovery':('Disaster Recovery Hub','en','Grants, guidance, and contacts after a disaster.'),
 'hub-redtide':('Red Tide Resource Hub','en','Conditions, science, and what to do.'),'hub-reach':('Resilient Shorelines Resource Hub','en','Living shoreline guidance and the Model Shoreline Ordinance.'),
 'hub-datacenter':('Data Center Resource Hub','en','Guidance for local governments weighing data center proposals.')}
for slug, cfg in CONTENT_SETUP.items():
    d = CONTENT_PAGES.get(slug)
    if not d:
        t, lg, lede = _HOLD[slug]
        d = dict(slug=slug, lang=lg, title=t, lede=lede, sections=[dict(heading='Content in Progress' if lg=='en' else 'Contenido en preparación', paragraphs=['This page is being written from the Council’s current website and official sources.' if lg=='en' else 'Esta página se está preparando a partir del sitio web actual del Consejo.'], bullets=[], links=[])], aside=dict(heading='Contact' if lg=='en' else 'Contacto', text='727-570-5151', links=[]))
    sn = ric_sub('') if cfg['subnav'] == 'ric' else cfg['subnav']
    render_content(d, cfg['hero'], cfg['crumbs'], cfg['current'], sn, hub=cfg['hub'])
print('built content pages:', ', '.join(k for k in CONTENT_SETUP if k in CONTENT_PAGES) or 'none yet')

# ============================================================ PROJECT PAGES (researched)
PROG_KEY_BY_NAME = {d['title']: k for k, d in PROGRAMS.items()}
def _proj_img(title, prog):
    for row in PROJECTS_DATA:
        if row[5].replace('’', "'") == title: return row[0]
    for row in PROGRAMS[prog]['projects']:
        if row[2].replace('’', "'") == title and row[0].endswith('.jpg'): return row[0]
    return PROGRAMS[prog]['hero']
PROJ_PAGE_CSS = CONTENT_CSS + r"""
  .pmeta{display:grid;grid-template-columns:auto 1fr;align-items:baseline;gap:.45rem 1rem;margin:0 0 1rem;font-size:.95rem}
  .pmeta dt{color:var(--ink-2)}.pmeta dd{margin:0;color:var(--night);font-weight:600}
  .pmeta{gap:.8rem 1rem;line-height:1.35}
  .pmeta .pg{display:block}.pmeta .pg+.pg{margin-top:.15rem}
  .cards3 .kind .also{font-weight:600;color:var(--ink-2);text-transform:none;letter-spacing:0}
  .cp-main .cvid{margin:1.5rem 0}
  .cvid-f{position:relative;aspect-ratio:16/9;border-radius:10px;overflow:hidden;background:#0e2229}
  .cvid-f iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
  .cp-main .cvid figcaption{font-size:.9rem;color:var(--ink-2);margin-top:.5rem}
  .cp-aside h2.pj-h{display:inline-block;font-size:1.45rem!important;line-height:1.1!important;color:var(--teal);margin:0 0 1.25rem!important;padding-bottom:4px;border-bottom:3px solid #E59642}
  .status{display:inline;font-size:inherit;font-weight:600;padding:0;border-radius:0;background:none;color:var(--night)}
  .status::before{content:"";display:inline-block;width:.55em;height:.55em;border-radius:50%;background:var(--teal);margin-right:.45em;vertical-align:.08em}
  .status.s-progress::before,.status.s-ongoing::before,.status.s-upcoming::before{background:#E3A538}
  .cp-aside .side-box+.side-box{margin-top:1.25rem}
  .pj-why p{margin:0 0 .75rem;font-size:.95rem;line-height:1.55;color:var(--ink)}
  .pj-why .pj-mb{font-weight:600;font-size:.92rem}
  .cp-aside .pj-req{display:flex!important;align-items:center;justify-content:center;text-align:center;min-height:48px;padding:0 1.25rem!important;line-height:1.2!important;margin-top:1.25rem;background:#E3A538;color:#0E2229;border:0}
  .cp-aside .pj-req:hover{background:#EDB650;color:#0E2229}
"""
# "For Members" box on project pages: a project can set its own "why"; otherwise its first program's text is used
PROJ_WHY = {
  'resiliency': 'Member governments can use this work in their own comprehensive plans, vulnerability assessments, and grant applications. Council staff can help adapt the methods and data for your community.',
  'emergency': 'Member governments can build on these plans, guides, and exercises in their own emergency programs. Council staff can help tailor the work to your agency.',
  'environment': 'Member governments can use these findings to guide local decisions on water quality, habitat, and stormwater. Council staff can help apply the data to your community.',
  'economy': 'Member governments can use this analysis to support local economic development and funding requests. Council staff can run similar studies for your community.',
  'data': 'Member governments can get maps, 3D models, and visualization tools like these for their own projects. Council staff can scope similar work for your community.',
}
_STOP = set('the a an of and for to in on at by with read view open download watch visit see our its this full final report study plan page website site'.split())
def _toks(t): return {w for w in re.findall(r"[a-z0-9]+", t.lower().replace('&amp;', ' ')) if w not in _STOP}
def proj_deliverables(d, skip):
    """One list: each deliverable linked to its matching link when there is one, then the project's other links, then its files folder."""
    links = [l for l in d['links'] if not skip(l)]
    used, rows = set(), []
    for t in d['deliverables']:
        best, bs = None, 0
        for i, l in enumerate(links):
            if i in used: continue
            lt, dt = _toks(l['text']), _toks(t)
            if not lt or not dt: continue
            sc = len(lt & dt) / min(len(lt), len(dt))
            if sc > bs: best, bs = i, sc
        if best is not None and bs >= .6:
            used.add(best); rows.append((t, links[best]['href']))
        else:
            rows.append((t, None))
    # A generic link ("Read the Study", "Final Report") goes on the first unlinked deliverable that is the main document
    for i, l in enumerate(links):
        if i in used or _toks(l['text']) - {'executive', 'summary'}: continue
        for k, (t, h) in enumerate(rows):
            if not h and re.search(r'\b(report|study|plan|strategy|analysis)\b', t, re.I):
                rows[k] = (t, l['href']); used.add(i); break
    # Any generic link left over repeats a document that is already linked, so it is dropped
    rows += [(l['text'], l['href']) for i, l in enumerate(links) if i not in used and _toks(l['text']) - {'executive', 'summary'}]
    if d.get('folder'): rows.append(('All Project Files', d['folder']))
    return ''.join(f'<li><a href="{h}">{t}{SVG_ARROW}</a></li>' if h else f'<li><span>{t}</span></li>' for t, h in rows)
n_proj = 0
for slug, d in PROJECTS_RES.items():
    if slug == 'project-phoenix': continue
    prog = d['program']; P = PROGRAMS[prog]; title = d['title']
    img = _proj_img(title, prog)
    deliv = ''.join(f'<li>{x}</li>' for x in d['deliverables'])
    # Partner, program, and request links already live in Project Details, so the Links list skips them
    plink = {l['text']: l['href'] for l in d['links']}
    def _dup(l):
        h = l['href']
        return l['text'] in d['partners'] or h.startswith('program-') or h in ('request-assistance.html', 'services.html') or l['text'] in ('Request Technical Assistance', P['title'])
    partners = ', '.join(f'<a href="{plink[x]}">{x}</a>' if x in plink else x for x in d['partners'])
    # YouTube links play on the page instead of sitting in the Links list
    _yt = lambda h: (re.search(r'(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})', h) or [None, None])[1]
    vids = ''.join(f'<figure class="cvid"><div class="cvid-f"><iframe src="https://www.youtube-nocookie.com/embed/{_yt(l["href"])}?rel=0" title="{l["text"].replace("Watch the ", "")}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div></figure>' for l in d['links'] if _yt(l['href']))
    deliv_rows = proj_deliverables(d, lambda l: _dup(l) or _yt(l['href']))
    progs = d.get('programs') or [prog]
    # Related: projects sharing the most programs first, then a shared county, then the newest
    def _score(x):
        xp = x.get('programs') or [x['program']]
        return (len(set(xp) & set(progs)), x['program'] == prog, len(set(x['counties']) & set(d['counties'])), x['year'])
    rel = sorted((x for x in PROJECTS_RES.values() if x['slug'] != slug and set(x.get('programs') or [x['program']]) & set(progs)), key=_score, reverse=True)[:3]
    def _kind(x):
        xp = x.get('programs') or [x['program']]
        return x['kind'] if len(progs) == 1 else x['kind'] + ' <span class="also">· ' + PROGRAMS[next((q for q in xp if q in progs), xp[0])]['title'] + '</span>'
    rel_html = ''.join(card3(_proj_img(x['title'], x['program']), _kind(x), x['title'], x['summary'], x['year'], PROJECT_HREF.get(x['title'].replace('’', "'"), 'projects.html')) for x in rel)
    rel_head = f"More {P['title']} Projects" if len(progs) == 1 else 'Related Projects'
    prog_row = '<dt>Program' + ('s' if len(progs) > 1 else '') + '</dt><dd>' + ''.join('<span class="pg"><a href="program-%s.html">%s</a></span>' % (q, PROGRAMS[q]['title']) for q in progs) + '</dd>'
    why = d.get('why') or PROJ_WHY[prog]
    st = d['status']; stc = 's-' + st.split()[-1].lower()
    body = f"""
  <section class="page-hero" aria-labelledby="pj-h" style="min-height:min(46vh,420px)"><img src="img/{img}" alt="" width="900" height="594"><div class="wrap">{crumbs(("Home","index.html"),("Projects","projects.html"),(title,None))}<h1 id="pj-h">{title}</h1><p>{d['summary']}</p></div></section>
  <div class="wrap cp-grid"><div class="cp-main">
    <section><h2>Overview</h2>{para(*d['paragraphs'][:1])}{vids}{para(*d['paragraphs'][1:]) if len(d['paragraphs'])>1 else ''}</section>
    {f'<section><h2>Deliverables &amp; Resources</h2><ul class="cp-links">{deliv_rows}</ul></section>' if deliv_rows else ''}
  </div>
  <aside class="cp-aside"><div class="side-box"><h2 class="pj-h">Project Details</h2>
    <dl class="pmeta"><dt>Status</dt><dd><span class="status {stc}">{st}</span></dd>{prog_row}<dt>Type</dt><dd>{d['kind']}</dd><dt>Timeframe</dt><dd>{d['year']}{' to Present' if st in ('In Progress', 'Ongoing') else ''}</dd>{f"<dt>Area</dt><dd>{', '.join(d['counties'])}</dd>" if d['counties'] else ''}{f"<dt>Partners</dt><dd>{partners}</dd>" if d['partners'] else ''}</dl>
  </div>
  <div class="side-box pj-why"><h2 class="pj-h">For Members</h2><p>{why}</p><a class="pj-mb" href="services.html">Member Services</a>
    <a class="btn pj-req" href="request-assistance.html">Request Similar Work</a></div>
  </aside></div>
  {f'<section class="band" style="padding-top:0" aria-labelledby="rel-h"><div class="wrap"><div class="sec-head"><h2 id="rel-h">{rel_head}</h2><a href="projects.html">All Projects</a></div><ul class="cards3">{rel_html}</ul></div></section>' if rel_html else ''}
"""
    (OUT/f'project-{slug}.html').write_text(page(f"{title} | Projects | TBRPC Concept B", f"Concept B, project page researched from tbrpc.org and fact-checked; open questions for staff are listed in the build notes.", PROJ_PAGE_CSS, body, '', PROJ_SUB))
    n_proj += 1
print(f'built {n_proj} project pages')

# ============================================================ ABCM STRATEGIC PLAN (draft mock-up for ABCM review)
ABCM_SP_CSS = GEN_CSS + r"""
  .sp-page .page-hero h1,.sp-page .page-hero p{max-width:none}
  .sp-page .wrap{max-width:1140px;width:calc(100% - 2*clamp(20px,5vw,72px));padding-left:0;padding-right:0;margin-left:auto;margin-right:auto;box-sizing:border-box}
  .sp-draft{background:#FFF6E8;border-bottom:1px solid #F1D3A8;color:#5A3B12;font-size:.92rem}
  .sp-draft .wrap{padding-top:.7rem;padding-bottom:.7rem}
  .sp-plan{display:grid;grid-template-columns:minmax(0,230px) minmax(0,1fr);gap:clamp(1.5rem,4vw,3rem);align-items:center;padding-top:3rem;padding-bottom:1rem}
  .sp-cover{aspect-ratio:8.5/11;border-radius:6px;background:linear-gradient(160deg,var(--night) 0%,#1B5468 62%,#2C7C8C 100%);color:#fff;padding:1.3rem 1.2rem;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 14px 34px rgba(14,34,41,.28);position:relative;overflow:hidden}
  .sp-cover::after{content:"";position:absolute;left:-20%;right:-20%;bottom:-18%;height:46%;background:radial-gradient(ellipse at 50% 0%,rgba(255,255,255,.18),transparent 65%),repeating-linear-gradient(170deg,rgba(255,255,255,.12) 0 2px,transparent 2px 14px)}
  .sp-cover small{font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;opacity:.85;font-weight:700}
  .sp-cover b{font-family:var(--serif,Merriweather,Georgia,serif);font-size:1.45rem;line-height:1.15}
  .sp-cover span{font-size:.8rem;opacity:.9;position:relative;z-index:1}
  .sp-plan h2{margin:0 0 .6rem;color:var(--night);font-size:clamp(1.5rem,2.6vw,2rem)}
  .sp-plan p{font-size:1.1rem;line-height:1.65;margin:0 0 1.25rem}
  .sp-btns{display:flex;gap:.75rem;flex-wrap:wrap}
  .sp-sec{padding-top:3rem;padding-bottom:1rem}
  .sp-sec>.wrap>h2,.sp-h{color:var(--night);font-size:clamp(1.5rem,2.6vw,2rem);margin:0 0 .4rem}
  .sp-sub{color:var(--ink-2);margin:0 0 1.5rem}
  .sp-themes{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.5rem;align-items:start}
  .sp-theme{border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff}
  .sp-theme img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
  .sp-theme .tb{padding:1.1rem 1.2rem 1.2rem}
  .sp-theme .kind{display:block;font-size:.75rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--teal);margin-bottom:.3rem}
  .sp-theme h3{margin:0 0 .45rem;font-size:1.3rem;color:var(--night)}
  .sp-theme p{margin:0 0 .9rem;color:var(--ink-2);font-size:.97rem;line-height:1.55}
  .sp-acc{border-top:1px solid var(--line)}
  .sp-acc summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:.75rem;padding:.75rem 0;font-weight:700;color:var(--night)}
  .sp-acc summary::-webkit-details-marker{display:none}
  .sp-acc summary::after{content:"";width:9px;height:9px;border-right:2px solid var(--teal);border-bottom:2px solid var(--teal);transform:rotate(45deg) translate(-2px,-2px);transition:transform .2s;flex:none}
  .sp-acc[open] summary::after{transform:rotate(225deg) translate(-2px,-2px)}
  .sp-acc ul{list-style:none;margin:0 0 .9rem;padding:0}
  .sp-acc li{padding:.3rem 0;font-size:.95rem;line-height:1.45}
  .sp-acc li a{font-weight:600}
  .sp-acc .tbd{color:var(--ink-2);font-style:italic}
  .sp-theme .more{display:inline-flex;align-items:center;gap:.4rem;font-weight:700;margin-top:.4rem}
  .sp-theme .more svg{width:14px;height:14px}
  .sp-stats{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1rem}
  .sp-stats li{background:var(--mist);border-radius:10px;padding:1.1rem 1.15rem}
  .sp-stats b{display:block;font-family:var(--serif,Merriweather,Georgia,serif);font-size:clamp(1.6rem,3vw,2.1rem);color:var(--night);line-height:1.1;margin-bottom:.35rem}
  .sp-stats span{display:block;font-size:.93rem;line-height:1.45}
  .sp-stats small{display:block;margin-top:.45rem;font-size:.78rem;color:var(--ink-2)}
  .sp-gfx{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.25rem}
  .sp-gfx li{border:2px dashed #B9CCD1;border-radius:10px;aspect-ratio:4/3;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:1.25rem;color:var(--ink-2);background:#FAFCFC}
  .sp-gfx svg{width:42px;height:42px;color:var(--teal);margin-bottom:.75rem}
  .sp-gfx b{color:var(--night);font-size:1.02rem;margin-bottom:.3rem}
  .sp-gfx span{font-size:.88rem;line-height:1.45}
  .sp-tools{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:1rem;margin:0 0 1rem}
  .sp-tools label{display:block;font-weight:700;font-size:.9rem;color:var(--night);margin-bottom:.35rem}
  .sp-tools input,.sp-tools select{width:100%;height:46px;border:1.5px solid var(--line);border-radius:8px;padding:0 .9rem;font:inherit;font-size:1rem;background:#fff;color:var(--ink)}
  .sp-search input{padding-left:2.5rem;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2318596B' stroke-width='2'%3E%3Ccircle cx='10.5' cy='10.5' r='6.5'/%3E%3Cpath d='M15.5 15.5L21 21'/%3E%3C/svg%3E") no-repeat .85rem center/18px}
  .sp-tools input:focus,.sp-tools select:focus{outline:3px solid rgba(24,89,107,.25);border-color:var(--teal)}
  .sp-res li[hidden],.sp-group[hidden],.sp-none[hidden]{display:none!important}
  .sp-count{margin:0 0 1.25rem;color:var(--ink-2);font-size:.95rem}
  .sp-none{padding:1.25rem;border-radius:8px;background:var(--mist)}
  .sp-clear{font:inherit;font-weight:700;color:var(--teal);background:none;border:0;text-decoration:underline;cursor:pointer;padding:0}
  .sp-gx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:1.25rem;align-items:start}
  .sp-gx a{display:block;text-decoration:none;color:var(--night);font-weight:700;font-size:.92rem}
  .sp-gx img{display:block;width:100%;height:auto;border-radius:8px;border:1px solid var(--line);box-shadow:0 4px 14px rgba(14,34,41,.08);transition:transform .2s,box-shadow .2s}
  .sp-gx a:hover img{transform:translateY(-2px);box-shadow:0 10px 24px rgba(14,34,41,.16)}
  .sp-gx a span{display:block;margin-top:.5rem}
  .sp-soc{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:1.25rem}
  .sp-gx-foot{display:flex;align-items:center;gap:1rem 1.25rem;flex-wrap:wrap;margin-top:1.5rem}
  .sp-gx-foot span{color:var(--ink-2);font-size:.95rem}
  @media (max-width:800px){.sp-gx{grid-template-columns:1fr}.sp-flyer{max-width:420px}}
  @media (max-width:460px){.sp-soc{grid-template-columns:1fr}}
  .sp-filter{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 1rem}
  .sp-filter button{font:inherit;font-size:.92rem;font-weight:600;padding:.45rem 1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--night);cursor:pointer}
  .sp-filter button[aria-pressed=true]{background:var(--night);border-color:var(--night);color:#fff}
  .sp-group{margin:0 0 2.25rem}
  .sp-group h3{font-size:1.2rem;color:var(--night);margin:0 0 .3rem}
  .sp-group>p{margin:0 0 .75rem;color:var(--ink-2);font-size:.95rem}
  .sp-res{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
  .sp-res li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:.4rem 1.5rem;padding:1rem 0;border-bottom:1px solid var(--line)}
  .sp-res a.t{font-weight:700;font-size:1.03rem;line-height:1.35}
  .sp-res .src{display:block;font-size:.85rem;color:var(--ink-2);margin-top:.2rem}
  .sp-res p{margin:.4rem 0 0;font-size:.95rem;line-height:1.55}
  .sp-res ul.pts{margin:.5rem 0 0 1.1rem;padding:0;font-size:.93rem;line-height:1.5;list-style:disc}
  .sp-res ul.pts li{display:list-item;padding:.1rem 0;border:0}
  .sp-tags{display:flex;gap:.35rem;flex-wrap:wrap;align-content:flex-start;justify-content:flex-end}
  .sp-tags span{font-size:.75rem;font-weight:700;padding:.2rem .55rem;border-radius:4px;background:var(--mist);color:var(--teal);white-space:nowrap}
  .sp-tags span.es{background:#FFF1DE;color:#7A4A0C}
  .sp-ask{background:var(--night);color:#fff;border-radius:12px;padding:clamp(1.5rem,3vw,2.25rem);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:1.5rem;align-items:center;margin:2rem 0 4rem}
  .sp-ask h2{color:#fff;margin:0 0 .5rem;font-size:clamp(1.35rem,2.4vw,1.7rem)}
  .sp-ask ul{margin:.5rem 0 0 1.1rem;padding:0;line-height:1.6}
  .sp-ask .btn{background:var(--sun);color:var(--night);border-color:var(--sun)}
  .sp-faq{columns:2;column-gap:2rem}
  .sp-faq details{break-inside:avoid;border-bottom:1px solid var(--line);padding:.2rem 0}
  .sp-faq summary{cursor:pointer;font-weight:700;color:var(--night);padding:.65rem 0;line-height:1.4}
  .sp-faq details p{margin:0 0 .9rem;font-size:.96rem;line-height:1.6;color:var(--ink)}
  .sp-ag{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1rem}
  .sp-ag a{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.7rem;text-align:center;min-height:170px;padding:1.1rem;border:1px solid var(--line);border-radius:10px;font-weight:700;font-size:.9rem;color:var(--night);text-decoration:none;line-height:1.35;background:#fff}
  .sp-ag img{max-width:78%;max-height:84px;width:auto;height:auto;object-fit:contain}
  .sp-ag .mono{display:grid;place-items:center;width:72px;height:72px;border-radius:50%;background:var(--mist);color:var(--teal);font:800 .95rem/1 var(--serif,Merriweather,Georgia,serif);letter-spacing:.02em}
  .sp-ag a:hover{border-color:var(--teal);color:var(--teal)}
  @media (max-width:800px){.sp-faq{columns:1}.sp-ag{grid-template-columns:1fr 1fr}}
  @media (max-width:1000px){.sp-themes{grid-template-columns:1fr 1fr}.sp-stats{grid-template-columns:1fr 1fr}}
  @media (max-width:700px){.sp-tools{grid-template-columns:1fr}.sp-plan{grid-template-columns:1fr}.sp-cover{max-width:200px}.sp-themes,.sp-gfx{grid-template-columns:1fr}.sp-gfx li{aspect-ratio:auto;min-height:180px}.sp-res li{grid-template-columns:1fr}.sp-tags{justify-content:flex-start}.sp-ask{grid-template-columns:1fr}}
  @media (max-width:460px){.sp-stats{grid-template-columns:1fr}}
"""
def _sp_acc(label, items, open_=False):
    lis = ''.join(f'<li>{x}</li>' for x in items)
    return f'<details class="sp-acc"{" open" if open_ else ""}><summary>{label}</summary><ul>{lis}</ul></details>'
TBD = '<span class="tbd">Added as the plan is written</span>'
SP_THEMES = [
  ('river.jpg', 'Theme 1', 'Water Quality', 'Reduce nutrient and bacteria loads reaching Tampa Bay and its tributaries.',
   [('Goals', ['Goal 1: (draft wording from the strategic plan)', 'Goal 2: ' + TBD]),
    ('Educational Materials', ['<a href="#lib-septic-ed">Septic system care for homeowners</a>', TBD]),
    ('Policies', [TBD])], '#lib'),
  ('standing-water.jpg', 'Theme 2', 'Septic to Sewer', 'Help communities weigh, plan, and pay for septic-to-sewer conversion where it matters most.',
   [('Goals', ['Goal 1: (draft wording from the strategic plan)', TBD]),
    ('Educational Materials', ['<a href="#graphics">Septic to Sewer flyer and social media graphics</a>', '<a href="#lib-septic-ed">EPA SepticSmart materials</a>', '<a href="#lib-research">Homeowner perceptions research</a>']),
    ('Tools', ['<a href="#lib-tools">UF Septic to Sewer Conversion Optimizer</a>', '<a href="#lib-tools">UF Regional Vulnerability Assessment</a>']),
    ('Policies', [TBD])], '#lib'),
  ('seagrass.jpg', 'Theme 3', 'Theme to Be Named', 'Placeholder for the plan’s third theme, such as habitat, shorelines, or resilience.',
   [('Goals', [TBD]), ('Educational Materials', [TBD]), ('Policies', [TBD])], '#lib'),
]
def _sp_theme(img, k, t, d, accs, href):
    return (f'<li class="sp-theme"><img src="img/{img}" alt="" width="900" height="506" loading="lazy"><div class="tb"><span class="kind">{k}</span><h3>{t}</h3><p>{d}</p>'
            + ''.join(_sp_acc(a, it, i == 0) for i, (a, it) in enumerate(accs))
            + f'<a class="more" href="{href}">{t} Resources {SVG_ARROW}</a></div></li>')
def _sp_res(title, href, src, text='', tags=(), pts=(), es=None):
    tg = ''.join(f'<span>{x}</span>' for x in tags) + (f'<span class="es">En Español</span>' if es else '')
    extra = (f'<p>{text}</p>' if text else '') + (('<ul class="pts">' + ''.join(f'<li>{p}</li>' for p in pts) + '</ul>') if pts else '') + (f'<p><a href="{es}">Spanish edition: Sistema de tratamiento de aguas residuales en sitio, Guía del usuario</a></p>' if es else '')
    return f'<li data-type="{tags[0].lower()}" data-theme="{tags[1].lower() if len(tags)>1 else ""}"><div><a class="t" href="{href}">{title}</a><span class="src">{src}</span>{extra}</div><div class="sp-tags">{tg}</div></li>'
EPA = 'https://www.epa.gov/septic/septicsmart-education-materials'
SP_GROUPS = [
 ('lib-tools', 'Planning Tools', 'Free tools from the University of Florida for deciding where conversion helps most.', [
   _sp_res('Septic to Sewer Conversion Optimization Tool', 'https://ccs.eng.ufl.edu/what-we-do/products/septic-to-sewer-conversion-optimizer-tool/', 'UF Center for Coastal Solutions', 'Ranks neighborhoods for conversion to get the most water quality benefit for the cost. To be presented at an upcoming ABCM meeting.', ('Tool', 'Septic to Sewer')),
   _sp_res('Regional Vulnerability Assessment', 'https://ccs.eng.ufl.edu/tool-helps-measure-climate-changes-impact-on-septic-systems/', 'UF Center for Coastal Solutions', 'Maps where septic systems are likely to fail from storm surge, rising groundwater, and sea level rise.', ('Tool', 'Septic to Sewer'))]),
 ('lib-septic-ed', 'Septic Care for Homeowners', 'Materials written for homeowners, free to download, print, and share. Many are available in English and Spanish, and some can be customized with a local government’s name.', [
   _sp_res('SepticSmart Education Materials', EPA, 'U.S. Environmental Protection Agency', 'Quick tip videos, tip sheets, brochures, posters, mailers, materials for tribal communities, community case studies, and links to outside resources.', ('Education', 'Water Quality'), pts=(f'<a href="{EPA}#quicktipvideos">Quick Tip Videos</a> · <a href="{EPA}#quicktips">Quick Tips</a> · <a href="{EPA}#brochures">Brochures</a> · <a href="{EPA}#posters">Posters</a> · <a href="{EPA}#mailers">Mailers</a>', f'<a href="{EPA}#tribes">For Tribal Communities</a> · <a href="{EPA}#casestudies">Community Case Studies</a> · <a href="{EPA}#external">External Resources</a>')),
   _sp_res('Webinars About Decentralized Wastewater Treatment', 'https://www.epa.gov/septic/webinars-about-decentralized-wastewater-treatment', 'U.S. Environmental Protection Agency', 'Recorded webinars for practitioners and local staff.', ('Webinar', 'Water Quality')),
   _sp_res('Onsite Wastewater Treatment System: User Guide', 'https://www.nowra.org/Customer-Content/www/CMS/files/OWTS_Final_Septic_System_Users_Guide2.pdf', 'Rural Community Assistance Partnership and National Onsite Wastewater Recycling Association', 'A 36-page guide to how septic systems work, how to run them well, and how to prevent costly repairs and water contamination.', ('Guide', 'Water Quality'), es='https://www.nowra.org/Customer-Content/www/CMS/files/OWTS_Final_Septic_System_Users_Guide_es-US_FINAL__1_.pdf'),
   _sp_res('Maintain Your Septic System to Protect Well Water', 'https://ossf.tamu.edu/files/2023/01/SC-015-6.16-Maintain-your-Septic-system-to-protect-well-water.pdf', 'Texas A&amp;M AgriLife Extension', 'An 8-page guide to how septic problems affect nearby wells, and how design, installation, and upkeep protect well water.', ('Guide', 'Water Quality')),
   _sp_res('Septic Resources for Homeowners', 'https://www.nowra.org/resources/septic-resources-for-homeowners/', 'National Onsite Wastewater Recycling Association', 'NOWRA’s collection of homeowner materials.', ('Education', 'Water Quality')),
   _sp_res('DecentralizedWastewater.org Resource Library', 'https://documents.decentralizedwastewater.org/', 'DecentralizedWastewater.org', 'A searchable library of homeowner and practitioner materials.', ('Library', 'Water Quality'))]),
 ('lib-research', 'Research and Reports', 'Studies on costs, property values, and what motivates homeowners to connect.', [
   _sp_res('Flushing Out Homeowner Perceptions to Improve Voluntary Septic to Sewer Conversion With Social Marketing', 'https://repository.library.noaa.gov/view/noaa/71463/noaa_71463_DS1.pdf', 'NOAA Institutional Repository', 'Homeowners valued personal gains most, such as less maintenance, higher property values, health, and freed-up yard space, over the environmental benefits governments usually promote.', ('Research', 'Septic to Sewer')),
   _sp_res('Septic to Sewer: Informational Needs and Perceptions of Florida Residents', 'https://programs.ifas.ufl.edu/media/programsifasufledu/septic-systems/docs/S2S-Issue-Guide_All-FL_Digital.pdf', 'UF/IFAS', 'An illustrated issue guide summarizing a statewide survey.', ('Graphic', 'Septic to Sewer')),
   _sp_res('House Prices and Septic Tanks: Evidence From Miami-Dade County', 'https://www.researchgate.net/profile/Zhenguo-Lin-2/publication/395481586_House_prices_and_septic_tanks_Evidence_from_Miami-Dade_county/links/68c8411da14ac57c39a82e23/House-prices-and-septic-tanks-Evidence-from-Miami-Dade-county.pdf', 'Peer-reviewed article', '', ('Research', 'Septic to Sewer'), pts=('Florida has an estimated 2.7 million septic systems; Miami-Dade estimates 56% of its systems are periodically compromised.', 'Septic costs about $10,000 to $20,000 to install and $250 to $500 to service every 3 to 5 years, compared with a median sewer fee of $3,432 over five years (2023).', 'Conversion runs $7,500 to $40,000 per home. Counting sea level rise and pollution costs, septic can cost more than sewer.', 'Environmental risk lowers property values.')),
   _sp_res('Septic vs. Sewer: A Cost Comparison for Communities in Sarasota County, Florida', 'https://cpb-us-e1.wpmucdn.com/you.stonybrook.edu/dist/1/1046/files/2017/03/SepticvsSewers_WEFTEC_03-27k8ii8.pdf', 'WEFTEC, 2003', 'An early Florida cost comparison, useful for context.', ('Research', 'Septic to Sewer')),
   _sp_res('Factors in Homeowners’ Willingness to Adopt Nitrogen-Reducing Innovative/Alternative Septic Systems', 'https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2023.1069599/full', 'Frontiers in Marine Science, 2023', 'What leads homeowners to upgrade to nitrogen-reducing septic systems where sewer is not an option.', ('Research', 'Water Quality')),
   _sp_res('Why Maintain Your Septic System', 'https://www.epa.gov/septic/why-maintain-your-septic-system', 'U.S. Environmental Protection Agency', 'Tanks can last 50 years, but pumps need replacing every 10 to 20 years and drainfields can fail after 25 to 30. Replacing a failed system or drainfield costs $5,000 to $15,000.', ('Guide', 'Water Quality'))]),
 ('lib-news', 'In the News', 'Local reporting on septic and well water problems.', [
   _sp_res('‘Heads, You’re Probably OK. Tails, You Get Sick’: University Area Battles Unsafe Water From Wells, Septic Tanks', 'https://www.wtsp.com/article/news/investigations/10-investigates/tampa-university-area-wells-septic-brown-water-underbounding/67-41c1a457-878d-48e2-bfbf-80ff00949191', '10 Tampa Bay (WTSP)', 'Reports that 45% of parcels in Hernando County and 35% in Citrus County use septic.', ('News', 'Septic to Sewer'))]),
]
_gfx_svg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/></svg>'
_filters = ['All', 'Tool', 'Education', 'Guide', 'Research', 'News']
ABCM_SP_BODY = f"""
  <div class="sp-page">
  <section class="page-hero" aria-labelledby="sp-h" style="min-height:min(42vh,380px)"><img src="img/tarpon.jpg" alt="" width="900" height="594"><div class="wrap">{crumbs(("Home","index.html"),("Committees","governance.html#committees"),("ABCM","program-environment-abcm.html"),("Strategic Plan",None))}<h1 id="sp-h">ABCM Strategic Plan</h1><p>Shared goals for Tampa Bay’s water, coast, and communities, with the tools and materials to reach them.</p></div></section>
  <div class="wrap sp-plan">
    <div class="sp-cover" aria-hidden="true"><small>Agency on Bay and Coastal Management</small><b>Strategic Plan</b><span>2027 to 2031 · Draft</span></div>
    <div><h2>About the Plan</h2><p>The Agency on Bay and Coastal Management’s strategic plan sets regional goals for water quality, septic-to-sewer conversion, and the health of Tampa Bay. This page collects the plan, its goals, and the resources members can use to act on them.</p>
      <div class="sp-btns"><a class="btn btn-dark" href="#">Read the Plan</a><a class="btn btn-outline" href="program-environment-abcm.html">About ABCM</a></div></div>
  </div>
  <section class="sp-sec" aria-labelledby="th-h"><div class="wrap"><h2 id="th-h">Plan Themes</h2><p class="sp-sub">Each theme lists its goals, then educational materials and policies that support them. Sections fill in as the plan is written.</p>
    <ul class="sp-themes">{''.join(_sp_theme(*t) for t in SP_THEMES)}</ul></div></section>
  <section class="sp-sec" aria-labelledby="num-h"><div class="wrap"><h2 id="num-h">Septic to Sewer by the Numbers</h2><p class="sp-sub">Figures from the research in the resource library below.</p>
    <ul class="sp-stats">
      <li><b>2.7 million</b><span>Estimated septic systems in Florida</span><small>House Prices and Septic Tanks, Miami-Dade study</small></li>
      <li><b>42%</b><span>Share of nitrate pollution in freshwater springs from septic tanks</span><small>Southwest Florida Water Management District, via WTSP</small></li>
      <li><b>45%</b><span>Parcels in Hernando County on septic; 35% in Citrus County</span><small>WTSP 10 Investigates</small></li>
      <li><b>$7,500 to $40,000</b><span>Cost to convert one home from septic to sewer</span><small>House Prices and Septic Tanks, Miami-Dade study</small></li>
    </ul></div></section>
  <section class="sp-sec" id="graphics" aria-labelledby="gx-h"><div class="wrap"><h2 id="gx-h">Septic to Sewer Graphics</h2><p class="sp-sub">A flyer and five social media graphics on why homeowners switch from septic to sewer, made by Council staff. Free for members to share on websites, in newsletters, and on social media.</p>
    <div class="sp-gx">
      <a class="sp-flyer" href="https://tbrpc.org/document-library/?q=septic+to+sewer"><img src="img/s2s/flyer.jpg" alt="Flyer: Why switch from septic to sewer? Five benefits: long-term cost savings, increased property value, lower health risks and better water quality, greater flexibility for usage and improvements, and enhanced flood resilience." width="720" height="932" loading="lazy"><span>Flyer: Why Switch From Septic to Sewer?</span></a>
      <ul class="sp-soc"><li><a href="https://tbrpc.org/document-library/?q=septic+to+sewer"><img src="img/s2s/costs.jpg" alt="Why switch from septic to sewer? Long-term cost savings: a sewer connection eliminates septic maintenance costs such as tank pumping, enzyme treatments, and emergency repairs." width="900" height="530" loading="lazy"><span>Long-Term Cost Savings</span></a></li><li><a href="https://tbrpc.org/document-library/?q=septic+to+sewer"><img src="img/s2s/home-value.jpg" alt="Why switch from septic to sewer? Increased property value: homes on public sewer typically sell for 2% to 11% more than comparable homes on septic." width="900" height="530" loading="lazy"><span>Increased Property Value</span></a></li><li><a href="https://tbrpc.org/document-library/?q=septic+to+sewer"><img src="img/s2s/health.jpg" alt="Why switch from septic to sewer? Lower health risks and better water quality: failed or aging septic systems can cause backups and release untreated wastewater." width="900" height="530" loading="lazy"><span>Lower Health Risks</span></a></li><li><a href="https://tbrpc.org/document-library/?q=septic+to+sewer"><img src="img/s2s/resilience.jpg" alt="Why switch from septic to sewer? Enhanced flood resilience: central sewer systems keep working through heavy rain and flooding that can overwhelm septic systems." width="900" height="530" loading="lazy"><span>Enhanced Flood Resilience</span></a></li></ul>
    </div>
    <div class="sp-gx-foot"><a class="btn btn-dark" href="https://tbrpc.org/document-library/?q=septic+to+sewer">Open All Graphics</a><span>One folder with the flyer and all 5 social media graphics, ready to download.</span></div>
  </div></section>
  <section class="sp-sec" id="lib" aria-labelledby="lib-h"><div class="wrap"><h2 id="lib-h">Resource Library</h2><p class="sp-sub">One place for tools, homeowner materials, research, and news, labeled by the plan theme each supports.</p>
    <div class="sp-tools"><div class="sp-search"><label for="sp-q">Search the Library</label><input id="sp-q" type="search" placeholder="Search by title, topic, or source" autocomplete="off"></div><div class="sp-sel"><label for="sp-th">Theme</label><select id="sp-th"><option value="">All Themes</option><option value="water quality">Water Quality</option><option value="septic to sewer">Septic to Sewer</option></select></div></div>
    <div class="sp-filter" role="group" aria-label="Filter resources by type"><button type="button" data-f="all" aria-pressed="true">All</button><button type="button" data-f="tool" aria-pressed="false">Tools</button><button type="button" data-f="education" aria-pressed="false">Education</button><button type="button" data-f="guide" aria-pressed="false">Guides</button><button type="button" data-f="research" aria-pressed="false">Research</button><button type="button" data-f="news" aria-pressed="false">News</button></div>
    <p class="sp-count" aria-live="polite"></p><p class="sp-none" hidden>No resources match. <button type="button" class="sp-clear">Clear filters</button></p>
    {''.join(f'<div class="sp-group" id="{gid}"><h3>{gt}</h3><p>{gd}</p><ul class="sp-res">{"".join(items)}</ul></div>' for gid, gt, gd, items in SP_GROUPS)}
  </div></section>
  <section class="sp-sec" aria-labelledby="faq-h"><div class="wrap"><h2 id="faq-h">Frequently Asked Questions</h2><p class="sp-sub">Plain answers for homeowners, drawn from the resources on this page.</p><div class="sp-faq"><details><summary>How often does a septic tank need to be pumped?</summary><p>Most household systems should be inspected and pumped every 3 to 5 years. Service typically costs $250 to $500.</p></details><details><summary>How long does a septic system last?</summary><p>The tank can last about 50 years. Pumps usually need replacing every 10 to 20 years, and drainfields can start failing after 25 to 30 years, depending on materials.</p></details><details><summary>What does it cost to replace a failed system?</summary><p>The EPA estimates $5,000 to $15,000 to replace a failed system or drainfield.</p></details><details><summary>What does it cost to connect to sewer?</summary><p>Converting one home from septic to sewer ranges from about $7,500 to $40,000, depending on location and local programs.</p></details><details><summary>Why does septic matter for Tampa Bay?</summary><p>Failing or poorly maintained systems can send nutrients and bacteria into groundwater, springs, and the bay, contributing to algae blooms and unsafe water. Sea level rise and rising groundwater make coastal systems more likely to fail.</p></details><details><summary>What motivates homeowners to convert?</summary><p>Research for Florida found homeowners respond most to personal benefits, such as less maintenance, higher property values, health, and more usable yard space.</p></details><details><summary>Is there help paying for conversion?</summary><p><span class="tbd">Local and state funding programs will be listed here.</span></p></details><details><summary>Who do I call about my septic system?</summary><p><span class="tbd">County contacts will be listed here.</span></p></details></div></div></section>
  <section class="sp-sec" aria-labelledby="ag-h"><div class="wrap"><h2 id="ag-h">Related Agencies</h2><ul class="sp-ag"><li><a href="https://ccs.eng.ufl.edu/"><img src="https://ccs.eng.ufl.edu/wp-content/themes/ufl-main-uni-child/img/UF_Monogram_Orange.png" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()"><span>UF Center for Coastal Solutions</span></a></li><li><a href="https://programs.ifas.ufl.edu/septic-systems/"><img src="img/logos/uf-ifas.png" alt="" loading="lazy"><span>UF/IFAS</span></a></li><li><a href="https://www.epa.gov/septic"><img src="https://www.epa.gov/system/files/styles/large/private/images/2026-02/septicsmart-week-seal-2026.png?itok=LbCXp7tN" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()"><span>U.S. EPA SepticSmart</span></a></li><li><a href="https://floridadep.gov/water/onsite-sewage"><img src="img/logos/fdep.png" alt="" loading="lazy"><span>Florida Department of Environmental Protection</span></a></li><li><a href="https://www.swfwmd.state.fl.us/"><img src="https://www.swfwmd.state.fl.us/sites/default/files/medias/images/swfwmd-web-2026-transparent-bkg.gif" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()"><span>Southwest Florida Water Management District</span></a></li><li><a href="https://www.nowra.org/"><img src="https://www.nowra.org/images/logo.svg" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()"><span>National Onsite Wastewater Recycling Association</span></a></li><li><a href="https://tbep.org/"><img src="img/logos/tbep.png" alt="" loading="lazy"><span>Tampa Bay Estuary Program</span></a></li><li><a href="https://www.noaa.gov/"><img src="img/logos/noaa.png" alt="" loading="lazy"><span>NOAA</span></a></li></ul></div></section>
  <div class="wrap"><div class="sp-ask"><div><h2>Help Shape This Page</h2><p>We are asking ABCM members:</p><ul><li>Would this page be useful to you and your agency?</li><li>What resources would you want to see added?</li><li>Should resources sit under each theme, in one library, or both?</li></ul></div><a class="btn" href="contact.html">Share Feedback</a></div></div>
  <script>
  (function(){{var R=document.getElementById('lib'),q=R.querySelector('#sp-q'),th=R.querySelector('#sp-th'),bs=R.querySelectorAll('.sp-filter button'),gs=R.querySelectorAll('.sp-group'),cnt=R.querySelector('.sp-count'),none=R.querySelector('.sp-none'),f='all',tot=R.querySelectorAll('.sp-res>li').length;
  function run(){{var w=q.value.trim().toLowerCase().split(/\s+/).filter(Boolean),t=th.value,n=0;
    gs.forEach(function(g){{var k=0;g.querySelectorAll('.sp-res>li').forEach(function(li){{var ty=li.dataset.type,txt=(li.textContent+' '+[].map.call(li.querySelectorAll('a'),function(a){{return a.hostname;}}).join(' ')).toLowerCase();
      var ok=(f==='all'||ty===f||(f==='education'&&/webinar|library|graphic/.test(ty)))&&(!t||li.dataset.theme===t)&&w.every(function(x){{return txt.indexOf(x)>-1;}});li.hidden=!ok;if(ok)k++;}});g.hidden=!k;n+=k;}});
    cnt.textContent=(n===tot?'All ':'')+n+' resource'+(n===1?'':'s')+(n===tot?'':' of '+tot);none.hidden=!!n;}}
  bs.forEach(function(b){{b.addEventListener('click',function(){{f=b.dataset.f;bs.forEach(function(x){{x.setAttribute('aria-pressed',String(x===b));}});run();}});}});
  q.addEventListener('input',run);th.addEventListener('change',run);
  R.querySelector('.sp-clear').addEventListener('click',function(){{q.value='';th.value='';f='all';bs.forEach(function(x){{x.setAttribute('aria-pressed',String(x.dataset.f==='all'));}});run();q.focus();}});run();}})();
  </script>
"""
(OUT/'abcm-strategic-plan.html').write_text(page("ABCM Strategic Plan | TBRPC Concept B", "Concept B, draft mock-up of an ABCM Strategic Plan page for committee feedback. Resource links from staff; goals, theme names, and graphics are placeholders.", ABCM_SP_CSS, ABCM_SP_BODY, '', com_sub('Strategic Plan')))
print('built abcm-strategic-plan.html')
