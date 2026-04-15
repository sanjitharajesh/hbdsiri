"""
Birthday website for Siri.
Run with:  python website.py
Then open: http://localhost:8000
"""

import os
from http.server import HTTPServer, BaseHTTPRequestHandler

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Happy Birthday, Siri! 🎀</title>
  <link href="https://fonts.googleapis.com/css2?family=Cardo:ital,wght@0,400;0,700;1,400&family=Alata&display=swap" rel="stylesheet" />

  <style>
    /* ============================================================
       DESIGN TOKENS
    ============================================================ */
    :root {
      --bg:          #1e0a0f;
      --surface:     #220c15;
      --primary:     #6d1a2a;
      --accent1:     #c4415a;   /* rose-red */
      --accent2:     #e8b4a0;   /* dusty blush */
      --accent3:     #f5deb3;   /* warm wheat — main text */
      --yellow:      #d4a847;   /* gold pop */
      --muted:       #c4a88a;
      --glow:        rgba(196, 65, 90, 0.28);
    }

    /* ============================================================
       RESET & BASE
    ============================================================ */
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; }

    body {
      background-color: var(--bg);
      color: var(--accent3);
      font-family: 'Alata', sans-serif;
      cursor: none;
      overflow-x: hidden;
      -webkit-font-smoothing: antialiased;
    }

    section {
      position: relative;
      z-index: 1;
      padding: 6rem 2rem;
    }

    .inner {
      max-width: 880px;
      margin: 0 auto;
    }

    /* ============================================================
       CUSTOM CURSOR
    ============================================================ */
    #cursor {
      position: fixed;
      top: 0; left: 0;
      font-size: 28px;
      pointer-events: none;
      z-index: 9999;
      transform: translate(-50%, -50%);
      will-change: left, top;
      transition: left 0.04s linear, top 0.04s linear;
    }

    /* ============================================================
       FLOATING WILDFLOWERS
    ============================================================ */
    #flowers-bg {
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 0;
      overflow: hidden;
    }
    .petal {
      position: absolute;
      bottom: -3rem;
      opacity: 0.35;
      user-select: none;
      animation: floatUp linear infinite;
      pointer-events: none;
    }
    @keyframes floatUp {
      0%   { transform: translateY(0) rotate(0deg);        opacity: 0;    }
      6%   { opacity: 0.12; }
      20%  { opacity: 0.35; }
      85%  { opacity: 0.35; }
      100% { transform: translateY(-120vh) rotate(300deg); opacity: 0;    }
    }

    /* ============================================================
       SCROLL REVEAL
    ============================================================ */
    .reveal {
      opacity: 0;
      transform: translateY(28px);
      transition: opacity 1s ease, transform 1s ease;
    }
    .reveal.visible {
      opacity: 1;
      transform: translateY(0);
    }

    /* ============================================================
       SHARED SECTION TITLE
    ============================================================ */
    .section-title {
      font-family: 'Cardo', serif;
      font-style: italic;
      font-size: clamp(1.55rem, 3.8vw, 2rem);
      color: var(--accent2);
      text-align: center;
      margin-bottom: 2.8rem;
      letter-spacing: 0.02em;
    }

    /* Decorative divider between sections */
    .divider {
      position: relative;
      z-index: 1;
      width: 72px;
      height: 1px;
      background: linear-gradient(90deg, transparent, var(--accent1), transparent);
      margin: 0 auto 0;
    }

    /* ============================================================
       HERO
    ============================================================ */
    #hero {
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      position: relative;
      overflow: hidden;
      background: radial-gradient(circle at 50% 40%, rgba(109,26,42,0.20), transparent 30%);
    }
    /* top small line */
    .hero-topline {
      font-family: 'Alata', sans-serif;
      font-size: 14px;
      color: #f5edd8;
      letter-spacing: 0.12em; /* reduced spacing */
      text-transform: uppercase;
      font-weight: 300; /* lighter */
      margin-top: -3px; /* push up slightly */
      margin-bottom: 18px;
      opacity: 0;
      transform: translateY(6px);
      animation: fadeInUp 0.75s ease forwards;
    }
    /* large Cardo headings */
    .hero-happy {
      font-family: 'Cardo', serif;
      font-style: italic;
      font-size: 110px;
      color: #f5edd8;
      line-height: 0.9;
      margin: 0;
      opacity: 0;
      transform: translateY(10px);
      animation: fadeInUp 0.9s ease forwards;
      animation-delay: 0.4s;
    }
    .hero-siri {
      font-family: 'Cardo', serif;
      font-style: italic;
      font-size: 130px;
      color: #c8973a;
      line-height: 0.9;
      margin: 0;
      opacity: 0;
      transform: translateY(12px);
      animation: fadeInUp 0.9s ease forwards;
      animation-delay: 0.8s;
    }
    @keyframes fadeInUp {
      to { opacity: 1; transform: translateY(0); }
    }
    /* hide other hero chrome */
    #hero .scroll-hint { display: none; }
    @keyframes heroFade {
      from { opacity: 0; transform: translateY(36px); }
      to   { opacity: 1; transform: translateY(0);    }
    }

    /* Scroll hint */
    .scroll-hint {
      position: absolute;
      bottom: 2.6rem;
      left: 50%;
      transform: translateX(-50%);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 0.45rem;
      color: rgba(255,245,248,0.92); /* very light, nearly white with a pink tint */
      opacity: 0.92;
      animation: hintBob 2.6s ease-in-out infinite;
    }
    .scroll-hint svg {
      width: 18px; height: 18px;
      stroke: rgba(255,245,248,0.92);
      fill: none;
      stroke-width: 1.6;
      stroke-linecap: round;
      stroke-linejoin: round;
    }
    .scroll-hint span {
      font-size: 0.6rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
    }
    @keyframes hintBob {
      0%, 100% { transform: translateX(-50%) translateY(0);   }
      50%       { transform: translateX(-50%) translateY(9px); }
    }

    /* ============================================================
       LETTER SECTION
    ============================================================ */
    #letter-section {
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    .letter-scene {
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    /* ---- Envelope ---- */
    .envelope {
      width: 340px;
      height: 220px;
      position: relative;
      cursor: pointer;
      perspective: 900px;
    }
    .envelope:hover .env-body {
      box-shadow: 6px 6px 0 var(--accent1), 0 0 55px rgba(196, 65, 90, 0.4), inset 0 0 60px rgba(0,0,0,0.2);
    }

    .env-body {
      position: absolute;
      inset: 0;
      background: var(--primary);
      border-radius: 8px;
      border: 1.5px solid var(--accent1);
      box-shadow: 5px 5px 0 var(--accent1), 0 0 38px var(--glow), inset 0 0 60px rgba(0,0,0,0.25);
      transition: box-shadow 0.25s ease;
      z-index: 1;
      overflow: hidden;
    }

    /* Inner V-fold lines on envelope body */
    .env-body::before,
    .env-body::after {
      content: '';
      position: absolute;
      bottom: 0;
      width: 0; height: 0;
    }
    .env-body::before {
      left: 0;
      border-bottom: 110px solid #560f1d;
      border-right: 170px solid transparent;
    }
    .env-body::after {
      right: 0;
      border-bottom: 110px solid #560f1d;
      border-left: 170px solid transparent;
    }

    /* Flap — rotates open */
    .env-flap {
      position: absolute;
      top: 0; left: 0;
      width: 100%;
      /* Triangle clip: points down to center */
      clip-path: polygon(0 0, 100% 0, 50% 57%);
      height: 60%;
      background: #7a2033;
      border-radius: 8px 8px 0 0;
      transform-origin: top center;
      transform: rotateX(0deg);
      backface-visibility: hidden;
      transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1);
      z-index: 3;
    }
    .envelope.open .env-flap {
      transform: rotateX(-180deg);
    }

    /* Wax seal */
    .env-seal {
      position: absolute;
      top: 26%;
      left: 50%;
      transform: translate(-50%, -50%);
      font-size: 2rem;
      z-index: 4;
      transition: opacity 0.2s ease 0.1s, transform 0.2s ease 0.1s;
      pointer-events: none;
    }
    .envelope.open .env-seal {
      opacity: 0;
      transform: translate(-50%, -50%) scale(0.3);
    }

    /* Click prompt */
    .env-hint {
      font-size: 0.68rem;
      letter-spacing: 0.15em;
      text-transform: uppercase;
      color: var(--muted);
      opacity: 0.5;
      margin-top: 1rem;
      transition: opacity 0.3s ease;
    }

    /* ---- Letter ---- */
    .letter-wrapper {
      width: min(780px, 90vw);
      max-height: 0;
      overflow: hidden;
      margin-top: 0;
      transition: max-height 1.1s cubic-bezier(0.4, 0, 0.2, 1) 0.28s;
    }
    .letter-wrapper.open { max-height: 9999px; }

    .letter {
      width: 100%;
      background: #1c0810;
      border: 1.5px solid rgba(196, 65, 90, 0.45);
      border-top: none;
      border-radius: 0 0 12px 12px;
      padding: 3rem 3.2rem 3.4rem;
      box-shadow: 0 16px 60px rgba(0,0,0,0.55), 0 0 0 1px rgba(196,65,90,0.08);
      opacity: 0;
      transform: translateY(-10px);
      transition: opacity 0.5s ease 0.55s, transform 0.5s ease 0.55s;
      margin-top: 1.8rem;
    }
    .letter-wrapper.open .letter { opacity: 1; transform: translateY(0); }

    .letter-date {
      font-size: 0.66rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--accent1);
      margin-bottom: 1.5rem;
      text-align: left;
    }
    .letter p {
      font-family: 'Cardo', serif;
      font-size: 1.06rem;
      line-height: 1.9;
      color: #f5edd8;
      margin-bottom: 1.35rem;
      text-align: left;
    }
    .letter p:last-child { margin-bottom: 0; }
    .letter .salutation {
      font-weight: 700;
      font-style: italic;
      font-size: 1.15rem;
      color: var(--accent2);
      margin-bottom: 1.4rem;
      text-align: left;
    }
    .letter .sign-off {
      margin-top: 1.8rem;
      font-style: italic;
      color: var(--accent2);
      text-align: left;
    }

    /* ============================================================
       HIDDEN MESSAGES
    ============================================================ */
    .cards-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 1.4rem;
    }
    .card {
      perspective: 700px;
      height: 172px;
      cursor: pointer;
    }
    .card-inner {
      width: 100%; height: 100%;
      position: relative;
      transform-style: preserve-3d;
      transition: transform 0.65s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .card.flipped .card-inner { transform: rotateY(180deg); }
    .card-face {
      position: absolute;
      inset: 0;
      border-radius: 12px;
      backface-visibility: hidden;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 1.2rem;
      text-align: center;
    }
    .card-front {
      background: var(--primary);
      border: 1.5px solid var(--accent1);
      box-shadow: 4px 4px 0 var(--accent1), 0 0 24px var(--glow);
    }
    .card-front .flower { font-size: 2.2rem; margin-bottom: 0.6rem; }
    .card-front .tap-me {
      font-size: 0.62rem;
      letter-spacing: 0.15em;
      text-transform: uppercase;
      color: var(--accent2);
      opacity: 0.65;
    }
    .card-back {
      background: var(--surface);
      border: 1.5px solid var(--yellow);
      box-shadow: 4px 4px 0 var(--yellow), 0 0 20px rgba(212,168,71,0.14);
      transform: rotateY(180deg);
      font-family: 'Cardo', serif;
      font-size: 0.92rem;
      line-height: 1.56;
      color: var(--accent3);
    }
    .card-back .burst { font-size: 1.1rem; margin-bottom: 0.5rem; }

    /* ============================================================
       VINYL PLAYER
    ============================================================ */
    #vinyl-section { text-align: center; }

    .vinyl-stage {
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      gap: 1.7rem;
    }

    .vinyl-disc {
      width: 280px;
      height: 280px;
      border-radius: 50%;
      position: relative;
      cursor: default;
      background:
        radial-gradient(circle at 50% 50%, var(--bg) 19%, transparent 19.5%),
        radial-gradient(circle at 50% 50%, var(--primary) 37%, transparent 37.5%),
        conic-gradient(
          from 0deg,
          #0d0307 0deg,   #1a0a0e 18deg,
          #290d15 36deg,  #6d1a2a 55deg,
          #c4415a 72deg,  #6d1a2a 90deg,
          #290d15 108deg, #1a0a0e 130deg,
          #0d0307 150deg, #1a0a0e 172deg,
          #290d15 192deg, #581322 214deg,
          #e8b4a0 230deg, #581322 248deg,
          #290d15 268deg, #1a0a0e 285deg,
          #0d0307 305deg, #1a0a0e 325deg,
          #290d15 345deg, #0d0307 360deg
        );
      border: 3px solid var(--primary);
      box-shadow:
        0 0 0 6px rgba(200,170,140,0.06),
        0 0 0 8px rgba(200,170,140,0.08),
        0 12px 60px rgba(196,65,90,0.25),
        0 0 28px rgba(200,150,90,0.06) inset;
      animation: spin 4s linear infinite;
      animation-play-state: paused;
      transition: box-shadow 0.4s ease;
    }
    .vinyl-disc.playing {
      animation-play-state: running;
      box-shadow:
        0 0 0 5px var(--bg),
        0 0 0 7px rgba(196,65,90,0.85),
        0 8px 65px rgba(196,65,90,0.45),
        0 0 100px rgba(196,65,90,0.15);
    }

    /* Groove rings */
    .vinyl-disc::before {
      content: '';
      position: absolute;
      inset: 16px;
      border-radius: 50%;
      border: 1px solid rgba(255,255,255,0.035);
      box-shadow:
        0 0 0 10px rgba(255,255,255,0.028),
        0 0 0 22px rgba(255,255,255,0.022),
        0 0 0 35px rgba(255,255,255,0.016),
        0 0 0 48px rgba(255,255,255,0.01);
    }

    /* Center label */
    .vinyl-label {
      position: absolute;
      top: 50%; left: 50%;
      transform: translate(-50%, -50%);
      width: 56px; height: 56px;
      background: var(--primary);
      border-radius: 50%;
      border: 2px solid var(--accent1);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.35rem;
      box-shadow: 0 0 16px rgba(196,65,90,0.45);
      z-index: 2;
    }

    .vinyl-click-hint { font-size: 0.9rem; color: #f5edd8; opacity: 0.98; margin-top: 12px; transition: opacity 0.9s ease; }
    .vinyl-click-hint.faded { opacity: 0; pointer-events: none; }

    @keyframes spin {
      to { transform: rotate(360deg); }
    }

    .vinyl-info {
      min-height: 3.4rem;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 0.18rem;
    }
    .vinyl-song {
      font-family: 'Alata', sans-serif;
      font-size: 12px;
      color: #f5edd8;
      opacity: 0.95;
      margin-top: 6px;
    }
    .vinyl-artist {
      font-family: 'Alata', sans-serif;
      font-size: 11px;
      color: rgba(245,237,216,0.75);
      letter-spacing: 0.04em;
    }

    .play-pill {
      font-family: 'Alata', sans-serif;
      font-size: 12px;
      color: #f5edd8;
      border: 1.2px solid var(--accent1);
      background: transparent;
      padding: 8px 14px;
      border-radius: 999px;
      cursor: pointer;
      letter-spacing: 0.02em;
      transition: opacity 0.28s ease, transform 0.12s ease;
    }
    .play-pill:active { transform: translateY(1px); }
    .play-pill.faded { opacity: 0; pointer-events: none; }

    .vinyl-controls {
      display: flex;
      align-items: center;
      gap: 0.9rem;
    }
    .v-btn {
      background: none;
      border: 1.5px solid var(--accent1);
      color: var(--accent2);
      border-radius: 50%;
      width: 40px; height: 40px;
      font-size: 0.85rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: background 0.2s, transform 0.15s, box-shadow 0.2s;
    }
    .v-btn:hover {
      background: rgba(196,65,90,0.18);
      box-shadow: 0 0 12px var(--glow);
      transform: scale(1.1);
    }

    .vinyl-hint {
      font-size: 0.66rem;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: var(--muted);
      opacity: 0.4;
    }

    .vinyl-click-hint {
      font-family: 'Cardo', serif;
      font-size: 0.78rem;
      color: rgba(255,245,248,0.9);
      margin-top: -0.2rem;
      opacity: 0.95;
    }

    .vinyl-caption {
      font-family: 'Cardo', serif;
      font-size: 0.86rem;
      color: var(--muted);
      margin-top: 0.6rem;
      max-width: 760px;
      margin-left: auto;
      margin-right: auto;
      text-align: center;
      line-height: 1.45;
      opacity: 0.9;
    }

    /* ============================================================
       GALLERY — "us, always"
    ============================================================ */
    .gallery-flip-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 1.4rem;
    }
    .gallery-card {
      perspective: 700px;
      aspect-ratio: 1;
      position: relative;   /* gives gallery-card-inner a resolved height to fill */
      cursor: pointer;
    }
    .gallery-card.no-photo {
      cursor: default;
      pointer-events: none;
    }
    .gallery-card-inner {
      position: absolute;   /* fills the card reliably instead of height:100% on auto parent */
      inset: 0;
      transform-style: preserve-3d;
      transition: transform 0.65s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .gallery-card.flipped .gallery-card-inner { transform: rotateY(180deg); }
    .gallery-card-face {
      position: absolute;
      inset: 0;
      border-radius: 12px;
      backface-visibility: hidden;
      overflow: hidden;
    }
    .gallery-card-front {
      background: linear-gradient(135deg, #3d0d18, var(--primary));
      border: 1.5px solid var(--accent1);
      box-shadow: 4px 4px 0 var(--accent1), 0 0 26px var(--glow);
      display: flex;
      flex-direction: column;
      gap: 0.35rem;
      align-items: center;
      justify-content: center;
      font-size: 2.4rem;
    }
    .gallery-card-front .flip-note {
      font-family: 'Alata', sans-serif;
      font-size: 0.58rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--accent2);
      opacity: 0.78;
    }
    .gallery-card-back {
      transform: rotateY(180deg);
      background: var(--surface);
      border-radius: 12px;
      border: 1.5px solid var(--accent1);
      box-shadow: 4px 4px 0 var(--accent1), 0 0 26px var(--glow);
    }
    .gallery-card-back img {
      width: 100%; height: 100%;
      object-fit: cover;
      border-radius: 11px;
      display: block;
    }

    /* ============================================================
       PASSWORD GATE
    ============================================================ */
    .pw-gate {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 0.85rem;
      transition: opacity 0.5s ease;
    }
    .pw-heading {
      font-family: 'Cardo', serif;
      font-style: italic;
      font-size: clamp(1.05rem, 2.4vw, 1.25rem);
      color: var(--accent2);
      text-align: center;
      margin-bottom: 0.4rem;
      opacity: 0.9;
    }
    .lock-btn {
      margin-top: 2rem;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.5s ease 0.3s;
    }
    .lock-btn.visible {
      opacity: 1;
      pointer-events: auto;
    }
    .pw-wrap {
      display: flex;
      align-items: center;
      gap: 0.6rem;
    }
    .pw-input {
      font-family: 'Alata', sans-serif;
      font-size: 0.88rem;
      background: transparent;
      border: 1.5px solid var(--accent1);
      border-radius: 999px;
      padding: 0.55rem 1.2rem;
      color: var(--accent3);
      outline: none;
      letter-spacing: 0.06em;
      min-width: 210px;
      transition: border-color 0.2s, box-shadow 0.2s;
    }
    .pw-input::placeholder { color: var(--muted); opacity: 0.65; }
    .pw-input:focus {
      border-color: var(--accent2);
      box-shadow: 0 0 14px var(--glow);
    }
    .pw-btn {
      font-family: 'Alata', sans-serif;
      font-size: 0.82rem;
      letter-spacing: 0.06em;
      background: transparent;
      border: 1.5px solid var(--accent1);
      border-radius: 999px;
      color: var(--accent2);
      padding: 0.55rem 1.25rem;
      cursor: pointer;
      transition: background 0.2s, box-shadow 0.2s, transform 0.12s;
    }
    .pw-btn:hover  { background: rgba(196,65,90,0.16); box-shadow: 0 0 12px var(--glow); }
    .pw-btn:active { transform: translateY(1px); }
    .pw-error {
      font-family: 'Cardo', serif;
      font-style: italic;
      font-size: 0.82rem;
      color: var(--accent1);
      min-height: 1.1rem;
    }
    @keyframes shake {
      0%, 100% { transform: translateX(0); }
      20%       { transform: translateX(-8px); }
      40%       { transform: translateX(8px); }
      60%       { transform: translateX(-5px); }
      80%       { transform: translateX(5px); }
    }
    .pw-input.shake { animation: shake 0.5s ease; }

    /* envelope area fades in after correct password */
    #envelopeArea {
      display: none;
      opacity: 0;
      flex-direction: column;
      align-items: center;
      transition: opacity 0.65s ease;
    }

    /* ============================================================
       FOOTER
    ============================================================ */
    footer {
      position: relative;
      z-index: 1;
      text-align: center;
      padding: 2.5rem 2rem 4rem;
      font-size: 0.86rem;
      letter-spacing: 0.07em;
      color: var(--muted);
      opacity: 0.55;
    }

    /* ============================================================
       RESPONSIVE
    ============================================================ */
    @media (max-width: 680px) {
      .cards-grid   { grid-template-columns: repeat(2, 1fr); }
      .gallery-flip-grid { grid-template-columns: repeat(2, 1fr); }
      .envelope { width: 290px; height: 188px; }
      .letter { padding: 2rem 1.4rem 2.4rem; }
      .env-body::before { border-right-width: 145px; border-bottom-width: 94px; }
      .env-body::after  { border-left-width:  145px; border-bottom-width: 94px; }
    }
  </style>
</head>
<body>

  <!-- Custom cursor -->
  <div id="cursor">🕷️</div>

  <!-- Floating wildflower background -->
  <div id="flowers-bg"></div>


  <!-- ============================================================
       HERO
  ============================================================ -->
  <section id="hero">
    <div class="hero-topline">16/04/2026  |  Curated with love, starring you.</div>
    <h2 class="hero-happy">happy birthday</h2>
    <h1 class="hero-siri">Siri!</h1>
  </section>

  <!-- VINYL (moved up so it's the first section after hero) -->
  <section id="vinyl-section">
    <div class="inner reveal">
      <h2 class="section-title">The soundtrack to your 23rd</h2>
      <p class="vinyl-caption" style="margin-bottom:12px;">songs that i associate with you</p>
      <div class="vinyl-stage" style="margin-top:40px; gap:12px;">

        <div class="vinyl-disc" id="vinylDisc" role="img" aria-label="Decorative vinyl disc">
          <div class="vinyl-label">🎵</div>
        </div>
        <button id="playPill" class="play-pill" onclick="togglePlay()">click the record to play</button>

        <div class="vinyl-info">
          <div class="vinyl-song"   id="vinylSong"></div>
          <div class="vinyl-artist" id="vinylArtist"></div>
        </div>

        <div class="vinyl-controls">
          <button class="v-btn" onclick="prevTrack()" title="Previous">&#9664;</button>
          <button class="v-btn" id="playBtn"          onclick="togglePlay()" title="Play / Pause">&#9654;</button>
          <button class="v-btn" onclick="nextTrack()" title="Next">&#9654;&#9654;</button>
        </div>
      </div>

      <audio id="audioEl"></audio>
    </div>
  </section>

  <div class="divider"></div>

  <!-- ============================================================
       GALLERY — "us, always"
  ============================================================ -->
  <section id="gallery-section">
    <div class="inner reveal">
      <h2 class="section-title">a mini gallery</h2>
      <div class="gallery-flip-grid" id="galleryGrid"></div>
    </div>
  </section>

  <div class="divider"></div>


  <!-- ============================================================
       LETTER & ENVELOPE
  ============================================================ -->
  <section id="letter-section">
    <div class="letter-scene">

      <!-- Password gate -->
      <div id="pwGate" class="pw-gate">
        <p class="pw-heading">here's a hidden letter, only for your eyes</p>
        <div class="pw-wrap">
          <input id="pwInput" class="pw-input" type="password"
                 placeholder="enter the password:"
                 autocomplete="off"
                 onkeydown="if(event.key==='Enter') checkPassword()" />
          <button class="pw-btn" onclick="checkPassword()">open</button>
        </div>
        <p id="pwError" class="pw-error"></p>
      </div>

      <!-- Envelope — revealed after correct password -->
      <div id="envelopeArea">
        <div class="envelope" id="envelope" onclick="toggleEnvelope()" role="button" aria-label="Open envelope">
          <div class="env-body"></div>
          <div class="env-flap"></div>
          <div class="env-seal">🌹</div>
        </div>

        <p class="env-hint" id="envHint">click to open ↑</p>

        <div class="letter-wrapper" id="letterWrapper">
          <div class="letter">
            <p class="letter-date">for siri, on her birthday 🌹</p>

            <p class="salutation">Dear Siri,</p>

            <p>happy birthday siri! i love you so much in ways i usually can't express, but what better day than this to try to? i remember when we had our first proper conversation outside the dsa classroom, bunking instead of listening to steve. i saw a smart, beautiful girl who carried herself really well, and as we talked about our college lives, instagram mutuals and got to know each other, i remembered thinking "damn, we could actually be really good friends, this girl seems really nice". little did i know that that girl i got to know then would come into my life as one of the strongest, most caring and inspiring people i know today, and i couldn't be more thankful for it.</p>

            <p>if i look back at my two years of master's in the US, you're literally it. we've been through ups and downs together, and i wouldn't change anything. my life would've been so different if i hadn't met you and called you my best friend, and i don't even want to think of another possibility. you know how much i overthink and second-guess what i'm doing in my life, but clearly i must be doing something right, because i chose you. as my sister, best friend, and support system in the US.</p>

            <p>i admire the hell out of you as a person, and you don't know it, but you've changed my life in a lot of ways. i'd fiercely defend you anywhere that called for it, making sure everyone around me knows what you actually mean to me, and i'm so grateful i found someone like you who taught me what genuine friendship and love really looks like.</p>

            <p>when i look at you, i see a strong, capable, headstrong individual who does everything effortlessly, but you show the people who really love you a heart of gold, and would actually go above and beyond for them. you're funny, you love and care deeply, you know what you want, you're talented in so many different ways, you notice things that most people wouldn't pay the slightest attention to, you light up every room you're in without knowing it, and you're a literal badass. you're a confident individual who strives to learn everything she can, and that shines through in a way where people can't help but admire you. if they don't, they lost their chance to know one of the best people there is.</p>

            <p>thank you so much for making me the best food, listening to me cry about stupid things and telling me it's okay to open up, telling me men ain't shit, telling me to lock in, get out of my comfort zone, and being honest with me when i won't do it myself. this letter doesn't even begin to encapsulate the things i want to tell you, but it's a little piece of my heart telling you what you mean to me.</p>

            <p>you're literally one in a million, siri. i don't know what's going to happen in my life three years from now, but i remember that one car ride where you told me, "sanjitha, you have me for life". and you're right, you couldn't escape me if you tried now. i'll make sure my kids know you as siri aunty, and that we grow up and navigate this uncertain sea of adulthood together, carrying each other's emotions through it. this might be a messy letter, but it's a piece of my heart, letting you know that you're the rarest of gems, and letting you know that i love you.</p>

            <p class="sign-off">happiest birthday again &lt;3</p>
          </div>
        </div>
        <button class="pw-btn lock-btn" id="lockBtn" onclick="lockLetter()">lock letter 🔒</button>
      </div>

    </div>
  </section>



  <script>
    /* ============================================================
       PLAYLIST
       Songs are local files in the songs/ folder.
    ============================================================ */
    const playlist = [
      { title: "Adhento Gaani Vunnapaatuga", artist: "Anirudh", src: "songs/adhento-gaani.mp3" },
      { title: "Samjho Na Nasamajh", artist: "Aditya Rikhari", src: "songs/samjho-na.mp3" },
      { title: "Ammaadi", artist: "Hesham Abdul Wahab", src: "songs/hi-nanna.mp3" },
      { title: "Nuvvena", artist: "KM Radhakrishnan", src: "songs/nuvvena.mp3" },
    ];

    /* ============================================================
       GALLERY PHOTOS (fill with image paths relative to project root)
    ============================================================ */
    const galleryPhotos = [
      "images/pic1.jpg",
      "images/pic2.jpg",
      "images/pic4.jpg",
      "images/pic5.jpg",
      "images/pic6.jpg",
      "images/pic7.JPG",
      "images/pic8.jpg",
      "images/pic9.jpg",
      "images/pic10.jpg",
      "images/pic11.jpg",
      "images/pic12.JPG",
      "images/pic13.jpg",
    ];

    /* ============================================================
       GALLERY RENDER
    ============================================================ */
    (function renderGallery() {
      const grid = document.getElementById('galleryGrid');
      if (!grid) return;
      const emojis = ['🌸', '🌷', '🌸', '🌷', '🌸', '🌷', '🌸', '🌷'];
      const total  = Math.max(12, galleryPhotos.length);
      for (let i = 0; i < total; i++) {
        const src      = (galleryPhotos[i] || '').trim();
        const hasPhoto = src !== '';
        const card     = document.createElement('div');
        card.className = 'gallery-card' + (hasPhoto ? '' : ' no-photo');
        if (hasPhoto) card.onclick = function() { this.classList.toggle('flipped'); };
        card.innerHTML =
          '<div class="gallery-card-inner">' +
            '<div class="gallery-card-face gallery-card-front">' +
              emojis[i % emojis.length] +
              '<span class="flip-note">tap to flip</span>' +
            '</div>' +
            '<div class="gallery-card-face gallery-card-back">' +
              (hasPhoto ? '<img src="' + src + '" alt="photo ' + (i + 1) + '" />' : '') +
            '</div>' +
          '</div>';
        grid.appendChild(card);
      }
    })();

    /* ---- Vinyl player state ---- */
    const audioEl  = document.getElementById('audioEl');
    const disc     = document.getElementById('vinylDisc');
    const songEl   = document.getElementById('vinylSong');
    const artistEl = document.getElementById('vinylArtist');
    const playBtn  = document.getElementById('playBtn');
    const playPill = document.getElementById('playPill');
    const musicBar = document.createElement('div');
    musicBar.id = 'musicBar';
    musicBar.innerHTML = `
      <div class="music-bar-inner">
        <div id="barSong" class="bar-song"></div>
        <div class="bar-controls">
          <button id="barPlay" class="v-btn">&#9654;</button>
        </div>
      </div>`;
    document.body.appendChild(musicBar);
    let trackIdx   = 0;
    let playing    = false;

    function loadTrack(i) {
      if (!playlist.length) return;
      const item = playlist[i];
      audioEl.src = item.src;
      // DO NOT call audioEl.load() here — it resets the element and cancels play()
      songEl.textContent   = item.title;
      artistEl.textContent = item.artist;
      const barSong = document.getElementById('barSong');
      if (barSong) barSong.textContent = `${item.title} — ${item.artist}`;
      console.log('[vinyl] loadTrack', i, '| src:', item.src, '| resolved:', audioEl.src);
    }

    function setPlaying(state) {
      playing = state;
      disc.classList.toggle('playing', state);
      playBtn.innerHTML = state ? '&#9646;&#9646;' : '&#9654;';
      // bottom bar toggle
      const bar = document.getElementById('musicBar');
      const barPlay = document.getElementById('barPlay');
      if (bar) bar.style.display = state ? 'block' : 'none';
      if (barPlay) barPlay.innerHTML = state ? '&#9646;&#9646;' : '&#9654;';
    }

    function togglePlay() {
      if (!playlist.length) {
        songEl.textContent   = 'add songs to the playlist array above \u2191';
        artistEl.textContent = '';
        return;
      }
      // Load track if nothing is queued yet (src empty or still pointing at page URL)
      if (!audioEl.src || audioEl.src === window.location.href) {
        loadTrack(trackIdx);
      }
      console.log('[vinyl] togglePlay | playing:', playing, '| src:', audioEl.src);
      if (playing) {
        audioEl.pause();
        setPlaying(false);
      } else {
        audioEl.play().then(() => {
          setPlaying(true);
          console.log('[vinyl] playing OK');
        }).catch(err => {
          console.error('[vinyl] play() failed:', err);
        });
      }
    }

    function nextTrack() {
      if (!playlist.length) return;
      trackIdx = (trackIdx + 1) % playlist.length;
      loadTrack(trackIdx);
      if (playing) audioEl.play().catch(() => {});
    }

    function prevTrack() {
      if (!playlist.length) return;
      trackIdx = (trackIdx - 1 + playlist.length) % playlist.length;
      loadTrack(trackIdx);
      if (playing) audioEl.play().catch(() => {});
    }

    audioEl.addEventListener('ended', nextTrack);

    // keep bottom bar controls wired
    document.addEventListener('DOMContentLoaded', () => {
      const barPlay = document.getElementById('barPlay');
      if (barPlay) barPlay.addEventListener('click', togglePlay);
      // ensure musicBar hidden until play
      const bar = document.getElementById('musicBar');
      if (bar) bar.style.display = 'none';
    });

    // also wire the barPlay immediately (script runs after DOM nodes created)
    const barPlayNow = document.getElementById('barPlay');
    if (barPlayNow) barPlayNow.addEventListener('click', togglePlay);


    /* ============================================================
       PASSWORD GATE
    ============================================================ */
    function checkPassword() {
      const input = document.getElementById('pwInput');
      const error = document.getElementById('pwError');
      const gate  = document.getElementById('pwGate');
      const area  = document.getElementById('envelopeArea');
      if (input.value === 'hbd-bbg') {
        gate.style.opacity = '0';
        setTimeout(function() {
          gate.style.display = 'none';
          area.style.display = 'flex';
          // trigger reflow so transition fires
          area.getBoundingClientRect();
          area.style.opacity = '1';
        }, 500);
      } else {
        error.textContent = 'hmm, try again \uD83C\uDF38';
        input.classList.remove('shake');
        // force reflow so re-adding the class re-triggers animation
        void input.offsetWidth;
        input.classList.add('shake');
        input.addEventListener('animationend', function() {
          input.classList.remove('shake');
        }, { once: true });
      }
    }

    /* ============================================================
       ENVELOPE
    ============================================================ */
    function toggleEnvelope() {
      const env     = document.getElementById('envelope');
      const wrapper = document.getElementById('letterWrapper');
      const hint    = document.getElementById('envHint');
      const lockBtn = document.getElementById('lockBtn');
      const opening = !env.classList.contains('open');
      env.classList.toggle('open', opening);
      wrapper.classList.toggle('open', opening);
      hint.style.opacity = opening ? '0' : '0.5';
      if (lockBtn) lockBtn.classList.toggle('visible', opening);
    }

    function lockLetter() {
      const area    = document.getElementById('envelopeArea');
      const gate    = document.getElementById('pwGate');
      const input   = document.getElementById('pwInput');
      const error   = document.getElementById('pwError');
      const env     = document.getElementById('envelope');
      const wrapper = document.getElementById('letterWrapper');
      const hint    = document.getElementById('envHint');
      const lockBtn = document.getElementById('lockBtn');
      // Close envelope first if open
      env.classList.remove('open');
      wrapper.classList.remove('open');
      if (hint) hint.style.opacity = '0.5';
      if (lockBtn) lockBtn.classList.remove('visible');
      // Fade out envelope area
      area.style.opacity = '0';
      setTimeout(function() {
        area.style.display = 'none';
        // Reset and show password gate
        if (input) input.value = '';
        if (error) error.textContent = '';
        gate.style.opacity = '0';
        gate.style.display = 'flex';
        gate.getBoundingClientRect();
        gate.style.opacity = '1';
      }, 650);
    }


    /* ============================================================
       PHOTO UPLOAD
    ============================================================ */
    function loadPhoto(input, slotId) {
      const file = input.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = e => {
        const slot   = document.getElementById(slotId);
        slot.innerHTML = `<img src="${e.target.result}" alt="photo" />`;
      };
      reader.readAsDataURL(file);
    }


    /* ============================================================
       CUSTOM CURSOR
    ============================================================ */
    const cursorEl = document.getElementById('cursor');
    document.addEventListener('mousemove', e => {
      cursorEl.style.left = e.clientX + 'px';
      cursorEl.style.top  = e.clientY + 'px';
    });


    /* ============================================================
       FLOATING WILDFLOWERS
    ============================================================ */
    const PETALS    = ['\uD83C\uDF38','\uD83C\uDF3A','\uD83C\uDF3C','\uD83C\uDF3B','\uD83C\uDF37','\uD83C\uDF39'];
    const flowersBg = document.getElementById('flowers-bg');

    function spawnPetal() {
      const el           = document.createElement('span');
      el.className       = 'petal';
      el.textContent     = PETALS[Math.floor(Math.random() * PETALS.length)];
      el.style.left      = (Math.random() * 100) + 'vw';
      el.style.fontSize  = (0.8 + Math.random() * 2.0) + 'rem';
      const dur          = 9 + Math.random() * 18;
      el.style.animationDuration = dur + 's';
      flowersBg.appendChild(el);
      setTimeout(() => el.remove(), (dur + 0.3) * 1000);
    }

    /* Initial staggered burst so the page isn't empty on load */
    for (let i = 0; i < 20; i++) setTimeout(spawnPetal, Math.random() * 7000);
    setInterval(spawnPetal, 800);


    /* ============================================================
       SCROLL REVEAL
    ============================================================ */
    const obs = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add('visible'); obs.unobserve(e.target); }
      });
    }, { threshold: 0.1 });

    document.querySelectorAll('.reveal').forEach(el => obs.observe(el));
  </script>
</body>
</html>"""


MIME_TYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
              ".gif": "image/gif", ".webp": "image/webp",
              ".mp3": "audio/mpeg", ".mp4": "audio/mp4",
              ".ogg": "audio/ogg", ".wav": "audio/wav", ".flac": "audio/flac"}

STATIC_DIRS = ("/images/", "/songs/")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?")[0]
        if any(path.startswith(d) for d in STATIC_DIRS):
            file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), path.lstrip("/"))
            if os.path.isfile(file_path):
                mime = MIME_TYPES.get(os.path.splitext(file_path)[1].lower(), "application/octet-stream")
                self.send_response(200)
                self.send_header("Content-Type", mime)
                self.end_headers()
                with open(file_path, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.send_response(404)
                self.end_headers()
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML.encode("utf-8"))

    def log_message(self, *_):
        pass  # Suppress default request logs


if __name__ == "__main__":
    PORT = 8000
    server = HTTPServer(("", PORT), Handler)
    print(f"  Birthday site running at http://localhost:{PORT}")
    print("  Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server stopped.")
