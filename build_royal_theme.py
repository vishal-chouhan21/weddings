# -*- coding: utf-8 -*-
"""
Generator for Royal Hindu Wedding Website (Hindi & Sanskrit)
Synchronized with production index.html and Wedding Invitation.html.
"""

def generate_website():
    html = """<!DOCTYPE html>
<html lang="hi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, user-scalable=yes">
  <title>॥ शुभ विवाह ॥ Kasandra &amp; Imanule | Royal Hindu Wedding Invitation</title>
  <meta name="description" content="Royal Hindu Wedding Invitation celebration of Kasandra &amp; Imanule. Saturday, October 19, 2027.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Playfair+Display:wght@600;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&family=DM+Sans:ital,wght@0,300;0,400;0,500;0,600;1,400&family=Noto+Serif+Devanagari:wght@400;500;600;700&display=swap" rel="stylesheet">

  <style>
    /* ==========================================================================
       1. CSS RESET & ROYAL DARK THEME VARIABLES
       Dark brownish-red & dark reddish-purple palette with antique gold accents
       ========================================================================== */
    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    :root {
      --color-theme-darkest: #16020A;
      --color-theme-bg: #220613;
      --color-theme-bg-soft: #290818;
      --color-card-bg: #320C1C;
      --color-card-elevated: #3E1024;
      --color-card-hover: #48142B;
      --color-accent-maroon: #541630;
      
      --color-gold: #D4AF37;
      --color-gold-light: #F5DFA0;
      --color-gold-deep: #A68226;
      --color-gold-muted: #BFA163;
      
      --color-text-primary: #FAF3E8;
      --color-text-secondary: #EADBCE;
      --color-text-muted: #C0A994;
      --color-text-dark: #2B0A18;
      
      --color-border-gold: rgba(212, 175, 55, 0.28);
      --color-border-gold-strong: rgba(212, 175, 55, 0.6);
      --color-glow-gold: rgba(212, 175, 55, 0.18);

      --font-serif: 'Cormorant Garamond', 'Noto Serif Devanagari', Georgia, serif;
      --font-devanagari: 'Noto Serif Devanagari', 'Cormorant Garamond', serif;
      --font-sans: 'DM Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;

      --gold-gradient: linear-gradient(135deg, #F5DFA0 0%, #D4AF37 50%, #A68226 100%);
      --card-gradient: linear-gradient(145deg, #360D1E 0%, #260716 100%);
      --card-hover-gradient: linear-gradient(145deg, #441227 0%, #2F091C 100%);
    }

    html {
      scroll-behavior: smooth;
      font-size: 16px;
      background-color: var(--color-theme-darkest);
      color: var(--color-text-primary);
      overflow-x: hidden;
      overflow-x: clip;
      width: 100%;
    }

    body {
      font-family: var(--font-sans);
      background: var(--color-theme-bg);
      color: var(--color-text-primary);
      line-height: 1.65;
      overflow-x: clip;
      width: 100%;
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
      position: relative;
    }

    img {
      max-width: 100%;
      height: auto;
      display: block;
    }

    a {
      color: inherit;
      text-decoration: none;
    }

    button {
      font-family: inherit;
      cursor: pointer;
      border: none;
      background: none;
    }

    /* Container */
    .container {
      width: 100%;
      max-width: 1240px;
      margin: 0 auto;
      padding: 0 20px;
    }

    @media (min-width: 768px) {
      .container {
        padding: 0 32px;
      }
    }

    /* Section Spacing */
    .section-wrap {
      padding: 85px 0;
      position: relative;
      overflow: hidden;
    }

    @media (max-width: 768px) {
      .section-wrap {
        padding: 60px 0;
      }
    }

    /* Typography Utilities */
    .font-devanagari {
      font-family: var(--font-devanagari);
    }

    .font-serif {
      font-family: var(--font-serif);
    }

    .gold-gradient-text {
      background: var(--gold-gradient);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      display: inline-block;
    }

    .section-header {
      text-align: center;
      max-width: 780px;
      margin: 0 auto 48px auto;
      position: relative;
    }

    .section-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 16px;
      background: rgba(212, 175, 55, 0.1);
      border: 1px solid var(--color-border-gold);
      border-radius: 999px;
      font-size: 0.76rem;
      letter-spacing: 2px;
      text-transform: uppercase;
      color: var(--color-gold-light);
      margin-bottom: 14px;
      font-weight: 500;
    }

    .section-title {
      font-family: var(--font-serif);
      font-size: clamp(2rem, 4.5vw, 3.2rem);
      line-height: 1.2;
      color: var(--color-text-primary);
      margin-bottom: 12px;
      font-weight: 600;
      letter-spacing: 0.5px;
    }

    .section-subtitle-hi {
      font-family: var(--font-devanagari);
      font-size: clamp(1.15rem, 2.5vw, 1.45rem);
      color: var(--color-gold-light);
      margin-bottom: 10px;
      font-weight: 500;
      letter-spacing: 0.5px;
    }

    .section-subtitle-en {
      font-size: clamp(0.9rem, 1.8vw, 1.05rem);
      color: var(--color-text-muted);
      line-height: 1.55;
    }

    .ornamental-divider {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 14px;
      margin: 18px auto 0 auto;
      max-width: 220px;
    }

    .ornamental-divider::before,
    .ornamental-divider::after {
      content: "";
      height: 1px;
      flex: 1;
      background: linear-gradient(90deg, transparent, var(--color-gold), transparent);
    }

    .ornamental-divider span {
      color: var(--color-gold);
      font-size: 14px;
    }

    /* Buttons */
    .btn-gold {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      background: var(--gold-gradient);
      color: var(--color-text-dark);
      font-weight: 600;
      font-size: clamp(0.72rem, 2.5vw, 0.84rem);
      letter-spacing: 0.4px;
      padding: clamp(11px, 2.5vw, 13px) clamp(18px, 4vw, 28px);
      border-radius: 999px;
      border: 1px solid var(--color-gold-light);
      box-shadow: 0 8px 24px rgba(212, 175, 55, 0.25);
      transition: all 0.35s ease;
      text-transform: uppercase;
      max-width: 100%;
      text-align: center;
    }

    .btn-gold:hover {
      transform: translateY(-2px);
      box-shadow: 0 12px 30px rgba(212, 175, 55, 0.4);
      filter: brightness(1.08);
    }

    .btn-outline-gold {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      background: rgba(212, 175, 55, 0.08);
      color: var(--color-gold-light);
      font-weight: 500;
      font-size: clamp(0.74rem, 2.5vw, 0.85rem);
      letter-spacing: 0.4px;
      padding: clamp(10px, 2.5vw, 12px) clamp(16px, 4vw, 24px);
      border-radius: 999px;
      border: 1px solid var(--color-border-gold);
      transition: all 0.3s ease;
      max-width: 100%;
      text-align: center;
    }

    .btn-outline-gold:hover {
      background: rgba(212, 175, 55, 0.16);
      border-color: var(--color-gold);
      color: #FFFFFF;
      transform: translateY(-2px);
    }

    /* ==========================================================================
       2. 3D VINTAGE ENVELOPE (Pure Hindi & Sanskrit)
       ========================================================================== */
    .envelope-entrance-overlay {
      position: fixed;
      inset: 0;
      z-index: 99999;
      background: radial-gradient(circle at 50% 45%, #42101F 0%, #240613 60%, #15020B 100%);
      display: flex;
      align-items: center;
      justify-content: center;
      overflow-y: auto;
      overflow-x: hidden;
      padding: 24px 16px;
      transition: opacity 0.85s cubic-bezier(0.16, 1, 0.3, 1), transform 0.85s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.85s;
    }

    .envelope-entrance-overlay.envelope-dismissed {
      opacity: 0;
      visibility: hidden;
      transform: scale(1.06);
      pointer-events: none;
    }

    .envelope-intro-wrapper {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      width: 100%;
      max-width: 440px;
      position: relative;
      z-index: 10;
    }

    .envelope-hint-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(61, 16, 28, 0.95);
      border: 1px solid var(--color-border-gold-strong);
      color: var(--color-gold-light);
      padding: 7px 22px;
      border-radius: 9999px;
      font-family: var(--font-devanagari);
      font-size: 13.5px;
      letter-spacing: 2px;
      text-transform: uppercase;
      font-weight: 700;
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.6);
      margin-bottom: 12px;
    }

    .envelope-3d-scene {
      perspective: 1200px;
      width: 100%;
      display: flex;
      justify-content: center;
      position: relative;
    }

    .vintage-envelope {
      position: relative;
      width: 100%;
      max-width: 390px;
      min-height: 548px;
      height: auto;
      background: #FAF5EA linear-gradient(155deg, #FFFDF9 0%, #F6EEE0 50%, #ECDCC8 100%);
      border-radius: 20px;
      box-shadow: 
        0 30px 80px rgba(0, 0, 0, 0.95), 
        0 0 60px rgba(100, 29, 45, 0.35), 
        inset 0 0 0 1px rgba(197, 161, 91, 0.6),
        inset 0 0 0 5px rgba(250, 245, 234, 0.9),
        inset 0 0 0 7px rgba(197, 161, 91, 0.35);
      overflow: hidden;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: flex-start;
      padding: 24px 20px 44px;
      box-sizing: border-box;
      transition: transform 0.4s ease, box-shadow 0.4s ease;
    }

    @media (max-width: 420px) {
      .envelope-hint-badge {
        font-size: 10.5px;
        letter-spacing: 0.8px;
        padding: 7px 14px;
        max-width: 100%;
        text-align: center;
        line-height: 1.45;
      }

      .vintage-envelope {
        min-height: 500px;
        padding: 18px 16px 52px;
      }
    }

    /* Corner Accents */
    .envelope-corner-ornament {
      position: absolute;
      width: 44px;
      height: 44px;
      opacity: 0.75;
      pointer-events: none;
      z-index: 3;
    }

    .corner-tl { top: 12px; left: 12px; border-top: 2px solid var(--color-gold); border-left: 2px solid var(--color-gold); border-top-left-radius: 12px; }
    .corner-tr { top: 12px; right: 12px; border-top: 2px solid var(--color-gold); border-right: 2px solid var(--color-gold); border-top-right-radius: 12px; }
    .corner-bl { bottom: 12px; left: 12px; border-bottom: 2px solid var(--color-gold); border-left: 2px solid var(--color-gold); border-bottom-left-radius: 12px; }
    .corner-br { bottom: 12px; right: 12px; border-bottom: 2px solid var(--color-gold); border-right: 2px solid var(--color-gold); border-bottom-right-radius: 12px; }

    .envelope-floral-bottom {
      position: absolute;
      bottom: -8px;
      right: -8px;
      width: 165px;
      opacity: 0.78;
      pointer-events: none;
      z-index: 2;
    }

    @media (max-width: 420px) {
      .envelope-floral-bottom {
        width: 135px;
        opacity: 0.65;
      }
    }

    .envelope-floral-bottom img {
      width: 100%;
      height: auto;
      filter: drop-shadow(0 4px 10px rgba(0,0,0,0.15));
    }

    /* Envelope Face Typography */
    .envelope-face-content {
      position: relative;
      z-index: 4;
      margin-top: 232px;
      text-align: center;
      color: #2E0B1B;
      width: 100%;
    }

    @media (max-width: 420px) {
      .envelope-face-content {
        margin-top: 204px;
      }
    }

    .envelope-ganesh-small {
      font-family: var(--font-devanagari);
      font-size: 15px;
      font-weight: 700;
      color: #A68226;
      letter-spacing: 2px;
      margin-bottom: 4px;
    }

    .envelope-couple-names {
      font-family: var(--font-serif);
      font-size: 28px;
      font-weight: 700;
      color: #541630;
      letter-spacing: 0.5px;
      margin-bottom: 2px;
      line-height: 1.15;
    }

    .envelope-date-sub {
      font-family: var(--font-serif);
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 2px;
      text-transform: uppercase;
      color: #A68226;
      margin-bottom: 12px;
    }

    .envelope-filigree-divider {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      color: var(--color-gold);
      margin-bottom: 8px;
      font-size: 13px;
    }

    .envelope-filigree-divider .filigree-line {
      height: 1px;
      width: 44px;
      background: linear-gradient(90deg, transparent, var(--color-gold), transparent);
    }

    .envelope-invited-title {
      font-family: var(--font-devanagari);
      font-size: 20px;
      font-weight: 800;
      letter-spacing: 3px;
      color: #541630;
      text-transform: uppercase;
      margin-bottom: 4px;
    }

    .envelope-invited-caption {
      font-family: var(--font-devanagari);
      font-style: italic;
      font-size: 13px;
      color: #69564F;
      max-width: 290px;
      margin: 0 auto;
      line-height: 1.45;
    }

    /* 3D Top Triangular Envelope Flap */
    .envelope-flap-top {
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 154px;
      z-index: 10;
      transform-origin: top center;
      transition: transform 0.9s cubic-bezier(0.4, 0, 0.2, 1);
      pointer-events: none;
    }

    @media (max-width: 420px) {
      .envelope-flap-top {
        height: 132px;
      }
    }

    .envelope-flap-top .flap-outer-tri {
      width: 100%;
      height: 100%;
      background: linear-gradient(180deg, #ECDCC8 0%, #F6EEE0 65%, #EDE2D1 100%);
      clip-path: polygon(0 0, 100% 0, 50% 100%);
      border-top-left-radius: 18px;
      border-top-right-radius: 18px;
      filter: drop-shadow(0 10px 16px rgba(61, 16, 28, 0.4));
      border-bottom: 1.5px solid rgba(197, 161, 91, 0.55);
    }

    /* Inside Card Sliding Up */
    .envelope-inside-card {
      position: absolute;
      top: 24px;
      left: 14px;
      right: 14px;
      height: 440px;
      background: #FFFFFF;
      border-radius: 14px;
      border: 1.5px solid var(--color-gold);
      box-shadow: 0 16px 40px rgba(0, 0, 0, 0.35);
      z-index: 5;
      opacity: 0;
      transform: translateY(30px);
      transition: transform 0.9s cubic-bezier(0.2, 0.8, 0.2, 1), opacity 0.6s ease;
      pointer-events: none;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      text-align: center;
      padding: 30px 20px;
      box-sizing: border-box;
    }

    .inside-card-border {
      border: 1px solid rgba(197, 161, 91, 0.4);
      border-radius: 10px;
      padding: 24px 16px;
      width: 100%;
      height: 100%;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      background: radial-gradient(circle at center, #FFFFFF 0%, #FAF5EA 100%);
    }

    .inside-card-invoc {
      font-family: var(--font-devanagari);
      font-size: 15px;
      font-weight: 700;
      color: #A68226;
      margin-bottom: 6px;
    }

    .inside-card-title {
      font-family: var(--font-devanagari);
      font-size: 16px;
      letter-spacing: 2px;
      color: #541630;
      text-transform: uppercase;
      font-weight: 700;
      margin-bottom: 8px;
    }

    .inside-card-names {
      font-family: var(--font-serif);
      font-size: 26px;
      font-weight: 700;
      color: #380C1C;
      margin-bottom: 4px;
    }

    .inside-card-date {
      font-family: var(--font-devanagari);
      font-size: 14px;
      letter-spacing: 1.5px;
      color: #A68226;
      font-weight: 700;
      margin-bottom: 4px;
    }

    .inside-card-church {
      font-size: 12.5px;
      color: #69564F;
    }

    /* 3D Wax Seal Positioned at Flap Apex */
    .vintage-wax-seal {
      position: absolute;
      top: 116px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 25;
      width: 72px;
      height: 72px;
      border-radius: 50%;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.3s ease;
      user-select: none;
    }

    @media (max-width: 420px) {
      .vintage-wax-seal {
        top: 96px;
        width: 64px;
        height: 64px;
      }
    }

    .vintage-wax-seal:hover {
      transform: translateX(-50%) scale(1.08);
    }

    .wax-seal-outer-rim {
      width: 100%;
      height: 100%;
      border-radius: 49% 51% 52% 48% / 51% 49% 51% 49%;
      background: radial-gradient(circle at 35% 32%, #A32840 0%, #7D1B2E 35%, #520F1D 70%, #300610 100%);
      box-shadow: inset 2.5px 2.5px 6px rgba(255, 255, 255, 0.45), inset -3.5px -3.5px 7px rgba(0, 0, 0, 0.75), 0 10px 28px rgba(0, 0, 0, 0.7), 0 0 25px rgba(100, 29, 45, 0.6);
      border: 2px solid rgba(226, 204, 160, 0.3);
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
    }

    .wax-seal-inner-emboss {
      width: 50px;
      height: 50px;
      border-radius: 50%;
      border: 1.5px dashed rgba(226, 204, 160, 0.6);
      background: radial-gradient(circle at 40% 40%, rgba(100, 29, 45, 0.85) 0%, rgba(61, 16, 28, 0.95) 100%);
      box-shadow: inset 1px 1px 3px rgba(0, 0, 0, 0.6), 0 1px 2px rgba(255, 255, 255, 0.2);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
    }

    .wax-seal-crest-crown {
      font-size: 13px;
      color: var(--color-gold);
      line-height: 1;
      margin-bottom: -2px;
      filter: drop-shadow(0 1px 2px rgba(0, 0, 0, 0.8));
    }

    .wax-seal-monogram {
      font-family: var(--font-devanagari);
      font-size: 13px;
      font-weight: 700;
      color: var(--color-gold-light);
      letter-spacing: 0.5px;
      text-shadow: 0 1px 3px rgba(0, 0, 0, 0.9);
    }

    .wax-seal-ping {
      position: absolute;
      inset: -6px;
      border-radius: 50%;
      border: 2px solid var(--color-gold-light);
      opacity: 0.6;
      animation: waxPing 2.4s cubic-bezier(0, 0, 0.2, 1) infinite;
      pointer-events: none;
    }

    @keyframes waxPing {
      0% { transform: scale(0.9); opacity: 0.8; }
      80%, 100% { transform: scale(1.4); opacity: 0; }
    }

    .wax-seal-tooltip {
      position: absolute;
      bottom: -32px;
      left: 50%;
      transform: translateX(-50%);
      background: rgba(49, 11, 23, 0.95);
      border: 1px solid var(--color-gold);
      color: var(--color-gold-light);
      padding: 3px 12px;
      border-radius: 999px;
      font-size: 11px;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      white-space: nowrap;
      pointer-events: none;
      box-shadow: 0 4px 12px rgba(0,0,0,0.5);
      font-weight: 600;
    }

    /* Unsealed 3D Animation States */
    .envelope-3d-scene.unsealed .envelope-flap-top {
      transform: rotateX(180deg);
      z-index: 1;
    }

    .envelope-3d-scene.unsealed .envelope-flap-top .flap-outer-tri {
      background: linear-gradient(180deg, #DED0BC 0%, #ECDCC8 100%);
      filter: drop-shadow(0 -6px 12px rgba(61, 16, 28, 0.3));
    }

    .envelope-3d-scene.unsealed .vintage-wax-seal {
      animation: waxCrackBreak 0.7s forwards cubic-bezier(0.2, 0.8, 0.2, 1);
      pointer-events: none;
    }

    @keyframes waxCrackBreak {
      0% { transform: translateX(-50%) scale(1); opacity: 1; }
      40% { transform: translateX(-50%) scale(1.22); filter: brightness(1.4); }
      100% { transform: translateX(-50%) scale(1.4) translateY(-20px); opacity: 0; visibility: hidden; }
    }

    .envelope-3d-scene.unsealed .envelope-inside-card {
      opacity: 1;
      transform: translateY(-20px);
      z-index: 15;
    }

    /* ==========================================================================
       3. RESTORED LUXURY HERO COVER (Couple Photo & Royal Crest)
       ========================================================================== */
    .hero-website-cover {
      min-height: clamp(640px, 100vh, 960px);
      position: relative;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 72px 20px 60px 20px;
      background: radial-gradient(circle at 50% 40%, #3E1024 0%, #240613 60%, #16020A 100%);
      overflow: hidden;
      text-align: center;
    }

    .hero-bg-media {
      position: absolute;
      inset: 0;
      z-index: 1;
      opacity: 0.36;
      pointer-events: none;
    }

    .hero-bg-media img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 25%;
      filter: blur(1.5px);
    }

    .hero-cover-container {
      position: relative;
      z-index: 3;
      width: 100%;
      max-width: 820px;
      margin: 0 auto;
      text-align: center;
      background: rgba(34, 6, 19, 0.86);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid var(--color-border-gold);
      border-radius: 32px;
      padding: 48px 36px 42px;
      box-shadow: 0 30px 80px rgba(0, 0, 0, 0.85), 0 0 60px rgba(100, 29, 45, 0.4);
    }

    @media (max-width: 640px) {
      .hero-website-cover {
        padding: 40px 14px;
      }

      .hero-cover-container {
        padding: 32px 14px 28px;
        border-radius: 22px;
      }
    }

    .hero-crest-badge {
      width: 92px;
      height: 92px;
      margin: 0 auto 14px;
      border-radius: 50%;
      filter: drop-shadow(0 6px 20px rgba(0, 0, 0, 0.55));
    }

    .hero-invoc-mr {
      font-family: var(--font-devanagari);
      font-size: clamp(1.25rem, 2.6vw, 1.65rem);
      font-weight: 700;
      color: var(--color-gold-light);
      letter-spacing: 2px;
      margin-bottom: 4px;
      text-shadow: 0 2px 10px rgba(0, 0, 0, 0.5);
    }

    .hero-auspicious-mr {
      font-family: var(--font-devanagari);
      font-size: clamp(1.4rem, 3.2vw, 2.1rem);
      font-weight: 700;
      color: var(--color-gold);
      letter-spacing: 2px;
      margin-bottom: 12px;
    }

    .hero-couple-title {
      font-family: var(--font-serif);
      font-size: clamp(2.6rem, 7vw, 5rem);
      font-weight: 700;
      line-height: 1.08;
      letter-spacing: 1px;
      margin: 6px 0 10px;
      color: #FFFFFF;
      text-shadow: 0 2px 15px rgba(0, 0, 0, 0.6);
    }

    .hero-couple-title span.amp {
      font-family: var(--font-serif);
      font-style: italic;
      color: var(--color-gold);
      margin: 0 8px;
    }

    .hero-tagline {
      font-family: var(--font-serif);
      font-style: italic;
      font-size: clamp(0.95rem, 2vw, 1.2rem);
      color: var(--color-text-secondary);
      margin-bottom: 22px;
    }

    .hero-date-venue-capsule {
      display: inline-flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      gap: 8px;
      background: rgba(25, 5, 12, 0.85);
      border: 1px solid var(--color-border-gold);
      padding: 9px 20px;
      border-radius: 9999px;
      font-size: clamp(0.78rem, 2.2vw, 0.88rem);
      letter-spacing: 0.8px;
      font-weight: 600;
      color: var(--color-gold-light);
      margin: 0 auto 26px;
      max-width: 100%;
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
    }

    /* Live Countdown with Pure Hindi */
    .countdown-wrap {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
      margin: 0 auto 32px auto;
      max-width: 480px;
      width: 100%;
    }

    @media (max-width: 480px) {
      .countdown-wrap {
        gap: 6px;
      }
    }

    .countdown-card {
      background: var(--card-gradient);
      border: 1px solid var(--color-border-gold);
      border-radius: 12px;
      padding: clamp(10px, 2.5vw, 14px) 4px;
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.4);
      min-width: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
    }

    .countdown-val {
      font-family: 'Cinzel', 'Playfair Display', 'DM Sans', Georgia, serif;
      font-size: clamp(1.35rem, 4.2vw, 2.45rem);
      color: var(--color-gold-light);
      font-weight: 700;
      line-height: 1.1;
      margin-bottom: 4px;
      font-variant-numeric: lining-nums tabular-nums;
      -webkit-font-feature-settings: "lnum" 1, "tnum" 1, "calt" 0, "liga" 0;
      font-feature-settings: "lnum" 1, "tnum" 1, "calt" 0, "liga" 0;
      letter-spacing: 0.5px;
      display: block;
      text-align: center;
    }

    .countdown-lbl {
      font-size: clamp(0.48rem, 1.55vw, 0.68rem);
      letter-spacing: clamp(0.1px, 0.2vw, 1.3px);
      text-transform: uppercase;
      color: var(--color-text-muted);
      font-weight: 500;
      white-space: nowrap;
    }

    /* ==========================================================================
       4. DEVOTIONAL GANESH BLESSING SECTION (Sanskrit & Pure Hindi)
       ========================================================================== */
    .ganesh-section {
      background: linear-gradient(180deg, #16020A 0%, #240614 50%, #1A030E 100%);
      border-top: 1px solid var(--color-border-gold);
      border-bottom: 1px solid var(--color-border-gold);
      text-align: center;
    }

    .ganesh-card {
      max-width: 740px;
      margin: 0 auto;
      background: var(--card-gradient);
      border: 1px solid var(--color-border-gold);
      border-radius: 20px;
      padding: 44px 28px;
      box-shadow: 0 15px 40px rgba(0, 0, 0, 0.5), 0 0 25px rgba(212, 175, 55, 0.08);
      position: relative;
    }

    .ganesh-icon-row {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 20px;
      margin-bottom: 20px;
    }

    .ganesh-diya {
      width: 42px;
      height: 42px;
      border-radius: 10px;
      object-fit: cover;
      border: 1px solid rgba(212, 175, 55, 0.35);
      filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.5));
    }

    .ganesh-main-img {
      width: 92px;
      height: 104px;
      border-radius: 16px;
      object-fit: cover;
      border: 1.5px solid var(--color-border-gold-strong);
      box-shadow: 0 10px 28px rgba(0, 0, 0, 0.55), 0 0 20px rgba(212, 175, 55, 0.15);
    }

    .ganesh-shloka {
      font-family: var(--font-devanagari);
      font-size: clamp(1.1rem, 2.5vw, 1.45rem);
      color: var(--color-gold-light);
      line-height: 1.6;
      font-weight: 600;
      margin-bottom: 14px;
    }

    .ganesh-meaning {
      font-family: var(--font-devanagari);
      font-size: clamp(0.92rem, 1.8vw, 1.05rem);
      color: var(--color-text-secondary);
      line-height: 1.65;
      max-width: 620px;
      margin: 0 auto;
    }

    /* ==========================================================================
       5. SLIDER SYSTEM (Reusable, Responsive, Touch-Enabled)
       ========================================================================== */
    .slider-container {
      position: relative;
      width: 100%;
      margin: 0 auto;
    }

    .slider-viewport {
      overflow: hidden;
      width: 100%;
      position: relative;
      border-radius: 16px;
      padding: 12px 2px;
    }

    .slider-track {
      display: flex;
      transition: transform 0.5s cubic-bezier(0.25, 1, 0.5, 1);
      will-change: transform;
      gap: 20px;
      cursor: grab;
    }

    .slider-track.dragging {
      cursor: grabbing;
    }

    .slider-track img {
      -webkit-user-drag: none;
      user-select: none;
    }

    .slider-slide {
      flex: 0 0 100%;
      box-sizing: border-box;
      user-select: none;
    }

    @media (min-width: 640px) {
      .slider-slide {
        flex: 0 0 calc(50% - 10px);
      }
    }

    @media (min-width: 1024px) {
      .slider-slide {
        flex: 0 0 calc(33.333% - 13.333px);
      }
    }

    /* ==========================================================================
       6. SLIDER 1: A TIMELESS ROMANCE | हमारी प्रेमकथा
       ========================================================================== */
    .story-card {
      background: var(--card-gradient);
      border: 1px solid var(--color-border-gold);
      border-radius: 16px;
      overflow: hidden;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
      transition: transform 0.35s ease, border-color 0.35s ease, box-shadow 0.35s ease;
      height: 100%;
      display: flex;
      flex-direction: column;
    }

    .story-card:hover {
      transform: translateY(-5px);
      border-color: var(--color-gold);
      box-shadow: 0 16px 40px rgba(0, 0, 0, 0.6), 0 0 20px rgba(212, 175, 55, 0.15);
    }

    .story-img-wrap {
      width: 100%;
      height: 230px;
      position: relative;
      overflow: hidden;
    }

    .story-img-wrap img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.6s ease;
    }

    .story-card:hover .story-img-wrap img {
      transform: scale(1.06);
    }

    .story-badge {
      position: absolute;
      top: 14px;
      left: 14px;
      background: rgba(34, 6, 19, 0.85);
      backdrop-filter: blur(6px);
      border: 1px solid var(--color-border-gold);
      border-radius: 999px;
      padding: 4px 12px;
      font-size: 0.72rem;
      color: var(--color-gold-light);
      font-weight: 600;
      letter-spacing: 1px;
    }

    .story-content {
      padding: 24px;
      flex: 1;
      display: flex;
      flex-direction: column;
    }

    .story-chapter-title-en {
      font-family: var(--font-serif);
      font-size: 1.35rem;
      color: var(--color-text-primary);
      margin-bottom: 4px;
      font-weight: 600;
    }

    .story-chapter-title-hi {
      font-family: var(--font-devanagari);
      font-size: 1.05rem;
      color: var(--color-gold-light);
      margin-bottom: 12px;
      font-weight: 500;
    }

    .story-desc {
      font-size: 0.9rem;
      color: var(--color-text-secondary);
      line-height: 1.6;
      flex: 1;
    }

    /* ==========================================================================
       7. SLIDER 2: SACRED TRADITIONS | हमारे मांगलिक संस्कार (Full Hindi & Sanskrit)
       ========================================================================== */
    .ritual-card {
      background: var(--card-gradient);
      border: 1px solid var(--color-border-gold);
      border-radius: 16px;
      padding: 26px 22px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
      transition: transform 0.35s ease, border-color 0.35s ease;
      height: 100%;
      display: flex;
      flex-direction: column;
      position: relative;
    }

    .ritual-card:hover {
      transform: translateY(-5px);
      border-color: var(--color-gold);
      box-shadow: 0 16px 40px rgba(0, 0, 0, 0.6), 0 0 20px rgba(212, 175, 55, 0.15);
    }

    .ritual-header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 18px;
    }

    .ritual-step-badge {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      background: rgba(212, 175, 55, 0.12);
      border: 1px solid var(--color-gold);
      color: var(--color-gold-light);
      font-family: var(--font-serif);
      font-size: 0.95rem;
      font-weight: 700;
    }

    .ritual-icon-img {
      width: 48px;
      height: 48px;
      border-radius: 50%;
      object-fit: cover;
      border: 1.5px solid var(--color-border-gold);
      background: rgba(22, 2, 10, 0.8);
      padding: 2px;
      filter: drop-shadow(0 0 8px rgba(212, 175, 55, 0.28));
    }

    .ritual-title-hi {
      font-family: var(--font-devanagari);
      font-size: 1.3rem;
      color: var(--color-gold-light);
      margin-bottom: 4px;
      font-weight: 700;
      line-height: 1.3;
    }

    .ritual-title-en {
      font-size: 0.8rem;
      letter-spacing: 1px;
      text-transform: uppercase;
      color: var(--color-text-muted);
      margin-bottom: 14px;
      font-weight: 500;
    }

    .ritual-desc-hi {
      font-family: var(--font-devanagari);
      font-size: 0.92rem;
      color: var(--color-text-secondary);
      line-height: 1.65;
      flex: 1;
    }

    /* ==========================================================================
       8. SLIDER 3: ITINERARY & TIMELINE | विवाह कार्यक्रम पत्रिका
       ========================================================================== */
    .schedule-card {
      background: var(--card-gradient);
      border: 1px solid var(--color-border-gold);
      border-radius: 16px;
      padding: 26px 22px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
      transition: transform 0.35s ease, border-color 0.35s ease;
      height: 100%;
      display: flex;
      flex-direction: column;
    }

    .schedule-card:hover {
      transform: translateY(-5px);
      border-color: var(--color-gold);
    }

    .schedule-time-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(212, 175, 55, 0.14);
      border: 1px solid var(--color-gold);
      border-radius: 999px;
      padding: 5px 14px;
      color: var(--color-gold-light);
      font-size: 0.84rem;
      font-weight: 600;
      margin-bottom: 16px;
      align-self: flex-start;
      letter-spacing: 0.5px;
    }

    .schedule-title-hi {
      font-family: var(--font-devanagari);
      font-size: 1.25rem;
      color: #FFFFFF;
      margin-bottom: 4px;
      font-weight: 600;
    }

    .schedule-title-en {
      font-size: 0.82rem;
      color: var(--color-gold-light);
      letter-spacing: 1px;
      text-transform: uppercase;
      margin-bottom: 12px;
    }

    .schedule-desc {
      font-family: var(--font-devanagari);
      font-size: 0.9rem;
      color: var(--color-text-secondary);
      line-height: 1.6;
      margin-bottom: 16px;
      flex: 1;
    }

    .schedule-venue {
      font-size: 0.82rem;
      color: var(--color-text-muted);
      display: flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 18px;
    }

    .schedule-cal-btn {
      width: 100%;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 10px;
      background: rgba(212, 175, 55, 0.08);
      border: 1px solid var(--color-border-gold);
      border-radius: 8px;
      color: var(--color-gold-light);
      font-size: 0.82rem;
      font-weight: 500;
      transition: all 0.3s ease;
    }

    .schedule-cal-btn:hover {
      background: var(--gold-gradient);
      color: var(--color-text-dark);
      border-color: var(--color-gold-light);
    }

    /* ==========================================================================
       9. SLIDER 4: ATTIRE & STYLING GUIDE | पारंपरिक परिधान निर्देशिका
       ========================================================================== */
    .attire-card {
      background: var(--card-gradient);
      border: 1px solid var(--color-border-gold);
      border-radius: 16px;
      padding: 26px 22px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
      transition: transform 0.35s ease, border-color 0.35s ease;
      height: 100%;
      display: flex;
      flex-direction: column;
    }

    .attire-card:hover {
      transform: translateY(-5px);
      border-color: var(--color-gold);
    }

    .attire-tag {
      display: inline-block;
      font-size: 0.72rem;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      color: var(--color-gold-light);
      background: rgba(212, 175, 55, 0.12);
      border: 1px solid var(--color-border-gold);
      border-radius: 999px;
      padding: 4px 12px;
      margin-bottom: 14px;
      align-self: flex-start;
      font-weight: 600;
    }

    .attire-title-hi {
      font-family: var(--font-devanagari);
      font-size: 1.25rem;
      color: #FFFFFF;
      margin-bottom: 4px;
      font-weight: 600;
    }

    .attire-title-en {
      font-size: 0.82rem;
      color: var(--color-gold-light);
      text-transform: uppercase;
      letter-spacing: 1px;
      margin-bottom: 12px;
    }

    .attire-desc {
      font-family: var(--font-devanagari);
      font-size: 0.9rem;
      color: var(--color-text-secondary);
      line-height: 1.6;
      margin-bottom: 16px;
      flex: 1;
    }

    .attire-elements {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: auto;
    }

    .attire-element-pill {
      font-family: var(--font-devanagari);
      font-size: 0.78rem;
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid rgba(212, 175, 55, 0.2);
      border-radius: 6px;
      padding: 4px 10px;
      color: var(--color-text-secondary);
    }

    /* ==========================================================================
       10. PHOTO MOMENTS & LIGHTBOX MODAL
       ========================================================================== */
    .gallery-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
      gap: 16px;
    }

    @media (max-width: 600px) {
      .gallery-grid {
        grid-template-columns: repeat(2, 1fr);
        gap: 10px;
      }
    }

    .gallery-item {
      position: relative;
      border-radius: 12px;
      overflow: hidden;
      border: 1px solid var(--color-border-gold);
      cursor: pointer;
      aspect-ratio: 4/5;
      background: #16020A;
    }

    .gallery-item img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.5s ease;
    }

    .gallery-item:hover img {
      transform: scale(1.06);
    }

    .gallery-hover-overlay {
      position: absolute;
      inset: 0;
      background: linear-gradient(to top, rgba(34, 6, 19, 0.85) 0%, transparent 60%);
      opacity: 0;
      transition: opacity 0.3s ease;
      display: flex;
      align-items: flex-end;
      padding: 16px;
    }

    .gallery-item:hover .gallery-hover-overlay {
      opacity: 1;
    }

    .gallery-caption-text {
      color: var(--color-gold-light);
      font-family: var(--font-serif);
      font-size: 1.05rem;
      font-weight: 600;
    }

    /* Lightbox Modal */
    .lightbox-modal {
      position: fixed;
      inset: 0;
      z-index: 100000;
      background: rgba(18, 3, 10, 0.94);
      backdrop-filter: blur(12px);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 24px;
    }

    .lightbox-modal.active {
      display: flex;
    }

    .lightbox-img-wrap {
      max-width: 900px;
      max-height: 85vh;
      position: relative;
      text-align: center;
    }

    .lightbox-img-wrap img {
      max-width: 100%;
      max-height: 75vh;
      border-radius: 8px;
      border: 1px solid var(--color-gold);
      box-shadow: 0 15px 50px rgba(0, 0, 0, 0.8);
      margin: 0 auto;
    }

    .lightbox-caption {
      margin-top: 14px;
      font-family: var(--font-serif);
      font-size: 1.2rem;
      color: var(--color-gold-light);
    }

    .lightbox-close-btn {
      position: absolute;
      top: 24px;
      right: 24px;
      color: #FFFFFF;
      font-size: 32px;
      cursor: pointer;
      width: 44px;
      height: 44px;
      display: flex;
      align-items: center;
      justify-content: center;
      border-radius: 50%;
      background: rgba(50, 12, 28, 0.7);
      border: 1px solid var(--color-border-gold);
    }

    /* ==========================================================================
       11. VENUE & DIRECTIONS SECTION
       ========================================================================== */
    .venue-card {
      max-width: 820px;
      margin: 0 auto;
      background: var(--card-gradient);
      border: 1px solid var(--color-border-gold);
      border-radius: 20px;
      overflow: hidden;
      box-shadow: 0 15px 40px rgba(0, 0, 0, 0.5);
    }

    .venue-img-wrap {
      width: 100%;
      height: 300px;
      position: relative;
      overflow: hidden;
    }

    .venue-img-wrap img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 45%;
      transform: scale(1.04);
    }

    .venue-content {
      padding: 36px 28px;
      text-align: center;
    }

    .venue-name {
      font-family: var(--font-serif);
      font-size: clamp(1.8rem, 3.5vw, 2.4rem);
      color: #FFFFFF;
      margin-bottom: 6px;
    }

    .venue-addr {
      font-size: 1rem;
      color: var(--color-gold-light);
      margin-bottom: 24px;
    }

    .venue-actions {
      display: flex;
      justify-content: center;
      gap: 14px;
      flex-wrap: wrap;
    }

    /* ==========================================================================
       12. CLOSING FINALE & FOOTER
       ========================================================================== */
    .closing-section {
      text-align: center;
      padding: 90px 20px 40px 20px;
      background: radial-gradient(circle at center top, #2C091A 0%, #16020A 100%);
      border-top: 1px solid var(--color-border-gold);
    }

    .closing-ganesh {
      width: 66px;
      height: 76px;
      margin: 0 auto 16px auto;
      border-radius: 14px;
      object-fit: cover;
      border: 1px solid var(--color-border-gold);
      box-shadow: 0 8px 22px rgba(0, 0, 0, 0.5);
    }

    .closing-shubhmangal {
      font-family: var(--font-devanagari);
      font-size: clamp(2rem, 5vw, 3.4rem);
      color: var(--color-gold-light);
      margin-bottom: 12px;
      font-weight: 700;
      letter-spacing: 2px;
    }

    .closing-names {
      font-family: var(--font-serif);
      font-size: clamp(1.8rem, 4vw, 2.8rem);
      color: #FFFFFF;
      margin-bottom: 14px;
      font-weight: 600;
    }

    .closing-msg {
      font-family: var(--font-devanagari);
      font-size: 1.05rem;
      color: var(--color-text-secondary);
      max-width: 660px;
      margin: 0 auto 32px auto;
      line-height: 1.65;
    }

    .closing-buttons {
      display: flex;
      justify-content: center;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 40px;
    }

    .footer-bottom {
      border-top: 1px solid rgba(212, 175, 55, 0.15);
      padding-top: 24px;
      font-size: 0.8rem;
      color: var(--color-text-muted);
    }

    /* Toast Notification */
    .toast-msg {
      position: fixed;
      bottom: 24px;
      left: 50%;
      transform: translateX(-50%) translateY(100px);
      background: rgba(34, 6, 19, 0.95);
      border: 1px solid var(--color-gold);
      color: var(--color-gold-light);
      padding: 12px 24px;
      border-radius: 999px;
      font-size: 0.88rem;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
      z-index: 1000000;
      opacity: 0;
      transition: all 0.35s ease;
      pointer-events: none;
    }

    .toast-msg.show {
      transform: translateX(-50%) translateY(0);
      opacity: 1;
    }
  </style>
</head>

<body>

  <!-- ==========================================================================
       1. 3D VINTAGE ENVELOPE (Pure Hindi & Sanskrit)
       ========================================================================== -->
  <div id="envelopeEntranceOverlay" class="envelope-entrance-overlay">
    <div class="envelope-intro-wrapper">
      
      <!-- Top Hint Badge with Pure Hindi -->
      <div class="envelope-hint-badge">
        ✦ ॥ शुभ विवाह निमंत्रण ॥ • Special Wedding Invitation ✦
      </div>

      <!-- 3D Envelope Scene -->
      <div class="envelope-3d-scene" id="envelopeScene">
        <div class="vintage-envelope" id="vintageEnvelope">
          
          <!-- Corner Accents -->
          <div class="envelope-corner-ornament corner-tl"></div>
          <div class="envelope-corner-ornament corner-tr"></div>
          <div class="envelope-corner-ornament corner-bl"></div>
          <div class="envelope-corner-ornament corner-br"></div>

          <!-- Floral Bottom Vignette -->
          <div class="envelope-floral-bottom">
            <img src="images/rose_bottom_clean.png" alt="पुष्प सज्जा" onerror="this.style.display='none'">
          </div>

          <!-- Envelope Face Content (Pure Hindi & Sanskrit) -->
          <div class="envelope-face-content">
            <div class="envelope-ganesh-small">॥ श्री गणेशाय नमः ॥</div>
            <div class="envelope-couple-names">Kasandra &amp; Imanule</div>
            <div class="envelope-date-sub">Saturday, October 19, 2027 • The White Church</div>

            <div class="envelope-filigree-divider">
              <span class="filigree-line"></span>
              <span>❧ ❦ ☙</span>
              <span class="filigree-line"></span>
            </div>

            <div class="envelope-invited-title">विवाह निमंत्रण पत्रिका</div>
            <p class="envelope-invited-caption">
              भगवान श्री गणेश और पूज्य कुलदेवता के पावन आशीर्वाद से, हम आपको सपरिवार सादर आमंत्रित करते हैं।
            </p>
          </div>

          <!-- Inside Letter Card (Slides Up on Unseal) -->
          <div class="envelope-inside-card" id="envelopeInsideCard">
            <div class="inside-card-border">
              <div class="inside-card-invoc">॥ श्री गणेशाय नमः ॥</div>
              <div class="inside-card-title">॥ सहर्ष निमंत्रण ॥</div>
              <p class="inside-card-names">Kasandra &amp; Imanule</p>
              <div class="inside-card-date">शनिवार, 19 अक्टूबर 2027</div>
              <p class="inside-card-church">The White Church • 125 Rd</p>
              <div style="color: var(--color-gold); font-size: 13px; letter-spacing: 5px; margin-top: 10px;">✦ ✦ ✦</div>
            </div>
          </div>

          <!-- 3D Top Triangular Envelope Flap -->
          <div class="envelope-flap-top" id="envelopeFlapTop">
            <div class="flap-outer-tri"></div>
          </div>

          <!-- 3D Wax Seal Positioned at Flap Apex -->
          <div class="vintage-wax-seal" id="vintageWaxSeal" role="button" tabindex="0" title="निमंत्रण खोलने के लिए स्पर्श करें">
            <div class="wax-seal-outer-rim">
              <div class="wax-seal-inner-emboss">
                <span class="wax-seal-crest-crown">♔</span>
                <span class="wax-seal-monogram">॥ श्री ॥</span>
              </div>
            </div>
            <div class="wax-seal-ping"></div>
            <div class="wax-seal-tooltip">
              <span>स्पर्श करें • Tap to Open</span>
            </div>
          </div>

        </div>
      </div>

      <!-- Bottom Envelope Actions Bar -->
      <div style="text-align: center; margin-top: 18px; display: flex; flex-direction: column; align-items: center; gap: 8px; width: 100%;">
        <button type="button" class="btn-gold" id="btnEnvelopeOpen">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0;">
            <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
            <polyline points="22,6 12,13 2,6"></polyline>
          </svg>
          <span>निमंत्रण पत्रिका खोलें • Open Invitation</span>
        </button>
        <button type="button" class="btn-outline-gold" style="padding: 8px 20px; font-size: 0.8rem;" id="btnEnvelopeSkip">
          सीधे वेबसाइट पर जाएं • Skip to Website &rarr;
        </button>
      </div>

    </div>
  </div>

  <!-- ==========================================================================
       2. HERO SECTION (Luxury Couple Cover & Royal Crest)
       ========================================================================== -->
  <section class="hero-website-cover" id="hero">
    <!-- Couple Background Photo with ambient luxury overlay -->
    <div class="hero-bg-media">
      <img src="images/hero_couple.jpg" alt="Kasandra &amp; Imanule">
    </div>

    <div class="hero-cover-container">
      <!-- Royal Gold Wedding Crest Badge -->
      <div class="hero-crest-badge">
        <img src="images/wedding_crest.svg" alt="Royal Crest" style="width: 100%; height: 100%;">
      </div>

      <div class="hero-invoc-mr">॥ श्री गणेशाय नमः ॥</div>
      <div class="hero-auspicious-mr">॥ शुभ विवाह ॥</div>
      
      <h1 class="hero-couple-title">
        Kasandra <span class="amp">&amp;</span> Imanule
      </h1>
      <div class="hero-tagline">Two families, one beautiful beginning. • दो आत्माओं का पावन मिलन</div>

      <div class="hero-date-venue-capsule">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="color: var(--color-gold); flex-shrink: 0;">
          <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
          <line x1="16" y1="2" x2="16" y2="6"></line>
          <line x1="8" y1="2" x2="8" y2="6"></line>
          <line x1="3" y1="10" x2="21" y2="10"></line>
        </svg>
        <span>शनिवार, 19 अक्टूबर 2027 &bull; The White Church, 125 Rd</span>
      </div>

      <!-- Live Countdown with Standard Numerals -->
      <div class="countdown-wrap" id="countdown">
        <div class="countdown-card">
          <div class="countdown-val" id="cdDays">00</div>
          <div class="countdown-lbl">दिन / Days</div>
        </div>
        <div class="countdown-card">
          <div class="countdown-val" id="cdHours">00</div>
          <div class="countdown-lbl">घंटे / Hours</div>
        </div>
        <div class="countdown-card">
          <div class="countdown-val" id="cdMinutes">00</div>
          <div class="countdown-lbl">मिनट / Mins</div>
        </div>
        <div class="countdown-card">
          <div class="countdown-val" id="cdSeconds">00</div>
          <div class="countdown-lbl">सेकंड / Secs</div>
        </div>
      </div>

      <a href="#ganesh" class="btn-gold">
        मांगलिक दर्शन • Explore Celebration
      </a>
    </div>
  </section>

  <!-- ==========================================================================
       3. DEVOTIONAL GANESH BLESSING (Sanskrit Shloka & Pure Hindi)
       ========================================================================== -->
  <section class="section-wrap ganesh-section" id="ganesh">
    <div class="container">
      <div class="ganesh-card">
        <div class="ganesh-icon-row">
          <img src="images/diya.png" alt="मांगलिक दीप" class="ganesh-diya">
          <img src="images/ganesh.png" alt="श्री गणेश" class="ganesh-main-img">
          <img src="images/diya1.png" alt="मांगलिक दीप" class="ganesh-diya">
        </div>
        <div class="ganesh-shloka">
          ॥ वक्रतुण्ड महाकाय सूर्यकोटि समप्रभ ।<br>
          निर्विघ्नं कुरु मे देव सर्वकार्येषु सर्वदा ॥
        </div>
        <p class="ganesh-meaning">
          विघ्नहर्ता भगवान श्री गणेश और कुलदेवता के पावन आशीर्वाद से, तथा पूज्य माता-पिता व गुरुजनों के मंगल कृपाछत्र तले एक नए पवित्र दांपत्य जीवन का शुभारंभ होने जा रहा है। आप सभी का आत्मीय स्नेह, पावन उपस्थिति और शुभाशीर्वाद ही हमारी सच्ची संपत्ति है।
        </p>
        <div class="ornamental-divider">
          <span>✦</span>
        </div>
      </div>
    </div>
  </section>

  <!-- ==========================================================================
       4. SLIDER 1: A TIMELESS ROMANCE | हमारी प्रेमकथा
       ========================================================================== -->
  <section class="section-wrap" id="romance">
    <div class="container">
      <div class="section-header">
        <div class="section-badge">A TIMELESS ROMANCE</div>
        <h2 class="section-title">हमारी प्रेमकथा</h2>
        <div class="section-subtitle-hi">Chapters of Our Journey &amp; Sacred Union</div>
        <p class="section-subtitle-en">दो हृदयों की पावन प्रेम यात्रा — पहली दृष्टि, पवित्र संकल्प और जन्म-जन्मांतर का अटूट बंधन।</p>
        <div class="ornamental-divider"><span>✦</span></div>
      </div>

      <!-- Slider Component -->
      <div class="slider-container" id="sliderRomance">
        <div class="slider-viewport">
          <div class="slider-track">
            
            <!-- Slide 1 -->
            <div class="slider-slide">
              <div class="story-card">
                <div class="story-img-wrap">
                  <img src="images/story_met.jpg" alt="प्रथम दृष्टि एवं मधुर संवाद">
                  <div class="story-badge">CHAPTER I • Spring 2023</div>
                </div>
                <div class="story-content">
                  <div class="story-chapter-title-en">The First Encounter</div>
                  <div class="story-chapter-title-hi">प्रथम दृष्टि एवं मधुर संवाद</div>
                  <p class="story-desc">
                    एक शांत, मनोहर संध्या को दो हृदयों का प्रथम मिलन हुआ। सहज बातचीत से प्रारंभ हुआ यह सफर धीरे-धीरे अटूट विश्वास, आत्मीय मित्रता और आजीवन एक-दूसरे का संबल बनने के पावन रिश्ते में परिवर्तित हो गया।
                  </p>
                </div>
              </div>
            </div>

            <!-- Slide 2 -->
            <div class="slider-slide">
              <div class="story-card">
                <div class="story-img-wrap">
                  <img src="images/story_date.jpg" alt="मधुर सहवास एवं स्वप्नों की साझेदारी">
                  <div class="story-badge">CHAPTER II • Autumn 2024</div>
                </div>
                <div class="story-content">
                  <div class="story-chapter-title-en">Growing Together</div>
                  <div class="story-chapter-title-hi">मधुर सहवास एवं स्वप्नों की साझेदारी</div>
                  <p class="story-desc">
                    हँसते-मुस्कुराते साथ बिताए अनमोल पल, एक-दूसरे के सपनों को अपना बनाना और जीवन के प्रत्येक मोड़ पर साथी बनना। प्रेम अब मात्र भावना नहीं, अपितु दो परिवारों का परस्पर आत्मीय और पवित्र बंधन बन चुका था।
                  </p>
                </div>
              </div>
            </div>

            <!-- Slide 3 -->
            <div class="slider-slide">
              <div class="story-card">
                <div class="story-img-wrap">
                  <img src="images/story_proposal.jpg" alt="वाग्दान एवं पावन संकल्प">
                  <div class="story-badge">CHAPTER III • Winter 2025</div>
                </div>
                <div class="story-content">
                  <div class="story-chapter-title-en">The Sacred Promise</div>
                  <div class="story-chapter-title-hi">वाग्दान एवं पावन संकल्प</div>
                  <p class="story-desc">
                    तारों की छांव में एक-दूसरे का हाथ थामकर जीवनपर्यंत साथ निभाने का पावन वचन। परिवारजनों के मंगल आशीष और असीम हर्षोल्लास के साथ विवाह का पावन निश्चय संपन्न हुआ।
                  </p>
                </div>
              </div>
            </div>

            <!-- Slide 4 -->
            <div class="slider-slide">
              <div class="story-card">
                <div class="story-img-wrap">
                  <img src="images/story_forever.jpg" alt="सप्तपदी एवं जन्म-जन्मांतर का पावन बंधन">
                  <div class="story-badge">CHAPTER IV • 19 October 2027</div>
                </div>
                <div class="story-content">
                  <div class="story-chapter-title-en">Forever &amp; Beyond</div>
                  <div class="story-chapter-title-hi">सप्तपदी एवं जन्म-जन्मांतर का पावन बंधन</div>
                  <p class="story-desc">
                    पवित्र अग्नि, वैदिक मंत्रोच्चार और स्वजनों के साक्षीभाव में दो आत्माओं का एकाकार। सप्तपदी के सात पावन कदम और मंगलसूत्र के अटूट सूत्र के साथ प्रारंभ होता अनंत दांपत्य जीवन।
                  </p>
                </div>
              </div>
            </div>

          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- ==========================================================================
       5. SLIDER 2: SACRED TRADITIONS | हमारे मांगलिक संस्कार (Full Hindi & Sanskrit)
       ========================================================================== -->
  <section class="section-wrap" id="rituals" style="background: linear-gradient(180deg, #16020A 0%, #290818 50%, #1D040F 100%); border-top: 1px solid var(--color-border-gold); border-bottom: 1px solid var(--color-border-gold);">
    <div class="container">
      <div class="section-header">
        <div class="section-badge">SACRED TRADITIONS</div>
        <h2 class="section-title">हमारे मांगलिक संस्कार</h2>
        <div class="section-subtitle-hi">Celebrating Sacred Hindu Wedding Traditions &amp; Vedic Blessings</div>
        <p class="section-subtitle-en">संपूर्ण पारंपरिक हिंदू विवाह संस्कार एवं वैदिक विधि-विधान — पावन वैदिक मंत्र, मंगल अनुष्ठान और सनातन संस्कृति का दिव्य स्वरूप।</p>
        <div class="ornamental-divider"><span>✦</span></div>
      </div>

      <!-- Slider Component -->
      <div class="slider-container" id="sliderRituals">
        <div class="slider-viewport">
          <div class="slider-track">

            <!-- Ritual 1 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">1</span>
                  <img src="images/diya.png" alt="देवक स्थापना" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">देवक एवं कुलदेवता पूजन</div>
                <div class="ritual-title-en">Devak &amp; Kuldevata Sthapana</div>
                <p class="ritual-desc-hi">
                  हिन्दू विवाह का प्रथम मांगलिक अनुष्ठान। कुलदेवता, कुलस्वामिनी और पूर्वजों का सत्कारपूर्वक आह्वान कर मंडप में पवित्रता व रक्षा का आशीर्वाद स्थापित किया जाता है। आम के पत्तों, कलश, सुपारी और अक्षत से कुलदेवता की विधिवत प्रतिष्ठा की जाती है।
                </p>
              </div>
            </div>

            <!-- Ritual 2 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">2</span>
                  <img src="images/ganesh.png" alt="गणेश पूजन" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">श्री गणेश एवं मातृका पूजन</div>
                <div class="ritual-title-en">Ganesh Pujan &amp; Matrika Aradhana</div>
                <p class="ritual-desc-hi">
                  ॥ निर्विघ्नं कुरु मे देव सर्वकार्येषु सर्वदा ॥ किसी भी मंगल कार्य का प्रारंभ विघ्नहर्ता भगवान श्री गणेश और कुलमातृकाओं की आराधना से होता है, ताकि संपूर्ण विवाह संस्कार निर्विघ्न, शुभ, कल्याणकारी और मंगलमय संपन्न हो।
                </p>
              </div>
            </div>

            <!-- Ritual 3 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">3</span>
                  <img src="images/moments.png" alt="हल्दी उत्सव" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">शुभ हल्दी उत्सव (हरिद्रा लेपन)</div>
                <div class="ritual-title-en">Haldi Samarambh &amp; Ubtan</div>
                <p class="ritual-desc-hi">
                  सुगंधित पीली हल्दी, चंदन, उबटन और गुलाब जल का पावन लेप वर और वधू को लगाया जाता है। परिजनों के मंगल गीतों, हास-परिहास और उल्लास से सराबोर यह रस्म नवदंपति के जीवन में सौंदर्य, कांति, उत्तम स्वास्थ्य और सौभाग्य का संचार करती है।
                </p>
              </div>
            </div>

            <!-- Ritual 4 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">4</span>
                  <img src="images/mehandi-art.png" alt="मेहंदी उत्सव" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">शुभ मेहंदी उत्सव</div>
                <div class="ritual-title-en">Mehendi Celebration</div>
                <p class="ritual-desc-hi">
                  वधू के कोमल हाथों और पैरों पर रची गहरी लाल मेहंदी वैवाहिक जीवन के अटूट प्रेम, समृद्धि और अखंड सौभाग्य की पावन प्रतीक है। सखी-सहेलियों और परिवारजनों के संग लोकगीत, संगीत व नृत्य का आनंदमय उत्सव।
                </p>
              </div>
            </div>

            <!-- Ritual 5 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">5</span>
                  <img src="images/Rituals.png" alt="सीमांत पूजन" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">सीमांत पूजन (वर पक्ष का स्वागत)</div>
                <div class="ritual-title-en">Seemant Pujan &amp; Welcome</div>
                <p class="ritual-desc-hi">
                  विवाह स्थल पर वर और उसके परिवार के आगमन पर वधू के माता-पिता द्वारा अक्षत, पुष्प, धूप-दीप, आरती और श्रीफल (नारियल) अर्पित कर वर राजा का आत्मीय, गरिमामयी और वैदिक सत्कार किया जाता है।
                </p>
              </div>
            </div>

            <!-- Ritual 6 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">6</span>
                  <img src="images/gallery1.png" alt="वरयात्रा स्वागत" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">वरयात्रा एवं भव्य बारात स्वागत</div>
                <div class="ritual-title-en">Varat &amp; Baraat Swagat</div>
                <p class="ritual-desc-hi">
                  पारंपरिक वाद्य-वृंद, ढोल-नगाड़ों और मंगल संगीत की गूंज के साथ वर की भव्य शोभायात्रा। वधू पक्ष द्वारा द्वार पर मंगल तिलक लगाकर, अक्षत छिड़क कर और पुष्पमालाओं से वर का मंडप में भव्य प्रवेश कराया जाता है।
                </p>
              </div>
            </div>

            <!-- Ritual 7 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">7</span>
                  <img src="images/decor.png" alt="अंतरपट संस्कार" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">अंतरपट एवं शुभ विवाह मुहूर्त</div>
                <div class="ritual-title-en">Antarpat Ceremony</div>
                <p class="ritual-desc-hi">
                  वर और वधू के मध्य पवित्र रेशमी वस्त्र (अंतरपट) रखा जाता है। जब तक शुभ मंगल मुहूर्त नहीं आता, दोनों एक-दूसरे को नहीं देख सकते। यह पल उत्सुकता, भक्ति और पवित्र मर्यादा का परिचायक है।
                </p>
              </div>
            </div>

            <!-- Ritual 8 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">8</span>
                  <img src="images/jaymala.png" alt="मंगलाष्टक एवं अक्षता" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">मंगलाष्टक एवं अक्षतारोपण संस्कार</div>
                <div class="ritual-title-en">Mangalashtake &amp; Akshata</div>
                <p class="ritual-desc-hi">
                  पुरोहितों व गुरुजनों द्वारा मंगलकारी मंगलाष्टक श्लोकों का सस्वर गायन। "शुभमंगल सावधान" की गूंज के साथ अंतरपट हटाया जाता है और उपस्थित सभी स्नेहीजन अक्षत (चावल) की वर्षा कर नवदंपति को मंगल आशीष देते हैं।
                </p>
              </div>
            </div>

            <!-- Ritual 9 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">9</span>
                  <img src="images/rings.jpg" alt="जयमाला एवं कन्यादान" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">जयमाला एवं पावन कन्यादान</div>
                <div class="ritual-title-en">Jaymala &amp; Kanyadaan</div>
                <p class="ritual-desc-hi">
                  वर-वधू द्वारा एक-दूसरे को सुगंधित पुष्पमालाएं पहनाई जाती हैं। तत्पश्चात वधू के माता-पिता अपनी स्नेहमयी कन्या का हाथ वर के हाथ में सौंपकर धर्म, अर्थ और काम में सहधर्मिणी बनाने का महादान संकल्प करते हैं।
                </p>
              </div>
            </div>

            <!-- Ritual 10 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">10</span>
                  <img src="images/vivah.png" alt="सप्तपदी एवं फेरे" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">पाणिग्रहण एवं सप्तपदी (सात फेरे)</div>
                <div class="ritual-title-en">Saptapadi &amp; Seven Sacred Vows</div>
                <p class="ritual-desc-hi">
                  पवित्र अग्नि को साक्षी मानकर वर-वधू सात पवित्र कदम साथ चलते हैं और जीवनपर्यंत परस्पर प्रेम, निष्ठा, स्वास्थ्य, धन-धान्य, धर्म और कर्तव्य-पालन के सात दिव्य वचनों को निभाने का पावन संकल्प लेते हैं।
                </p>
              </div>
            </div>

            <!-- Ritual 11 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">11</span>
                  <img src="images/boy.png" alt="मंगलसूत्र एवं सिंदूर" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">मंगलसूत्र धारण एवं सिंदूर दान</div>
                <div class="ritual-title-en">Mangalsutra &amp; Sindoor</div>
                <p class="ritual-desc-hi">
                  वर द्वारा वधू के गले में काले मोतियों व सोने का पवित्र मंगलसूत्र पहनाया जाता है तथा उसकी मांग में अमिट लाल सिंदूर भरा जाता है, जो अखंड सौभाग्य, समर्पण और जीवनसंगिनी होने का सबसे पावन वैदिक प्रतीक है।
                </p>
              </div>
            </div>

            <!-- Ritual 12 -->
            <div class="slider-slide">
              <div class="ritual-card">
                <div class="ritual-header-row">
                  <span class="ritual-step-badge">12</span>
                  <img src="images/girl.png" alt="आशीर्वाद एवं गृहप्रवेश" class="ritual-icon-img">
                </div>
                <div class="ritual-title-hi">ज्येष्ठ आशीर्वाद एवं पावन गृहप्रवेश</div>
                <div class="ritual-title-en">Aashirwad &amp; Grihapravesh</div>
                <p class="ritual-desc-hi">
                  नवदंपति माता-पिता और गुरुजनों के चरण स्पर्श कर चिरंजीव वैवाहिक जीवन का आशीर्वाद लेते हैं। तत्पश्चात नववधू ससुराल की चौखट पर रखे चावल के कलश को दाहिने पैर से ढुलकाकर साक्षात लक्ष्मी स्वरूप गृहप्रवेश करती है।
                </p>
              </div>
            </div>

          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- ==========================================================================
       6. SLIDER 3: ITINERARY & TIMELINE | विवाह कार्यक्रम पत्रिका (Pure Hindi)
       ========================================================================== -->
  <section class="section-wrap" id="schedule">
    <div class="container">
      <div class="section-header">
        <div class="section-badge">ITINERARY &amp; TIMELINE</div>
        <h2 class="section-title">विवाह कार्यक्रम पत्रिका</h2>
        <div class="section-subtitle-hi">Wedding Event Schedule &amp; Sacred Muhurat</div>
        <p class="section-subtitle-en">शनिवार, 19 अक्टूबर 2027 को संपन्न होने वाले मांगलिक कार्यक्रमों की रूपरेखा।</p>
        <div class="ornamental-divider"><span>✦</span></div>
      </div>

      <!-- Slider Component -->
      <div class="slider-container" id="sliderSchedule">
        <div class="slider-viewport">
          <div class="slider-track">

            <!-- Event 1 -->
            <div class="slider-slide">
              <div class="schedule-card">
                <div class="schedule-time-badge">⏰ 09:30 AM</div>
                <div class="schedule-title-hi">सीमांत पूजन एवं स्वागत</div>
                <div class="schedule-title-en">Seemant Pujan &amp; Welcome</div>
                <p class="schedule-desc">
                  वर पक्ष और सभी सम्मानित अतिथियों का पारंपरिक आरती, अक्षत, पुष्पवृष्टि और मंगल वाद्य के साथ आत्मीय स्वागत।
                </p>
                <div class="schedule-venue">📍 Mandap Entrance, Grand Heritage</div>
                <button type="button" class="schedule-cal-btn" onclick="downloadIcs('Seemant Pujan', '20271019T093000', '20271019T103000', 'Grand Heritage Ballroom', 'Varat Swagat & Seemant Pujan')">
                  📅 कैलेंडर में जोड़ें (Add to Calendar)
                </button>
              </div>
            </div>

            <!-- Event 2 -->
            <div class="slider-slide">
              <div class="schedule-card">
                <div class="schedule-time-badge">⏰ 11:15 AM</div>
                <div class="schedule-title-hi">शुभ विवाह मुहूर्त एवं अंतरपट</div>
                <div class="schedule-title-en">Auspicious Vivah Muhurat</div>
                <p class="schedule-desc">
                  शुभ विवाह मुहूर्त, वैदिक मंगलाष्टक श्लोक गान, अंतरपट अपसारण, जयमाला एवं पावन अक्षतारोपण संस्कार।
                </p>
                <div class="schedule-venue">📍 Central Vivah Mandap, The White Church</div>
                <button type="button" class="schedule-cal-btn" onclick="downloadIcs('Vivah Muhurat', '20271019T111500', '20271019T123000', 'The White Church', 'Mangalashtake & Akshata')">
                  📅 कैलेंडर में जोड़ें (Add to Calendar)
                </button>
              </div>
            </div>

            <!-- Event 3 -->
            <div class="slider-slide">
              <div class="schedule-card">
                <div class="schedule-time-badge">⏰ 12:30 PM</div>
                <div class="schedule-title-hi">सप्तपदी एवं पावन कन्यादान</div>
                <div class="schedule-title-en">Saptapadi &amp; Sacred Vows</div>
                <p class="schedule-desc">
                  पवित्र अग्नि प्रदक्षिणा, सप्तपदी के सात फेरे, महादान कन्यादान एवं मंगलसूत्र धारण विधि।
                </p>
                <div class="schedule-venue">📍 Central Vivah Mandap</div>
                <button type="button" class="schedule-cal-btn" onclick="downloadIcs('Saptapadi Ceremony', '20271019T123000', '20271019T133000', 'The White Church', 'Saptapadi & Mangalsutra')">
                  📅 कैलेंडर में जोड़ें (Add to Calendar)
                </button>
              </div>
            </div>

            <!-- Event 4 -->
            <div class="slider-slide">
              <div class="schedule-card">
                <div class="schedule-time-badge">⏰ 01:30 PM</div>
                <div class="schedule-title-hi">पारंपरिक प्रीतिभोज (महाभोज)</div>
                <div class="schedule-title-en">Traditional Wedding Feast</div>
                <p class="schedule-desc">
                  शुद्ध सात्विक व्यंजन, पारंपरिक मिष्ठान्न, विशेष व्यंजन और सुरुचिपूर्ण पारंपरिक प्रीतिभोज।
                </p>
                <div class="schedule-venue">📍 Grand Dining Pavilion</div>
                <button type="button" class="schedule-cal-btn" onclick="downloadIcs('Traditional Feast', '20271019T133000', '20271019T150000', 'Dining Pavilion', 'Traditional Wedding Feast')">
                  📅 कैलेंडर में जोड़ें (Add to Calendar)
                </button>
              </div>
            </div>

            <!-- Event 5 -->
            <div class="slider-slide">
              <div class="schedule-card">
                <div class="schedule-time-badge">⏰ 07:00 PM</div>
                <div class="schedule-title-hi">स्वागत समारोह एवं मंगल स्नेहभोज</div>
                <div class="schedule-title-en">Swagat Samarambh (Reception)</div>
                <p class="schedule-desc">
                  नवदंपति को शुभाशीर्वाद, मधुर संगीत, आनंदोत्सव, छायाचित्रण एवं भव्य मंगल स्नेहभोज।
                </p>
                <div class="schedule-venue">📍 Royal Ballroom, Grand Heritage</div>
                <button type="button" class="schedule-cal-btn" onclick="downloadIcs('Reception Swagat Samarambh', '20271019T190000', '20271019T220000', 'Grand Heritage Ballroom', 'Wedding Reception & Dinner')">
                  📅 कैलेंडर में जोड़ें (Add to Calendar)
                </button>
              </div>
            </div>

          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- ==========================================================================
       7. SLIDER 4: ATTIRE & STYLING GUIDE | पारंपरिक परिधान निर्देशिका (Pure Hindi)
       ========================================================================== -->
  <section class="section-wrap" id="dresscode" style="background: linear-gradient(180deg, #16020A 0%, #290818 50%, #1D040F 100%); border-top: 1px solid var(--color-border-gold); border-bottom: 1px solid var(--color-border-gold);">
    <div class="container">
      <div class="section-header">
        <div class="section-badge">ATTIRE &amp; STYLING GUIDE</div>
        <h2 class="section-title">पारंपरिक परिधान निर्देशिका</h2>
        <div class="section-subtitle-hi">Traditional Wedding Dress Code &amp; Styling Guide</div>
        <p class="section-subtitle-en">पारंपरिक राजसी परिधान, आभूषणों की गरिमा एवं मांगलिक रंग-संयोजन।</p>
        <div class="ornamental-divider"><span>✦</span></div>
      </div>

      <!-- Slider Component -->
      <div class="slider-container" id="sliderDresscode">
        <div class="slider-viewport">
          <div class="slider-track">

            <!-- Card 1 -->
            <div class="slider-slide">
              <div class="attire-card">
                <span class="attire-tag">महिला परिधान • LADIES</span>
                <div class="attire-title-hi">पारंपरिक पैठणी एवं सिल्क साड़ी</div>
                <div class="attire-title-en">Paithani &amp; Pure Silk Saree</div>
                <p class="attire-desc">
                  जरी-बॉर्डर की पारंपरिक पैठणी अथवा बनारसी सिल्क साड़ी। मयूर और कमल के नक्काशीदार पल्लू के साथ परिपूर्ण पारंपरिक राजसी रूप।
                </p>
                <div class="attire-elements">
                  <span class="attire-element-pill">पैठणी साड़ी</span>
                  <span class="attire-element-pill">सिल्क साड़ी</span>
                  <span class="attire-element-pill">कमरबंध</span>
                </div>
              </div>
            </div>

            <!-- Card 2 -->
            <div class="slider-slide">
              <div class="attire-card">
                <span class="attire-tag">आभूषण • JEWELLERY</span>
                <div class="attire-title-hi">मोतियों की नथ एवं पारंपरिक आभूषण</div>
                <div class="attire-title-en">Nath &amp; Heritage Jewels</div>
                <p class="attire-desc">
                  मोतियों की पारंपरिक नथ, कोल्हापुरी साज, कंठहार, मोहनमाला और हाथों में हरी चूड़ियां — अखंड सौभाग्य और नारी गरिमा का प्रतीक।
                </p>
                <div class="attire-elements">
                  <span class="attire-element-pill">मोतियों की नथ</span>
                  <span class="attire-element-pill">कंठहार</span>
                  <span class="attire-element-pill">पारंपरिक चूड़ियां</span>
                </div>
              </div>
            </div>

            <!-- Card 3 -->
            <div class="slider-slide">
              <div class="attire-card">
                <span class="attire-tag">पुरुष परिधान • GENTLEMEN</span>
                <div class="attire-title-hi">कुर्ता, धोती एवं राजसी पगड़ी</div>
                <div class="attire-title-en">Kurta, Dhoti &amp; Royal Turban</div>
                <p class="attire-desc">
                  जरी बॉर्डर का रेशमी धोती-कुर्ता अथवा चूड़ीदार, सिल्क कुर्ता और मस्तक पर पारंपरिक राजसी पगड़ी (साफा)।
                </p>
                <div class="attire-elements">
                  <span class="attire-element-pill">सिल्क कुर्ता</span>
                  <span class="attire-element-pill">जरी धोती</span>
                  <span class="attire-element-pill">राजसी पगड़ी</span>
                </div>
              </div>
            </div>

            <!-- Card 4 -->
            <div class="slider-slide">
              <div class="attire-card">
                <span class="attire-tag">मांगलिक प्रतीक • SACRED</span>
                <div class="attire-title-hi">पवित्र मुंडावली एवं उत्तरीय दुपट्टा</div>
                <div class="attire-title-en">Mundavalya &amp; Sacred Dupatta</div>
                <p class="attire-desc">
                  विवाह मंडप में वर और वधू दोनों के मस्तक पर बांधी जाने वाली मोतियों की पवित्र मुंडावली और कंधे पर सुशोभित रेशमी उत्तरीय दुपट्टा।
                </p>
                <div class="attire-elements">
                  <span class="attire-element-pill">पवित्र मुंडावली</span>
                  <span class="attire-element-pill">रेशमी दुपट्टा</span>
                  <span class="attire-element-pill">उत्तरीय</span>
                </div>
              </div>
            </div>

          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- ==========================================================================
       8. PHOTO MOMENTS & LIGHTBOX (Pure Hindi)
       ========================================================================== -->
  <section class="section-wrap" id="moments">
    <div class="container">
      <div class="section-header">
        <div class="section-badge">CELEBRATION MOMENTS</div>
        <h2 class="section-title">मांगलिक स्मृतियाँ</h2>
        <div class="section-subtitle-hi">Festive Memories &amp; Visual Glimpses</div>
        <p class="section-subtitle-en">हल्दी, मेहंदी, सगाई और विवाह के मांगलिक पलों की सुखद स्मृतियाँ।</p>
        <div class="ornamental-divider"><span>✦</span></div>
      </div>

      <div class="gallery-grid">
        <div class="gallery-item" role="button" tabindex="0" onclick="openLightbox('images/rings.jpg', 'शुभ सगाई समारोह • वाग्दान')" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();openLightbox('images/rings.jpg', 'शुभ सगाई समारोह • वाग्दान');}">
          <img src="images/rings.jpg" alt="शुभ सगाई" loading="lazy">
          <div class="gallery-hover-overlay">
            <div class="gallery-caption-text">शुभ सगाई समारोह (वाग्दान)</div>
          </div>
        </div>

        <div class="gallery-item" role="button" tabindex="0" onclick="openLightbox('images/jaymala.png', 'वरमाला एवं मंगल बंधन • Sacred Union')" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();openLightbox('images/jaymala.png', 'वरमाला एवं मंगल बंधन • Sacred Union');}">
          <img src="images/jaymala.png" alt="वरमाला एवं मंगल बंधन" loading="lazy" style="object-position: top center;">
          <div class="gallery-hover-overlay">
            <div class="gallery-caption-text">वरमाला एवं मंगल बंधन</div>
          </div>
        </div>

        <div class="gallery-item" role="button" tabindex="0" onclick="openLightbox('images/mehandi.png', 'शुभ मेहंदी • Henna Blessings')" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();openLightbox('images/mehandi.png', 'शुभ मेहंदी • Henna Blessings');}">
          <img src="images/mehandi.png" alt="शुभ मेहंदी" loading="lazy">
          <div class="gallery-hover-overlay">
            <div class="gallery-caption-text">शुभ मेहंदी और सखियों का उत्सव</div>
          </div>
        </div>

        <div class="gallery-item" role="button" tabindex="0" onclick="openLightbox('images/couple_portrait.jpg', 'पावन पुष्पवर्षा एवं अक्षतारोपण • Sacred Vows')" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();openLightbox('images/couple_portrait.jpg', 'पावन पुष्पवर्षा एवं अक्षतारोपण • Sacred Vows');}">
          <img src="images/couple_portrait.jpg" alt="विवाह संस्कार" loading="lazy" style="object-position: center 22%;">
          <div class="gallery-hover-overlay">
            <div class="gallery-caption-text">पावन पुष्पवर्षा एवं अक्षतारोपण</div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Lightbox Modal -->
  <div class="lightbox-modal" id="lightboxModal" onclick="closeLightbox(event)">
    <button type="button" class="lightbox-close-btn" onclick="closeLightbox()" aria-label="Close">&times;</button>
    <div class="lightbox-img-wrap" onclick="event.stopPropagation()">
      <img src="" alt="" id="lightboxImg">
      <div class="lightbox-caption" id="lightboxCaption"></div>
    </div>
  </div>

  <!-- ==========================================================================
       9. VENUE & DIRECTIONS SECTION (Pure Hindi)
       ========================================================================== -->
  <section class="section-wrap" id="venue" style="background: linear-gradient(180deg, #16020A 0%, #290818 50%, #1D040F 100%); border-top: 1px solid var(--color-border-gold);">
    <div class="container">
      <div class="section-header">
        <div class="section-badge">LOCATION &amp; DIRECTIONS</div>
        <h2 class="section-title">मांगलिक स्थल एवं मार्ग</h2>
        <div class="section-subtitle-hi">Venue, Address &amp; Navigation</div>
        <p class="section-subtitle-en">आपकी गरिमामयी उपस्थिति हमारे लिए अत्यंत सौभाग्य और हर्ष का विषय है।</p>
        <div class="ornamental-divider"><span>✦</span></div>
      </div>

      <div class="venue-card">
        <div class="venue-img-wrap">
          <img src="images/location.png" alt="The White Church &amp; Grand Heritage Ballroom">
        </div>
        <div class="venue-content">
          <h3 class="venue-name">The White Church &amp; Grand Ballroom</h3>
          <p class="venue-addr">📍 The White Church, 125 Rd &bull; Grand Heritage Ballroom</p>
          <div class="venue-actions">
            <button type="button" class="btn-gold" onclick="copyAddress()">
              📋 पता कॉपी करें (Copy Address)
            </button>
            <a href="https://maps.google.com/?q=The+White+Church+125+Rd" target="_blank" rel="noopener noreferrer" class="btn-outline-gold">
              🗺️ Google Maps पर देखें (Open Maps)
            </a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ==========================================================================
       10. CLOSING FINALE & FOOTER (Pure Hindi & Sanskrit)
       ========================================================================== -->
  <footer class="closing-section">
    <div class="container">
      <img src="images/ganesh.png" alt="श्री गणेश" class="closing-ganesh">
      <div class="closing-shubhmangal">॥ शुभमंगल सावधान ॥</div>
      <h2 class="closing-names gold-gradient-text">Kasandra &amp; Imanule</h2>
      <p class="closing-msg">
        हमारे इस मांगलिक उत्सव में सम्मिलित होकर नवदंपति को अपना स्नेह व शुभाशीर्वाद प्रदान करने हेतु समस्त स्वजनों, आत्मीय बंधुओं एवं मित्रों का हृदयतल से कोटिशः आभार एवं धन्यवाद!<br>
        <span style="font-size: 0.9rem; color: var(--color-gold-light);">— मिलर एवं डेविड परिवार —</span>
      </p>

      <div class="closing-buttons">
        <button type="button" class="btn-outline-gold" onclick="replayEnvelope()">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0;">
            <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
            <polyline points="22,6 12,13 2,6"></polyline>
          </svg>
          <span>निमंत्रण पुनः देखें (Replay Invitation)</span>
        </button>
        <button type="button" class="btn-outline-gold" onclick="window.scrollTo({top: 0, behavior: 'smooth'})">
          ▲ शीर्ष पर जाएं (Back to Top)
        </button>
      </div>

      <div class="footer-bottom">
        शनिवार, 19 अक्टूबर 2027 &bull; The White Church, 125 Rd &bull; Royal Hindu Wedding
      </div>
    </div>
  </footer>

  <!-- Toast Element -->
  <div class="toast-msg" id="toastMsg">Notification</div>

  <!-- ==========================================================================
       JAVASCRIPT: ENVELOPE UNSEALING, SLIDERS, CALENDAR, LIGHTBOX
       ========================================================================== -->
  <script>
    /* ==========================================================================
       1. 3D VINTAGE ENVELOPE (Unsealing Transition & Accessibility)
       ========================================================================== */
    var envelopeOverlay = document.getElementById('envelopeEntranceOverlay');
    var envelopeScene = document.getElementById('envelopeScene');
    var waxSealBtn = document.getElementById('vintageWaxSeal');
    var btnEnvOpen = document.getElementById('btnEnvelopeOpen');
    var btnEnvSkip = document.getElementById('btnEnvelopeSkip');

    function openWeddingEnvelope() {
      if (!envelopeScene || envelopeScene.classList.contains('unsealed')) return;
      envelopeScene.classList.add('unsealed');
      setTimeout(function() {
        if (envelopeOverlay) envelopeOverlay.classList.add('envelope-dismissed');
        showToast("॥ शुभमंगल सावधान ॥ आपका हार्दिक स्वागत है!");
      }, 950);
    }

    if (waxSealBtn) {
      waxSealBtn.addEventListener('click', openWeddingEnvelope);
      waxSealBtn.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          openWeddingEnvelope();
        }
      });
    }
    if (btnEnvOpen) btnEnvOpen.addEventListener('click', openWeddingEnvelope);
    if (btnEnvSkip) {
      btnEnvSkip.addEventListener('click', function() {
        if (envelopeOverlay) envelopeOverlay.classList.add('envelope-dismissed');
      });
    }

    function replayEnvelope() {
      if (envelopeScene) envelopeScene.classList.remove('unsealed');
      if (envelopeOverlay) envelopeOverlay.classList.remove('envelope-dismissed');
      window.scrollTo({top: 0, behavior: 'smooth'});
    }

    /* ==========================================================================
       2. REUSABLE TOUCH-ENABLED SLIDER ENGINE
       Zero overflow, auto-slide, smooth touch-swipe & mouse drag
       ========================================================================== */
    function setupSlider(containerId) {
      var container = document.getElementById(containerId);
      if (!container) return;

      var track = container.querySelector('.slider-track');
      var slides = container.querySelectorAll('.slider-slide');
      if (!track || !slides.length) return;

      var totalSlides = slides.length;
      var currentIndex = 0;
      var startX = 0;
      var startY = 0;
      var isDragging = false;
      var isMouseDown = false;
      var autoSlideTimer = null;
      var resumeTimer = null;

      function getVisibleCount() {
        var w = window.innerWidth;
        if (w >= 1024) return 3;
        if (w >= 640) return 2;
        return 1;
      }

      function getMaxIndex() {
        return Math.max(0, totalSlides - getVisibleCount());
      }

      function updateSlider() {
        var maxIndex = getMaxIndex();
        if (currentIndex > maxIndex) currentIndex = maxIndex;
        if (currentIndex < 0) currentIndex = 0;

        var currentSlide = slides[currentIndex];
        var firstSlide = slides[0];
        var offset = 0;
        if (currentSlide && firstSlide) {
          offset = currentSlide.offsetLeft - firstSlide.offsetLeft;
        }
        track.style.transform = 'translateX(-' + offset + 'px)';
      }

      function advanceSlide() {
        var maxIndex = getMaxIndex();
        if (currentIndex < maxIndex) {
          currentIndex++;
        } else {
          currentIndex = 0;
        }
        updateSlider();
      }

      function startAutoSlide() {
        stopAutoSlide();
        if (resumeTimer) {
          clearTimeout(resumeTimer);
          resumeTimer = null;
        }
        autoSlideTimer = setInterval(advanceSlide, 3500);
      }

      function stopAutoSlide() {
        if (autoSlideTimer) {
          clearInterval(autoSlideTimer);
          autoSlideTimer = null;
        }
      }

      function scheduleResume() {
        if (resumeTimer) clearTimeout(resumeTimer);
        resumeTimer = setTimeout(startAutoSlide, 2200);
      }

      startAutoSlide();

      // Pause auto-sliding on touch or hover
      track.addEventListener('mouseenter', stopAutoSlide);
      track.addEventListener('mouseleave', function() {
        if (!isMouseDown) startAutoSlide();
      });

      // Touch swipe with vertical scroll tolerance
      track.addEventListener('touchstart', function(e) {
        stopAutoSlide();
        if (e.touches && e.touches.length > 0) {
          startX = e.touches[0].clientX;
          startY = e.touches[0].clientY;
          isDragging = true;
        }
      }, { passive: true });

      track.addEventListener('touchend', function(e) {
        if (!isDragging) return;
        isDragging = false;
        if (e.changedTouches && e.changedTouches.length > 0) {
          var endX = e.changedTouches[0].clientX;
          var endY = e.changedTouches[0].clientY;
          var diffX = startX - endX;
          var diffY = startY - endY;
          if (Math.abs(diffX) > Math.abs(diffY) && Math.abs(diffX) > 35) {
            if (diffX > 0 && currentIndex < getMaxIndex()) {
              currentIndex++;
              updateSlider();
            } else if (diffX < 0 && currentIndex > 0) {
              currentIndex--;
              updateSlider();
            }
          }
        }
        scheduleResume();
      }, { passive: true });

      // Desktop mouse drag support
      track.addEventListener('mousedown', function(e) {
        if (e.target && e.target.closest('button, a')) return;
        stopAutoSlide();
        isMouseDown = true;
        track.classList.add('dragging');
        startX = e.clientX;
      });

      window.addEventListener('mouseup', function(e) {
        if (!isMouseDown) return;
        isMouseDown = false;
        track.classList.remove('dragging');
        var diffX = startX - e.clientX;
        if (Math.abs(diffX) > 40) {
          if (diffX > 0 && currentIndex < getMaxIndex()) {
            currentIndex++;
            updateSlider();
          } else if (diffX < 0 && currentIndex > 0) {
            currentIndex--;
            updateSlider();
          }
        }
        scheduleResume();
      });

      window.addEventListener('resize', updateSlider);
      window.addEventListener('load', updateSlider);

      updateSlider();
    }

    // Initialize all 4 sliders
    window.addEventListener('DOMContentLoaded', function() {
      setupSlider('sliderRomance');
      setupSlider('sliderRituals');
      setupSlider('sliderSchedule');
      setupSlider('sliderDresscode');
    });

    /* ==========================================================================
       3. LIVE WEDDING COUNTDOWN TIMER (Standard 4455-like Numerals)
       ========================================================================== */
    var weddingTimestamp = new Date("October 19, 2027 11:15:00").getTime();
    function updateCountdown() {
      var now = new Date().getTime();
      var diff = weddingTimestamp - now;
      if (diff > 0) {
        var days = Math.floor(diff / (1000 * 60 * 60 * 24));
        var hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        var mins = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
        var secs = Math.floor((diff % (1000 * 60)) / 1000);
        
        document.getElementById('cdDays').innerText = days < 10 ? '0' + days : days;
        document.getElementById('cdHours').innerText = hours < 10 ? '0' + hours : hours;
        document.getElementById('cdMinutes').innerText = mins < 10 ? '0' + mins : mins;
        document.getElementById('cdSeconds').innerText = secs < 10 ? '0' + secs : secs;
      }
    }
    setInterval(updateCountdown, 1000);
    updateCountdown();

    /* ==========================================================================
       4. LIGHTBOX MODAL
       ========================================================================== */
    function openLightbox(src, caption) {
      var modal = document.getElementById('lightboxModal');
      var img = document.getElementById('lightboxImg');
      var cap = document.getElementById('lightboxCaption');
      img.src = src;
      cap.innerText = caption;
      modal.classList.add('active');
    }

    function closeLightbox(e) {
      var modal = document.getElementById('lightboxModal');
      modal.classList.remove('active');
    }

    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape') closeLightbox();
    });

    /* ==========================================================================
       5. CALENDAR ICS DOWNLOAD & ADDRESS COPY
       ========================================================================== */
    function downloadIcs(title, startIso, endIso, location, desc) {
      var ics = "BEGIN:VCALENDAR\\nVERSION:2.0\\nPRODID:-//Kasandra Imanule Hindu Wedding//EN\\n" +
                "BEGIN:VEVENT\\n" +
                "SUMMARY:" + title + " - Kasandra & Imanule Wedding\\n" +
                "DESCRIPTION:" + desc + "\\n" +
                "LOCATION:" + location + "\\n" +
                "DTSTART:" + startIso + "\\n" +
                "DTEND:" + endIso + "\\n" +
                "STATUS:CONFIRMED\\n" +
                "END:VEVENT\\n" +
                "END:VCALENDAR";
      var blob = new Blob([ics], { type: 'text/calendar;charset=utf-8' });
      var url = URL.createObjectURL(blob);
      var link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', title.replace(/\\s+/g, '_') + '.ics');
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      URL.revokeObjectURL(url);
      showToast("कैलेंडर इवेंट सहेज लिया गया: " + title);
    }

    function fallbackCopyText(text) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); } catch (err) {}
      document.body.removeChild(ta);
    }

    function copyAddress() {
      var addr = "The White Church, 125 Rd, Grand Heritage Ballroom";
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(addr).then(function() {
          showToast("पता कॉपी कर लिया गया: " + addr);
        }, function() {
          fallbackCopyText(addr);
          showToast("पता कॉपी कर लिया गया: " + addr);
        });
      } else {
        fallbackCopyText(addr);
        showToast("पता कॉपी कर लिया गया: " + addr);
      }
    }

    var toastTimer = null;
    function showToast(msg) {
      var toast = document.getElementById('toastMsg');
      toast.innerText = msg;
      toast.classList.add('show');
      if (toastTimer) clearTimeout(toastTimer);
      toastTimer = setTimeout(function() { toast.classList.remove('show'); }, 2800);
    }
  </script>
</body>
</html>"""

    with open("Wedding Invitation.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Generated Wedding Invitation.html successfully")

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Generated index.html successfully")

if __name__ == "__main__":
    generate_website()
