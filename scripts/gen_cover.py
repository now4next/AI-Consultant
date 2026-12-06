#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PLI cover generator (Option A) — data-driven, font-accurate, free.

Covers are rendered as an inline HTML/CSS component (.gcover) so they use the
page's loaded webfonts (Gowun Batang / Playfair / JetBrains Mono). No image
files, no external image API, no cost.

To add a volume: append an entry to VOLUMES below and run this script.
It writes, per volume, to scripts/out/:
  - vol-NN.cover.html   (portrait cover figure — paste into the volume hero + home spotlight)
It also writes scripts/out/gcover.css once (paste into each page's <style> if missing).

Usage:  python scripts/gen_cover.py
"""
import os, html

OUT = os.path.join(os.path.dirname(__file__), "out")

# ---- motif library (inline SVG, no text so fonts don't matter) ----
def motif_broken_ladder(accent="#d9c48f"):
    return f'''<svg viewBox="0 0 100 132" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="3" stroke-linecap="round" fill="none">
        <line x1="32" y1="6" x2="32" y2="126"/>
        <line x1="68" y1="6" x2="68" y2="126"/>
        <line x1="32" y1="30" x2="68" y2="30"/>
        <line x1="32" y1="56" x2="68" y2="56"/>
        <line x1="32" y1="82" x2="68" y2="82"/>
      </g>
      <line x1="32" y1="110" x2="68" y2="110" stroke="{accent}" stroke-width="3"
            stroke-dasharray="4 6" opacity=".33"/>
    </svg>'''

def motif_between(accent="#d9c48f"):
    """Two presences facing each other, and the space that opens between them."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="3" fill="none" stroke-linecap="round">
        <path d="M40 18 C16 40 16 80 40 102"/>
        <path d="M80 18 C104 40 104 80 80 102"/>
      </g>
      <circle cx="60" cy="60" r="7" fill="{accent}"/>
      <circle cx="60" cy="60" r="17" stroke="{accent}" stroke-width="1.4" fill="none" opacity=".45"/>
      <circle cx="60" cy="60" r="27" stroke="{accent}" stroke-width="1" fill="none" opacity=".22"/>
    </svg>'''


def motif_three_failures(accent="#d9c48f"):
    """Three failures side by side: preventable, tangled, and the one worth paying for."""
    return f'''<svg viewBox="0 0 132 92" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".3">
        <circle cx="22" cy="44" r="18"/>
        <path d="M14 36 L30 52 M30 36 L14 52"/>
        <circle cx="66" cy="44" r="18"/>
        <path d="M56 50 C62 34 70 56 76 40"/>
        <path d="M56 40 C63 52 69 32 76 48"/>
      </g>
      <g stroke="{accent}" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="110" cy="44" r="18"/>
        <path d="M110 54 L110 34"/>
        <path d="M103 41 L110 34 L117 41"/>
      </g>
      <circle cx="110" cy="44" r="26" stroke="{accent}" stroke-width="1" fill="none" opacity=".28"/>
    </svg>'''


def motif_trellis(accent="#d9c48f"):
    """A sprig growing along a structured lattice: the tool holds the structure, the person grows."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="1.1" opacity=".30">
        <line x1="30" y1="26" x2="78" y2="74"/>
        <line x1="54" y1="26" x2="96" y2="68"/>
        <line x1="90" y1="26" x2="42" y2="74"/>
        <line x1="66" y1="26" x2="24" y2="68"/>
      </g>
      <g stroke="{accent}" stroke-width="2.8" fill="none" stroke-linecap="round">
        <path d="M60 102 C60 86 60 74 60 48"/>
      </g>
      <path d="M60 74 C50 71 45 63 47 54 C57 56 62 65 60 74Z" fill="{accent}" stroke="none"/>
      <path d="M60 64 C70 60 75 52 73 43 C63 46 58 55 60 64Z" fill="{accent}" stroke="none"/>
      <circle cx="60" cy="46" r="3.4" fill="{accent}"/>
    </svg>'''


def motif_rewire(accent="#d9c48f"):
    """A hub agent with faint old links being rerouted into new solid ones: rewiring the org."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="1.2" opacity=".24" stroke-dasharray="3 5" fill="none">
        <line x1="60" y1="60" x2="24" y2="30"/>
        <line x1="60" y1="60" x2="96" y2="34"/>
        <line x1="60" y1="60" x2="30" y2="94"/>
      </g>
      <g stroke="{accent}" stroke-width="2.2" fill="none" stroke-linecap="round">
        <line x1="60" y1="60" x2="90" y2="88"/>
        <line x1="60" y1="60" x2="34" y2="46"/>
        <line x1="60" y1="60" x2="74" y2="24"/>
      </g>
      <g fill="{accent}">
        <circle cx="60" cy="60" r="7"/>
        <circle cx="90" cy="88" r="4.2"/>
        <circle cx="34" cy="46" r="4.2"/>
        <circle cx="74" cy="24" r="4.2"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.2" opacity=".4">
        <circle cx="24" cy="30" r="3.4"/>
        <circle cx="96" cy="34" r="3.4"/>
        <circle cx="30" cy="94" r="3.4"/>
      </g>
    </svg>'''


def motif_progress(accent="#d9c48f"):
    """Small wins accumulating into a rising climb, with the spark of felt progress on top."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="{accent}">
        <rect x="28" y="80" width="12" height="14" rx="2" opacity=".45"/>
        <rect x="46" y="68" width="12" height="26" rx="2" opacity=".62"/>
        <rect x="64" y="54" width="12" height="40" rx="2" opacity=".8"/>
        <rect x="82" y="38" width="12" height="56" rx="2"/>
      </g>
      <g stroke="{accent}" stroke-width="2.4" stroke-linecap="round">
        <line x1="88" y1="26" x2="88" y2="16"/>
        <line x1="81" y1="22" x2="74" y2="18"/>
        <line x1="95" y1="22" x2="102" y2="18"/>
      </g>
      <circle cx="88" cy="31" r="3.2" fill="{accent}"/>
    </svg>'''


def motif_doors(accent="#d9c48f"):
    """A two-way door (reversible, dashed sill, double arrow) beside a one-way door (irreversible)."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" fill="none" stroke-linecap="round" stroke-linejoin="round">
        <path d="M22 90 L22 48 Q22 34 35 34 Q48 34 48 48 L48 90" stroke-width="2.6"/>
        <path d="M72 90 L72 48 Q72 34 85 34 Q98 34 98 48 L98 90" stroke-width="2.6"/>
        <line x1="20" y1="90" x2="50" y2="90" stroke-width="2.4" stroke-dasharray="3 4" opacity=".6"/>
        <line x1="70" y1="90" x2="100" y2="90" stroke-width="2.8"/>
        <g stroke-width="2">
          <line x1="28" y1="64" x2="42" y2="64"/>
          <path d="M32 60 L27 64 L32 68"/>
          <path d="M38 60 L43 64 L38 68"/>
          <line x1="78" y1="64" x2="92" y2="64"/>
          <path d="M88 60 L93 64 L88 68"/>
        </g>
      </g>
    </svg>'''


def motif_rethink(accent="#d9c48f"):
    """A near-closed loop arrow circling back on a marked belief: reconsidering, updating."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.8">
        <path d="M84 40 A32 32 0 1 1 60 28"/>
        <path d="M51 22 L60 28 L53 37"/>
      </g>
      <circle cx="60" cy="60" r="4.5" fill="{accent}"/>
      <circle cx="60" cy="60" r="12" fill="none" stroke="{accent}" stroke-width="1.3" opacity=".42"/>
    </svg>'''


def motif_catchup(accent="#d9c48f"):
    """A steep curve (roles changing) pulling ahead of a lagging one (learning) climbing to close the gap."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="18" y1="98" x2="104" y2="98" stroke="{accent}" stroke-width="1.4" opacity=".35"/>
      <path d="M20 92 C48 80 70 44 100 24" stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round"/>
      <circle cx="100" cy="24" r="3.6" fill="{accent}"/>
      <path d="M20 92 C50 88 74 66 96 44" stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".8"/>
      <circle cx="96" cy="44" r="3.2" fill="{accent}" opacity=".8"/>
      <line x1="98" y1="28" x2="98" y2="42" stroke="{accent}" stroke-width="1.4" stroke-dasharray="3 3" opacity=".6"/>
      <path d="M91 47 L96 43 L99 49" stroke="{accent}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>
    </svg>'''


def motif_fork(accent="#d9c48f"):
    """A path rising to a choice node, then two diverging arrows: augment (up) or so-so (down)."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.6">
        <path d="M28 100 L60 62"/>
        <path d="M60 62 L96 34"/>
        <path d="M88 33 L96 34 L92 42"/>
      </g>
      <g stroke="{accent}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.6" opacity=".5">
        <path d="M60 62 L98 76"/>
        <path d="M90 71 L98 76 L91 82"/>
      </g>
      <circle cx="60" cy="62" r="4" fill="{accent}"/>
    </svg>'''


def motif_sensemaking(accent="#d9c48f"):
    """Scattered ambiguous signals, a workable path drawn through a subset: making meaning."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="{accent}" opacity=".38">
        <circle cx="34" cy="30" r="2.4"/>
        <circle cx="92" cy="28" r="2.4"/>
        <circle cx="82" cy="92" r="2.4"/>
        <circle cx="22" cy="74" r="2.4"/>
      </g>
      <path d="M26 92 L48 58 L70 72 L96 38" stroke="{accent}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4"/>
      <g fill="{accent}">
        <circle cx="26" cy="92" r="3.4"/>
        <circle cx="48" cy="58" r="3.4"/>
        <circle cx="70" cy="72" r="3.4"/>
        <circle cx="96" cy="38" r="3.8"/>
      </g>
    </svg>'''


def motif_converge(accent="#d9c48f"):
    """A dense cluster pulled to the mean by inward arrows, with one outlier standing apart."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="{accent}">
        <circle cx="56" cy="58" r="3.1"/>
        <circle cx="64" cy="55" r="3.1"/>
        <circle cx="62" cy="64" r="3.1"/>
        <circle cx="54" cy="65" r="3.1"/>
        <circle cx="67" cy="62" r="3.1"/>
      </g>
      <g stroke="{accent}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" opacity=".5">
        <path d="M22 28 L42 46"/><path d="M38 45 L43 47 L41 42"/>
        <path d="M99 32 L78 48"/><path d="M78 43 L77 49 L82 49"/>
        <path d="M24 90 L44 74"/><path d="M44 79 L45 73 L50 76"/>
      </g>
      <circle cx="96" cy="94" r="4" fill="{accent}"/>
      <circle cx="96" cy="94" r="11" fill="none" stroke="{accent}" stroke-width="1.3" opacity=".45"/>
    </svg>'''


def motif_hourglass(accent="#d9c48f"):
    """An hourglass: deliberate time amid speed — patience as the scarce strategic act."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.6">
        <line x1="36" y1="26" x2="84" y2="26"/>
        <line x1="36" y1="94" x2="84" y2="94"/>
        <path d="M42 26 L42 40 L60 60 L42 80 L42 94"/>
        <path d="M78 26 L78 40 L60 60 L78 80 L78 94"/>
      </g>
      <path d="M48 33 L72 33 L60 53 Z" fill="{accent}" opacity=".68"/>
      <path d="M52 87 L68 87 L60 73 Z" fill="{accent}"/>
      <circle cx="60" cy="66" r="1.8" fill="{accent}"/>
    </svg>'''


def motif_candor(accent="#d9c48f"):
    """A 2x2 grid with the care+challenge quadrant lit: Radical Candor."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="1.6" opacity=".35">
        <line x1="28" y1="60" x2="98" y2="60"/>
        <line x1="60" y1="26" x2="60" y2="94"/>
      </g>
      <rect x="63" y="31" width="30" height="27" rx="3" fill="{accent}" opacity=".85"/>
      <g stroke="{accent}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".6">
        <path d="M94 56 L98 60 L94 64"/>
        <path d="M56 30 L60 26 L64 30"/>
      </g>
    </svg>'''


def motif_practice(accent="#d9c48f"):
    """Ascending reps climbing above a dashed comfort line: deliberate practice."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="20" y1="74" x2="100" y2="74" stroke="{accent}" stroke-width="1.4" stroke-dasharray="4 4" opacity=".4"/>
      <g stroke="{accent}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4">
        <path d="M28 86 Q34 70 44 80"/>
        <path d="M44 80 Q52 58 62 70"/>
        <path d="M62 70 Q72 44 84 58"/>
      </g>
      <circle cx="28" cy="86" r="3.1" fill="{accent}" opacity=".55"/>
      <circle cx="84" cy="58" r="3.8" fill="{accent}"/>
      <path d="M79 53 L84 47 L89 53" stroke="{accent}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>'''


def motif_gap(accent="#d9c48f"):
    """A chain of responsibility broken by a gap, with responsibility falling through it."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="{accent}">
        <circle cx="22" cy="42" r="5"/>
        <circle cx="52" cy="42" r="5"/>
        <circle cx="98" cy="42" r="5"/>
      </g>
      <line x1="27" y1="42" x2="47" y2="42" stroke="{accent}" stroke-width="2.6" stroke-linecap="round"/>
      <line x1="58" y1="42" x2="92" y2="42" stroke="{accent}" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="2 6" opacity=".35"/>
      <g stroke="{accent}" fill="none" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" opacity=".7">
        <path d="M70 50 L70 86"/>
        <path d="M63 79 L70 88 L77 79"/>
      </g>
      <circle cx="70" cy="46" r="2.4" fill="{accent}" opacity=".7"/>
    </svg>'''


def motif_focus(accent="#d9c48f"):
    """A held focus (concentric rings) amid scattered drifting fragments: attention against distraction."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="2.2" stroke-linecap="round" opacity=".38">
        <line x1="20" y1="26" x2="31" y2="24"/>
        <line x1="94" y1="30" x2="104" y2="26"/>
        <line x1="24" y1="94" x2="35" y2="97"/>
        <line x1="90" y1="95" x2="100" y2="91"/>
        <line x1="15" y1="60" x2="25" y2="60"/>
      </g>
      <circle cx="60" cy="60" r="5" fill="{accent}"/>
      <circle cx="60" cy="60" r="14" fill="none" stroke="{accent}" stroke-width="2"/>
      <circle cx="60" cy="60" r="24" fill="none" stroke="{accent}" stroke-width="1.3" opacity=".42"/>
    </svg>'''


def motif_hierarchy(accent="#d9c48f"):
    """Steep hierarchy tiers with a voice rising from the bottom up through them."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="2.4" stroke-linecap="round" opacity=".45">
        <line x1="32" y1="30" x2="88" y2="30"/>
        <line x1="32" y1="52" x2="88" y2="52"/>
        <line x1="32" y1="74" x2="88" y2="74"/>
        <line x1="32" y1="96" x2="88" y2="96"/>
      </g>
      <path d="M60 92 L60 34" stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round"/>
      <path d="M53 41 L60 32 L67 41" stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="60" cy="96" r="4" fill="{accent}"/>
    </svg>'''


def motif_splitspeed(accent="#d9c48f"):
    """A speed streak splitting into a clean rising edge and a jagged breaking risk."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="2.6" stroke-linecap="round">
        <line x1="14" y1="60" x2="40" y2="60"/>
        <line x1="10" y1="50" x2="28" y2="50" opacity=".38"/>
        <line x1="10" y1="70" x2="28" y2="70" opacity=".38"/>
      </g>
      <circle cx="46" cy="60" r="4" fill="{accent}"/>
      <path d="M46 60 L96 34" stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M88 33 L96 34 L93 42" stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M46 60 L60 72 L54 80 L68 88 L62 96" stroke="{accent}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".5"/>
    </svg>'''


def motif_oneonone(accent="#d9c48f"):
    """Two people facing across a table with dialog between: the 1:1."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="28" y1="74" x2="92" y2="74" stroke="{accent}" stroke-width="2.4" stroke-linecap="round"/>
      <circle cx="40" cy="52" r="9" fill="none" stroke="{accent}" stroke-width="2.6"/>
      <path d="M28 72 C28 62 34 60 40 60 C46 60 52 62 52 72" fill="none" stroke="{accent}" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="80" cy="52" r="9" fill="none" stroke="{accent}" stroke-width="2.6"/>
      <path d="M68 72 C68 62 74 60 80 60 C86 60 92 62 92 72" fill="none" stroke="{accent}" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="55" cy="40" r="2.8" fill="{accent}"/>
      <circle cx="65" cy="40" r="2.8" fill="{accent}" opacity=".45"/>
    </svg>'''


def motif_watch(accent="#d9c48f"):
    """A watching eye: the convenience tool that is also surveillance."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M18 60 Q60 26 102 60 Q60 94 18 60 Z" fill="none" stroke="{accent}" stroke-width="2.6" stroke-linejoin="round"/>
      <circle cx="60" cy="60" r="14" fill="none" stroke="{accent}" stroke-width="2.6"/>
      <circle cx="60" cy="60" r="5" fill="{accent}"/>
      <circle cx="65" cy="55" r="2" fill="#0e0b12"/>
    </svg>'''


def motif_jagged(accent="#d9c48f"):
    """An uneven (jagged) frontier line: safe dots above, an off/no-go dot below."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M14 68 L30 44 L44 62 L58 38 L74 60 L88 42 L106 58" fill="none" stroke="{accent}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="30" cy="28" r="3" fill="{accent}"/>
      <circle cx="74" cy="28" r="3" fill="{accent}"/>
      <circle cx="58" cy="92" r="3.6" fill="none" stroke="{accent}" stroke-width="2" opacity=".55"/>
      <path d="M55 89 L61 95 M61 89 L55 95" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" opacity=".55"/>
    </svg>'''


def motif_unplug(accent="#d9c48f"):
    """An unplugged connection: cable and socket separated by a deliberate gap — detachment."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.6">
        <path d="M14 84 C30 84 30 60 44 60 L52 60"/>
        <rect x="52" y="52" width="12" height="16" rx="3"/>
        <line x1="64" y1="56" x2="70" y2="56"/>
        <line x1="64" y1="64" x2="70" y2="64"/>
        <path d="M88 46 L88 74 L106 74 L106 46 Z" opacity=".55"/>
        <circle cx="94" cy="60" r="1.6" fill="{accent}" opacity=".55"/>
        <circle cx="100" cy="60" r="1.6" fill="{accent}" opacity=".55"/>
      </g>
      <path d="M79 40 A21 21 0 0 1 79 80" stroke="{accent}" stroke-width="1.2" fill="none" stroke-dasharray="3 5" opacity=".4"/>
    </svg>'''


def motif_blueprint(accent="#d9c48f"):
    """An old flow (faint, dashed, many nodes) redrawn as a shorter bold path with a checkpoint gate."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="1.4" stroke-dasharray="2 5" opacity=".3" fill="none">
        <path d="M14 34 L38 34 L38 52 L62 52 L62 34 L86 34 L86 52 L106 52"/>
      </g>
      <g fill="{accent}" opacity=".3">
        <circle cx="14" cy="34" r="3"/><circle cx="38" cy="34" r="3"/><circle cx="38" cy="52" r="3"/>
        <circle cx="62" cy="52" r="3"/><circle cx="62" cy="34" r="3"/><circle cx="86" cy="34" r="3"/>
        <circle cx="86" cy="52" r="3"/><circle cx="106" cy="52" r="3"/>
      </g>
      <path d="M14 80 L50 80 L50 96 L90 96" stroke="{accent}" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="14" cy="80" r="4" fill="{accent}"/>
      <rect x="46" y="72" width="8" height="16" rx="2" fill="none" stroke="{accent}" stroke-width="2.2"/>
      <circle cx="90" cy="96" r="4.4" fill="{accent}"/>
    </svg>'''


def motif_comfort(accent="#d9c48f"):
    """Two human figures drifting apart while a small glowing node sits between them: comfort outsourced."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="2.4" fill="none" stroke-linecap="round">
        <circle cx="26" cy="42" r="8"/>
        <path d="M14 74 C14 58 18 54 26 54 C34 54 38 58 38 74"/>
        <circle cx="94" cy="42" r="8"/>
        <path d="M82 74 C82 58 86 54 94 54 C102 54 106 58 106 74"/>
      </g>
      <line x1="40" y1="64" x2="80" y2="64" stroke="{accent}" stroke-width="1.4" stroke-dasharray="2 6" opacity=".35"/>
      <circle cx="60" cy="64" r="6" fill="{accent}" opacity=".85"/>
      <circle cx="60" cy="64" r="13" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".4"/>
    </svg>'''


def motif_upflow(accent="#d9c48f"):
    """Knowledge flowing upward: a junior figure below teaching a senior above; the old downward arrow faded."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round">
        <circle cx="60" cy="26" r="9"/>
        <path d="M46 48 C46 38 52 36 60 36 C68 36 74 38 74 48"/>
      </g>
      <g stroke="{accent}" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".85">
        <circle cx="60" cy="88" r="7"/>
        <path d="M49 106 C49 98 54 96 60 96 C66 96 71 98 71 106"/>
      </g>
      <path d="M60 78 L60 56" stroke="{accent}" stroke-width="2.8" fill="none" stroke-linecap="round"/>
      <path d="M53 63 L60 54 L67 63" stroke="{accent}" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <g stroke="{accent}" stroke-width="1.4" stroke-dasharray="3 5" opacity=".3" stroke-linecap="round">
        <line x1="28" y1="46" x2="28" y2="78"/>
        <path d="M24 73 L28 79 L32 73" fill="none"/>
      </g>
    </svg>'''


def motif_scale(accent="#d9c48f"):
    """A balance scale tilted off-level: fairness that must be measured, not assumed."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="2.6" fill="none" stroke-linecap="round">
        <line x1="60" y1="46" x2="60" y2="92"/>
        <line x1="46" y1="98" x2="74" y2="98"/>
        <line x1="28" y1="54" x2="92" y2="38"/>
      </g>
      <circle cx="60" cy="46" r="3.4" fill="{accent}"/>
      <g stroke="{accent}" stroke-width="2" fill="none" stroke-linecap="round">
        <line x1="28" y1="54" x2="28" y2="66"/>
        <path d="M18 66 Q28 78 38 66"/>
        <line x1="92" y1="38" x2="92" y2="50"/>
        <path d="M82 50 Q92 62 102 50"/>
      </g>
      <circle cx="28" cy="72" r="2.6" fill="{accent}" opacity=".7"/>
    </svg>'''


def motif_disclose(accent="#d9c48f"):
    """A document with a visible AI label beside one where the label is hidden: to mark or not."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g stroke="{accent}" stroke-width="2.4" fill="none" stroke-linejoin="round">
        <path d="M20 26 L52 26 L52 88 L20 88 Z"/>
        <path d="M68 26 L100 26 L100 88 L68 88 Z" opacity=".45"/>
      </g>
      <g stroke="{accent}" stroke-width="1.6" stroke-linecap="round" opacity=".5">
        <line x1="27" y1="38" x2="45" y2="38"/>
        <line x1="27" y1="46" x2="45" y2="46"/>
        <line x1="75" y1="38" x2="93" y2="38" opacity=".6"/>
        <line x1="75" y1="46" x2="93" y2="46" opacity=".6"/>
      </g>
      <rect x="26" y="66" width="20" height="12" rx="3" fill="{accent}"/>
      <rect x="74" y="66" width="20" height="12" rx="3" fill="none" stroke="{accent}" stroke-width="1.6" stroke-dasharray="3 4" opacity=".4"/>
    </svg>'''


def motif_debt(accent="#d9c48f"):
    """A visible output bar rising while a hidden maintenance bar grows below the line."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="14" y1="60" x2="106" y2="60" stroke="{accent}" stroke-width="1.6" opacity=".45"/>
      <g fill="{accent}">
        <rect x="26" y="44" width="13" height="16" rx="2" opacity=".9"/>
        <rect x="48" y="34" width="13" height="26" rx="2" opacity=".9"/>
        <rect x="70" y="26" width="13" height="34" rx="2" opacity=".9"/>
      </g>
      <g fill="{accent}" opacity=".32">
        <rect x="26" y="60" width="13" height="14" rx="2"/>
        <rect x="48" y="60" width="13" height="26" rx="2"/>
        <rect x="70" y="60" width="13" height="38" rx="2"/>
      </g>
      <path d="M92 66 L92 96" stroke="{accent}" stroke-width="2" stroke-dasharray="3 4" opacity=".5" stroke-linecap="round"/>
      <path d="M87 90 L92 98 L97 90" stroke="{accent}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".5"/>
    </svg>'''


def motif_pulley(accent="#d9c48f"):
    """A block-and-tackle (geojunggi): a small pull raising a heavy stone."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="24" y1="24" x2="96" y2="24" stroke="{accent}" stroke-width="2.6" stroke-linecap="round"/>
      <g stroke="{accent}" stroke-width="1.6" opacity=".35">
        <line x1="30" y1="24" x2="30" y2="100"/>
        <line x1="90" y1="24" x2="90" y2="100"/>
      </g>
      <circle cx="60" cy="33" r="7" fill="none" stroke="{accent}" stroke-width="2.4"/>
      <g stroke="{accent}" stroke-width="2" stroke-linecap="round">
        <line x1="53" y1="34" x2="53" y2="62"/>
        <line x1="67" y1="34" x2="67" y2="62"/>
      </g>
      <circle cx="60" cy="68" r="7" fill="none" stroke="{accent}" stroke-width="2.4"/>
      <line x1="60" y1="75" x2="60" y2="80" stroke="{accent}" stroke-width="2.2" stroke-linecap="round"/>
      <rect x="45" y="80" width="30" height="19" rx="2.5" fill="{accent}" opacity=".85"/>
      <g stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity=".55">
        <line x1="40" y1="40" x2="40" y2="58"/>
        <path d="M35 53 L40 60 L45 53" fill="none"/>
      </g>
    </svg>'''


def motif_stamp(accent="#d9c48f"):
    """An approval stamp coming down on a line of documents, its mark left hollow."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <rect x="49" y="18" width="22" height="11" rx="4" fill="{accent}"/>
      <line x1="60" y1="29" x2="60" y2="42" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
      <rect x="38" y="42" width="44" height="13" rx="3" fill="{accent}"/>
      <line x1="20" y1="70" x2="100" y2="70" stroke="{accent}" stroke-width="2.2" stroke-linecap="round" opacity=".55"/>
      <circle cx="60" cy="86" r="11" fill="none" stroke="{accent}" stroke-width="2.4" stroke-dasharray="3 4" opacity=".7"/>
      <g stroke="{accent}" stroke-width="1.6" stroke-linecap="round" opacity=".3">
        <line x1="22" y1="84" x2="38" y2="84"/>
        <line x1="22" y1="92" x2="38" y2="92"/>
        <line x1="82" y1="84" x2="98" y2="84"/>
        <line x1="82" y1="92" x2="98" y2="92"/>
      </g>
    </svg>'''


def motif_partition(accent="#d9c48f"):
    """A person speaking through a partition: what stays behind a face gets said to a screen."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <circle cx="26" cy="46" r="8" fill="none" stroke="{accent}" stroke-width="2.4"/>
      <path d="M14 78 C14 63 19 60 26 60 C33 60 38 63 38 78" fill="none" stroke="{accent}" stroke-width="2.4" stroke-linecap="round"/>
      <line x1="60" y1="16" x2="60" y2="104" stroke="{accent}" stroke-width="2" stroke-dasharray="5 6" opacity=".55"/>
      <g fill="{accent}">
        <circle cx="47" cy="52" r="2.6"/>
        <circle cx="60" cy="52" r="2.6" opacity=".7"/>
        <circle cx="73" cy="52" r="2.6"/>
      </g>
      <rect x="82" y="38" width="24" height="28" rx="4" fill="none" stroke="{accent}" stroke-width="2.4"/>
      <line x1="88" y1="47" x2="100" y2="47" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" opacity=".6"/>
      <line x1="88" y1="55" x2="96" y2="55" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" opacity=".6"/>
      <path d="M86 78 L102 78" stroke="{accent}" stroke-width="2" stroke-linecap="round" opacity=".35"/>
    </svg>'''


def motif_source(accent="#d9c48f"):
    """A feeling (wave) traced back along a dashed line to where it came from (a ripple's origin)."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="28" cy="34" r="11" stroke-width="1.6" opacity=".55"/>
        <circle cx="28" cy="34" r="18" stroke-width="1.2" opacity=".28"/>
        <path d="M40 82 C46 70 52 70 58 82 C64 94 70 94 76 82 C82 70 88 70 94 82 C98 90 102 92 106 88" stroke-width="2.6"/>
        <path d="M40 82 L32 50" stroke-width="1.6" stroke-dasharray="3 5" opacity=".7"/>
        <path d="M28.6 53.4 L31.2 45.8 L36.2 52" stroke-width="1.6" opacity=".7"/>
      </g>
      <circle cx="28" cy="34" r="4.5" fill="{accent}"/>
    </svg>'''


def motif_vasa(accent="#d9c48f"):
    """A tall two-gun-deck hull heeling over a waterline: the ship that failed its lurch test."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="8" y1="84" x2="112" y2="84" stroke="{accent}" stroke-width="1.4" stroke-dasharray="4 5" opacity=".45"/>
      <g transform="rotate(-18 60 70)" fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <path d="M26 62 L94 62 L86 84 L36 84 Z" stroke-width="2.6"/>
        <line x1="60" y1="62" x2="60" y2="22" stroke-width="2.2"/>
        <path d="M60 26 L80 40 L60 54" stroke-width="1.8" opacity=".7"/>
        <g fill="{accent}" stroke="none" opacity=".85">
          <rect x="40" y="66" width="4" height="4"/><rect x="50" y="66" width="4" height="4"/><rect x="60" y="66" width="4" height="4"/><rect x="70" y="66" width="4" height="4"/>
          <rect x="44" y="74" width="4" height="4"/><rect x="54" y="74" width="4" height="4"/><rect x="64" y="74" width="4" height="4"/><rect x="74" y="74" width="4" height="4"/>
        </g>
      </g>
    </svg>'''


def motif_hangul(accent="#d9c48f"):
    """Heaven, earth, person (ㆍ ㅡ ㅣ) and the throat circle (ㅇ): the building blocks of the new letters."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-width="3">
        <line x1="22" y1="62" x2="70" y2="62"/>
        <line x1="86" y1="24" x2="86" y2="96"/>
        <circle cx="42" cy="88" r="10" stroke-width="2.4" opacity=".75"/>
      </g>
      <circle cx="40" cy="36" r="6" fill="{accent}"/>
      <g stroke="{accent}" stroke-width="1.2" stroke-dasharray="2 5" opacity=".35" fill="none">
        <path d="M46 36 L86 36"/>
        <path d="M70 62 L86 62"/>
      </g>
    </svg>'''


def motif_canal(accent="#d9c48f"):
    """A lock staircase: water raised step by step over the ridge and lowered again, with gates."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M8 90 L30 90 L30 74 L48 74 L48 58 L72 58 L72 74 L90 74 L90 90 L112 90" fill="none" stroke="{accent}" stroke-width="2.6" stroke-linejoin="round"/>
      <g stroke="{accent}" stroke-width="1.6" opacity=".45">
        <line x1="12" y1="86" x2="28" y2="86"/><line x1="33" y1="70" x2="46" y2="70"/>
        <line x1="51" y1="54" x2="69" y2="54"/><line x1="74" y1="70" x2="87" y2="70"/><line x1="94" y1="86" x2="110" y2="86"/>
      </g>
      <g stroke="{accent}" stroke-width="3" stroke-linecap="round">
        <line x1="30" y1="64" x2="30" y2="74"/><line x1="48" y1="48" x2="48" y2="58"/>
        <line x1="72" y1="48" x2="72" y2="58"/><line x1="90" y1="64" x2="90" y2="74"/>
      </g>
      <path d="M54 50 L66 50 L64 54 L56 54 Z" fill="{accent}"/>
      <path d="M40 30 C52 24 68 24 80 30" fill="none" stroke="{accent}" stroke-width="1.2" stroke-dasharray="3 5" opacity=".4"/>
    </svg>'''


def motif_outsight(accent="#d9c48f"):
    """Outside-in: signals from beyond a dashed self-boundary flow inward to the core."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <circle cx="60" cy="62" r="22" fill="none" stroke="{accent}" stroke-width="1.8" stroke-dasharray="4 5" opacity=".6"/>
      <circle cx="60" cy="62" r="5" fill="{accent}"/>
      <g fill="{accent}"><circle cx="18" cy="26" r="4"/><circle cx="104" cy="34" r="4"/><circle cx="96" cy="104" r="4"/><circle cx="16" cy="96" r="4" opacity=".6"/></g>
      <g fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M24 32 L42 48"/><path d="M36 49 L43 49 L42 42"/>
        <path d="M98 39 L80 51"/><path d="M80 44 L79 51 L86 53"/>
        <path d="M91 99 L76 80"/><path d="M83 80 L76 80 L77 87"/>
      </g>
    </svg>'''


def motif_inquiry(accent="#d9c48f"):
    """Two speech bubbles: a small one asking (question mark), a larger one answering at length."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <path d="M14 30 H56 A4 4 0 0 1 60 34 V56 A4 4 0 0 1 56 60 H30 L20 70 V60 H14 A4 4 0 0 1 10 56 V34 A4 4 0 0 1 14 30 Z" stroke-width="2.4"/>
        <path d="M30 41 A5.5 5.5 0 0 1 40.5 43.5 C40.5 48 35 48.5 35 52" stroke-width="2.2"/>
        <path d="M64 62 H106 A4 4 0 0 1 110 66 V88 A4 4 0 0 1 106 92 H100 V102 L90 92 H64 A4 4 0 0 1 60 88 V66 A4 4 0 0 1 64 62 Z" stroke-width="1.8" opacity=".6"/>
        <g stroke-width="1.8" opacity=".55"><line x1="68" y1="72" x2="100" y2="72"/><line x1="68" y1="80" x2="94" y2="80"/><line x1="68" y1="88" x2="86" y2="88"/></g>
      </g>
      <circle cx="35" cy="57" r="2.2" fill="{accent}"/>
    </svg>'''


def motif_gate(accent="#d9c48f"):
    """An agent stopped at a closed gate, with a rollback arc back to the safe side."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="8" y1="86" x2="112" y2="86" stroke="{accent}" stroke-width="1.6" opacity=".4"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <rect x="18" y="60" width="22" height="22" rx="5" stroke-width="2.4"/>
        <circle cx="25" cy="70" r="1.8" fill="{accent}" stroke="none"/><circle cx="33" cy="70" r="1.8" fill="{accent}" stroke="none"/>
        <line x1="29" y1="60" x2="29" y2="52" stroke-width="1.8"/><circle cx="29" cy="50" r="2" fill="{accent}" stroke="none"/>
        <line x1="62" y1="26" x2="62" y2="86" stroke-width="2.6"/>
        <line x1="62" y1="40" x2="104" y2="40" stroke-width="3"/>
        <g stroke-dasharray="4 5" opacity=".45"><line x1="74" y1="60" x2="74" y2="86"/><line x1="88" y1="60" x2="88" y2="86"/><line x1="102" y1="60" x2="102" y2="86"/></g>
        <path d="M52 72 C46 60 34 56 26 62" stroke-width="1.8" opacity=".75"/>
        <path d="M22 56 L25.5 62.5 L32 59" stroke-width="1.8" opacity=".75"/>
      </g>
    </svg>'''


def motif_pump(accent="#d9c48f"):
    """A street pump whose handle was taken off, and the dashed ghost of it put back."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="16" y1="104" x2="104" y2="104" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <rect x="46" y="30" width="20" height="62" rx="5" stroke-width="2.4"/>
        <path d="M46 44 L30 44 L30 56" stroke-width="2.4"/>
        <ellipse cx="56" cy="96" rx="22" ry="5" stroke-width="1.8" opacity=".5"/>
        <g stroke-dasharray="4 4" opacity=".45" stroke-width="2.1">
          <path d="M66 40 L88 32"/>
          <circle cx="90" cy="31" r="3.4"/>
        </g>
        <path d="M78 58 L86 58 M82 54 L82 62" stroke-width="1.8" opacity=".55"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".8">
        <circle cx="30" cy="58" r="2.4"/>
      </g>
    </svg>'''


def motif_ties(accent="#d9c48f"):
    """The same people, with more lines running between them after."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="60" y1="18" x2="60" y2="102" stroke="{accent}" stroke-width="1.3" opacity=".22" stroke-dasharray="3 6"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round">
        <path d="M22 38 L42 54" stroke-width="1.5" opacity=".5"/>
        <path d="M22 82 L18 58" stroke-width="1.5" opacity=".5"/>
        <path d="M74 32 L96 44 M74 32 L70 62 M96 44 L70 62 M70 62 L92 82 M96 44 L92 82 M74 32 L92 82 M70 62 L104 66" stroke-width="1.6" opacity=".8"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".75">
        <circle cx="22" cy="38" r="3.2"/><circle cx="42" cy="54" r="3.2"/><circle cx="18" cy="58" r="3.2"/><circle cx="22" cy="82" r="3.2"/><circle cx="44" cy="86" r="3.2"/>
      </g>
      <g fill="{accent}" stroke="none">
        <circle cx="74" cy="32" r="3.6"/><circle cx="96" cy="44" r="3.6"/><circle cx="70" cy="62" r="3.6"/><circle cx="92" cy="82" r="3.6"/><circle cx="104" cy="66" r="3.6"/>
      </g>
    </svg>'''


def motif_jcurve(accent="#d9c48f"):
    """Measured productivity dipping below the line before it rises above it."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <g stroke-dasharray="4 6" opacity=".4" stroke-width="1.5">
          <line x1="14" y1="62" x2="108" y2="62"/>
        </g>
        <line x1="20" y1="18" x2="20" y2="100" stroke-width="1.6" opacity=".4"/>
        <line x1="20" y1="100" x2="108" y2="100" stroke-width="1.6" opacity=".4"/>
        <path d="M24 56 C36 76 48 88 62 86 C78 84 90 56 102 26" stroke-width="2.7"/>
        <path d="M96 28 L103 25 L104 33" stroke-width="2.3"/>
      </g>
      <g fill="{accent}" stroke="none">
        <circle cx="62" cy="86" r="2.8" opacity=".85"/>
      </g>
    </svg>'''


def motif_amp(accent="#d9c48f"):
    """A small signal entering an amplifier and leaving much larger."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="10" y1="102" x2="110" y2="102" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <path d="M10 58 L16 58 L19 52 L22 64 L25 52 L28 64 L31 58 L38 58" stroke-width="1.9" opacity=".75"/>
        <path d="M42 36 L42 80 L78 58 Z" stroke-width="2.4"/>
        <path d="M82 58 L86 58 L90 28 L94 88 L98 28 L102 88 L106 58 L110 58" stroke-width="2.2"/>
      </g>
    </svg>'''


def motif_packed(edge="#d9c48f"):
    """A day with gaps between its blocks, and the same day with the gaps filled in."""
    accent = edge
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-linejoin="round">
        <g stroke-width="2.1">
          <rect x="16" y="26" width="18" height="15" rx="4"/>
          <rect x="42" y="26" width="13" height="15" rx="4"/>
          <rect x="63" y="26" width="20" height="15" rx="4"/>
          <rect x="91" y="26" width="13" height="15" rx="4"/>
        </g>
        <g stroke-width="2.1" opacity=".9">
          <rect x="16" y="72" width="16" height="15" rx="4"/>
          <rect x="33" y="72" width="12" height="15" rx="4"/>
          <rect x="46" y="72" width="18" height="15" rx="4"/>
          <rect x="65" y="72" width="11" height="15" rx="4"/>
          <rect x="77" y="72" width="15" height="15" rx="4"/>
          <rect x="93" y="72" width="11" height="15" rx="4"/>
        </g>
        <line x1="16" y1="100" x2="104" y2="100" stroke-width="1.6" opacity=".35"/>
        <line x1="60" y1="48" x2="60" y2="62" stroke-width="2"/>
        <path d="M55 57 L60 63 L65 57" stroke-width="2" stroke-linecap="round"/>
      </g>
    </svg>'''


def motif_span(accent="#d9c48f"):
    """One person holding the lines to several agents: a span of control of one."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="10" y1="102" x2="110" y2="102" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.3">
        <circle cx="30" cy="40" r="7.5"/>
        <path d="M18 90 C18 70 23 61 30 61 C37 61 42 70 42 90"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-width="1.6" opacity=".55">
        <path d="M44 62 C58 58 62 40 72 32"/>
        <path d="M44 64 C58 64 62 64 72 64"/>
        <path d="M44 66 C58 70 62 88 72 92"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-linejoin="round" stroke-width="1.9" stroke-dasharray="4 5" opacity=".6">
        <rect x="74" y="24" width="30" height="16" rx="4"/>
        <rect x="74" y="56" width="30" height="16" rx="4"/>
        <rect x="74" y="84" width="30" height="16" rx="4"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".5">
        <circle cx="82" cy="32" r="1.8"/><circle cx="82" cy="64" r="1.8"/><circle cx="82" cy="92" r="1.8"/>
      </g>
    </svg>'''


def motif_cord(accent="#d9c48f"):
    """An andon cord hanging over the line, with the signal lamp lit above it."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="10" y1="104" x2="110" y2="104" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <rect x="44" y="12" width="32" height="16" rx="4" stroke-width="2"/>
        <line x1="24" y1="34" x2="96" y2="34" stroke-width="1.8" opacity=".5"/>
        <line x1="60" y1="34" x2="60" y2="62" stroke-width="2.2"/>
        <circle cx="60" cy="68" r="6" stroke-width="2.2"/>
        <line x1="14" y1="84" x2="106" y2="84" stroke-width="2.4"/>
        <rect x="26" y="70" width="14" height="14" rx="3" stroke-width="1.8" opacity=".55"/>
        <rect x="80" y="70" width="14" height="14" rx="3" stroke-width="1.8" opacity=".55"/>
      </g>
      <g fill="{accent}" stroke="none">
        <circle cx="54" cy="20" r="2.2"/><circle cx="60" cy="20" r="2.2" opacity=".35"/><circle cx="66" cy="20" r="2.2" opacity=".35"/>
      </g>
    </svg>'''


def motif_bend(accent="#d9c48f"):
    """A measuring stick that bows the moment you press on it."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="10" y1="104" x2="110" y2="104" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <path d="M18 56 Q60 86 102 56" stroke-width="2.6"/>
        <g stroke-width="1.7" opacity=".7">
          <line x1="30" y1="63" x2="30" y2="70"/>
          <line x1="45" y1="70" x2="45" y2="77"/>
          <line x1="60" y1="72" x2="60" y2="79"/>
          <line x1="75" y1="70" x2="75" y2="77"/>
          <line x1="90" y1="63" x2="90" y2="70"/>
        </g>
        <g stroke-dasharray="4 5" opacity=".3" stroke-width="1.4">
          <line x1="18" y1="56" x2="102" y2="56"/>
        </g>
        <line x1="60" y1="22" x2="60" y2="44" stroke-width="2.3"/>
        <path d="M54 38 L60 45 L66 38" stroke-width="2.3"/>
      </g>
    </svg>'''


def motif_baseline(accent="#d9c48f"):
    """One bar read against two different reference lines: above one, below the other."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="10" y1="102" x2="110" y2="102" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round">
        <rect x="50" y="46" width="20" height="50" rx="4" stroke-width="2.3"/>
        <g stroke-dasharray="5 5" opacity=".55" stroke-width="1.7">
          <line x1="16" y1="72" x2="104" y2="72"/>
        </g>
        <line x1="16" y1="30" x2="104" y2="30" stroke-width="2.1" opacity=".85"/>
        <path d="M26 64 L26 56 M22 60 L26 56 L30 60" stroke-width="1.7" opacity=".6"/>
        <path d="M94 38 L94 46 M90 42 L94 46 L98 42" stroke-width="1.7" opacity=".6"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".75">
        <circle cx="60" cy="46" r="2.6"/>
      </g>
    </svg>'''


def motif_pair(accent="#d9c48f"):
    """A pair of people and a single person with a dashed companion, standing level."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="10" y1="100" x2="110" y2="100" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g stroke-dasharray="4 6" opacity=".3">
        <line x1="10" y1="58" x2="110" y2="58" stroke="{accent}" stroke-width="1.4"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2">
        <circle cx="26" cy="48" r="7"/><path d="M15 90 C15 74 20 66 26 66 C32 66 37 74 37 90"/>
        <circle cx="48" cy="48" r="7"/><path d="M37 90 C37 74 42 66 48 66 C54 66 59 74 59 90"/>
        <circle cx="84" cy="48" r="7"/><path d="M73 90 C73 74 78 66 84 66 C90 66 95 74 95 90"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" stroke-dasharray="4 5" opacity=".5">
        <rect x="99" y="42" width="14" height="14" rx="4"/>
        <line x1="106" y1="56" x2="106" y2="66"/>
        <line x1="99" y1="66" x2="113" y2="66"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".55">
        <circle cx="103" cy="49" r="1.5"/><circle cx="109" cy="49" r="1.5"/>
      </g>
    </svg>'''


def motif_strata(accent="#d9c48f"):
    """Many shallow strokes stopped at the first layer; one shaft cutting through."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-linecap="round">
        <g opacity=".33" stroke-width="1.5">
          <line x1="14" y1="38" x2="106" y2="38"/>
          <line x1="14" y1="52" x2="106" y2="52"/>
          <line x1="14" y1="66" x2="106" y2="66"/>
          <line x1="14" y1="80" x2="106" y2="80"/>
          <line x1="14" y1="94" x2="106" y2="94"/>
        </g>
        <g opacity=".5" stroke-width="1.6">
          <line x1="24" y1="26" x2="24" y2="38"/>
          <line x1="31" y1="26" x2="31" y2="38"/>
          <line x1="38" y1="26" x2="38" y2="38"/>
          <line x1="45" y1="26" x2="45" y2="38"/>
          <line x1="52" y1="26" x2="52" y2="38"/>
        </g>
        <line x1="82" y1="24" x2="82" y2="92" stroke-width="2.6"/>
        <path d="M77 86 L82 93 L87 86" stroke-width="2.2" stroke-linejoin="round"/>
      </g>
      <g fill="{accent}" stroke="none">
        <circle cx="82" cy="38" r="2.4"/><circle cx="82" cy="52" r="2.4"/>
        <circle cx="82" cy="66" r="2.4"/><circle cx="82" cy="80" r="2.4"/>
      </g>
    </svg>'''


def motif_course(accent="#d9c48f"):
    """A planned course stopped by the ice, and a new line turning for home."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="8" y1="104" x2="112" y2="104" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <path d="M68 16 L72 26 L66 34 L72 44 L66 54 L72 64 L66 74 L70 84" stroke-width="1.8" opacity=".5"/>
        <g stroke-dasharray="4 5" opacity=".45" stroke-width="1.7">
          <path d="M22 50 L62 50"/>
        </g>
        <path d="M60 44 L68 50 L60 56" stroke-width="1.9" opacity=".75"/>
        <path d="M64 46 L74 56 M74 46 L64 56" stroke-width="2.1" opacity=".8"/>
        <path d="M58 52 C46 56 36 68 34 82" stroke-width="2.2"/>
        <path d="M29 76 L34 84 L40 78" stroke-width="2"/>
        <circle cx="22" cy="50" r="2.6" fill="{accent}" stroke="none"/>
        <circle cx="34" cy="86" r="2.6" fill="{accent}" stroke="none"/>
      </g>
    </svg>'''


def motif_shadow(accent="#d9c48f"):
    """An approved window and its unrecorded double, with work slipping off-frame."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="8" y1="102" x2="112" y2="102" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <g stroke-dasharray="4 5" opacity=".42" stroke-width="1.8">
          <rect x="46" y="44" width="46" height="44" rx="6"/>
          <line x1="46" y1="56" x2="92" y2="56"/>
          <line x1="56" y1="68" x2="82" y2="68"/>
          <line x1="56" y1="78" x2="74" y2="78"/>
        </g>
        <rect x="24" y="28" width="46" height="44" rx="6" stroke-width="2.3"/>
        <line x1="24" y1="40" x2="70" y2="40" stroke-width="2.1"/>
        <circle cx="31" cy="34" r="1.7" fill="{accent}" stroke="none"/>
        <circle cx="38" cy="34" r="1.7" fill="{accent}" stroke="none"/>
        <line x1="34" y1="52" x2="60" y2="52" stroke-width="1.7" opacity=".8"/>
        <line x1="34" y1="62" x2="52" y2="62" stroke-width="1.7" opacity=".8"/>
        <g stroke-dasharray="3 5" opacity=".55" stroke-width="1.6">
          <path d="M94 66 L110 66"/>
        </g>
        <path d="M106 62 L110.5 66 L106 70" stroke-width="1.6" opacity=".55"/>
      </g>
    </svg>'''


def motif_scatter(accent="#d9c48f"):
    """A target whose hits are spread wide: noise, not bias."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="8" y1="104" x2="112" y2="104" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round">
        <circle cx="58" cy="56" r="34" stroke-width="1.4" opacity=".35"/>
        <circle cx="58" cy="56" r="21" stroke-width="1.4" opacity=".5"/>
        <circle cx="58" cy="56" r="8" stroke-width="1.8" opacity=".8"/>
        <line x1="58" y1="14" x2="58" y2="24" stroke-width="1.3" opacity=".4"/>
        <line x1="58" y1="88" x2="58" y2="98" stroke-width="1.3" opacity=".4"/>
        <line x1="16" y1="56" x2="26" y2="56" stroke-width="1.3" opacity=".4"/>
        <line x1="90" y1="56" x2="100" y2="56" stroke-width="1.3" opacity=".4"/>
        <g stroke-width="2.1">
          <path d="M34 34 L42 42 M42 34 L34 42"/>
          <path d="M74 30 L82 38 M82 30 L74 38"/>
          <path d="M28 70 L36 78 M36 70 L28 78"/>
          <path d="M80 66 L88 74 M88 66 L80 74"/>
          <path d="M54 80 L62 88 M62 80 L54 88"/>
        </g>
      </g>
    </svg>'''


def motif_offload(accent="#d9c48f"):
    """A dense network on one side, thinning into dashed outlines on the other."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="8" y1="100" x2="112" y2="100" stroke="{accent}" stroke-width="1.6" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <path d="M22 44 L42 30 M22 44 L36 62 M42 30 L36 62 M36 62 L24 80 M42 30 L56 48 M36 62 L56 48 M24 80 L36 62" stroke-width="1.7"/>
        <g stroke-dasharray="3 6" opacity=".4" stroke-width="1.4">
          <path d="M80 36 L98 50 M80 36 L84 64 M98 50 L84 64 M84 64 L98 82"/>
        </g>
        <path d="M58 50 C66 52 70 54 75 58" stroke-width="1.6" opacity=".7"/>
        <path d="M75 58 L68.5 57.5 M75 58 L72.5 52" stroke-width="1.6" opacity=".7"/>
      </g>
      <g fill="{accent}" stroke="none">
        <circle cx="22" cy="44" r="2.6"/><circle cx="42" cy="30" r="2.6"/><circle cx="36" cy="62" r="2.6"/>
        <circle cx="24" cy="80" r="2.6"/><circle cx="56" cy="48" r="2.6"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".45">
        <circle cx="80" cy="36" r="2.6"/><circle cx="98" cy="50" r="2.6"/><circle cx="84" cy="64" r="2.6"/><circle cx="98" cy="82" r="2.6"/>
      </g>
    </svg>'''


def motif_frontdoor(accent="#d9c48f"):
    """The people inside unchanged; the doorway they came through narrowing."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-linecap="round">
        <path d="M46 14 L46 106" stroke-width="1.6" opacity=".85"/>
        <path d="M46 14 L104 14 M46 106 L104 106" stroke-width="1.4" opacity=".45"/>
        <path d="M20 22 L46 40" stroke-width="1.6" opacity=".8"/>
        <path d="M20 98 L46 72" stroke-width="1.6" opacity=".8"/>
        <path d="M20 22 L20 98" stroke-width="1.3" opacity=".3" stroke-dasharray="3 6"/>
      </g>
      <g fill="{accent}" stroke="none">
        <circle cx="62" cy="34" r="3.6"/><circle cx="80" cy="34" r="3.6"/><circle cx="98" cy="34" r="3.6"/>
        <circle cx="62" cy="60" r="3.6"/><circle cx="80" cy="60" r="3.6"/><circle cx="98" cy="60" r="3.6"/>
        <circle cx="62" cy="86" r="3.6"/><circle cx="80" cy="86" r="3.6"/><circle cx="98" cy="86" r="3.6"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".26">
        <circle cx="12" cy="44" r="3.2"/><circle cx="12" cy="60" r="3.2"/><circle cx="12" cy="76" r="3.2"/>
      </g>
      <path d="M30 60 L41 60" fill="none" stroke="{accent}" stroke-width="1.5" stroke-linecap="round" opacity=".7"/>
    </svg>'''


def motif_echo(accent="#d9c48f"):
    """What was sent out comes back in the same shape."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="92" y1="16" x2="92" y2="104" stroke="{accent}" stroke-width="1.3" opacity=".3" stroke-dasharray="3 6"/>
      <g fill="none" stroke="{accent}" stroke-linecap="round" opacity=".85">
        <path d="M38 44 A 22 22 0 0 1 38 76" stroke-width="1.6"/>
        <path d="M50 36 A 32 32 0 0 1 50 84" stroke-width="1.5" opacity=".72"/>
        <path d="M62 28 A 42 42 0 0 1 62 92" stroke-width="1.4" opacity=".55"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-linecap="round">
        <path d="M80 44 A 22 22 0 0 0 80 76" stroke-width="1.6" opacity=".85"/>
        <path d="M68 36 A 32 32 0 0 0 68 84" stroke-width="1.5" opacity=".72"/>
        <path d="M56 28 A 42 42 0 0 0 56 92" stroke-width="1.4" opacity=".55"/>
      </g>
      <circle cx="26" cy="60" r="4.2" fill="{accent}" stroke="none"/>
    </svg>'''


def motif_mismatch(accent="#d9c48f"):
    """Six pairs. Four meet; two do not."""
    rows = [(0, True), (1, True), (2, False), (3, True), (4, False), (5, True)]
    out = []
    for i, ok in rows:
        y = 24 + i * 14.4
        if ok:
            out.append(f'<circle cx="52" cy="{y:.1f}" r="3.4"/><circle cx="68" cy="{y:.1f}" r="3.4"/>')
        else:
            out.append(f'<circle cx="30" cy="{y:.1f}" r="3.4"/><circle cx="90" cy="{y:.1f}" r="3.4"/>')
    dots = "".join(out)
    gaps = "".join(
        f'<path d="M35 {24 + i * 14.4:.1f} L85 {24 + i * 14.4:.1f}"/>'
        for i, ok in rows if not ok
    )
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".3" stroke-dasharray="3 5" stroke-linecap="round">
        {gaps}
      </g>
      <g fill="{accent}" stroke="none" opacity=".9">
        {dots}
      </g>
      <line x1="60" y1="14" x2="60" y2="106" stroke="{accent}" stroke-width="1.2" opacity=".22"/>
    </svg>'''


def motif_reorder(accent="#d9c48f"):
    """The same four items, ranked again. One falls from the top; one rises."""
    old = [38, 30, 24, 18]          # bar widths, left column, descending
    new = [30, 24, 38, 18]          # same bars, re-ranked
    left = "".join(
        f'<rect x="{10}" y="{24 + i * 22}" width="{w}" height="6" rx="3"/>'
        for i, w in enumerate(old)
    )
    right = "".join(
        f'<rect x="{110 - w}" y="{24 + i * 22}" width="{w}" height="6" rx="3"/>'
        for i, w in enumerate(new)
    )
    # old index -> new index for each bar width
    links = "".join(
        f'<path d="M{10 + old[i] + 4} {27 + i * 22} C 60 {27 + i * 22}, 60 {27 + j * 22}, {106 - new[j] - 4} {27 + j * 22}"/>'
        for i, j in ((0, 2), (1, 0), (2, 1), (3, 3))
    )
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".5" stroke-linecap="round">
        {links}
      </g>
      <g fill="{accent}" stroke="none" opacity=".58">
        {left}
      </g>
      <g fill="{accent}" stroke="none">
        {right}
      </g>
    </svg>'''


def motif_podium(accent="#d9c48f"):
    """One place to stand on, and a climb that stops at its wall."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="12" y1="96" x2="108" y2="96" stroke="{accent}" stroke-width="1.4" opacity=".45" stroke-linecap="round"/>
      <rect x="50" y="42" width="20" height="54" fill="{accent}" opacity=".16"/>
      <rect x="50" y="42" width="20" height="54" fill="none" stroke="{accent}" stroke-width="1.5" opacity=".7"/>
      <circle cx="60" cy="32" r="5" fill="{accent}" stroke="none"/>
      <g fill="{accent}" stroke="none" opacity=".3">
        <circle cx="22" cy="88" r="3.4"/><circle cx="36" cy="88" r="3.4"/>
        <circle cx="84" cy="88" r="3.4"/><circle cx="98" cy="88" r="3.4"/>
      </g>
      <path d="M38 83 L46 66" fill="none" stroke="{accent}" stroke-width="1.4" opacity=".5"
        stroke-linecap="round" stroke-dasharray="4 5"/>
    </svg>'''


def motif_fattail(accent="#d9c48f"):
    """A bulk of small values, a mean marker, and a tail that keeps going."""
    bars = [(16, 10), (24, 26), (32, 44), (40, 34), (48, 22), (56, 14), (64, 9),
            (72, 6), (80, 5), (88, 4), (96, 4), (104, 3)]
    rects = "".join(
        f'<rect x="{x - 3}" y="{96 - h}" width="6" height="{h}" rx="1.5"/>'
        for x, h in bars
    )
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="10" y1="96" x2="112" y2="96" stroke="{accent}" stroke-width="1.4" opacity=".45" stroke-linecap="round"/>
      <g fill="{accent}" stroke="none" opacity=".82">
        {rects}
      </g>
      <line x1="38" y1="22" x2="38" y2="100" stroke="{accent}" stroke-width="1.4" opacity=".9" stroke-dasharray="4 4"/>
      <circle cx="38" cy="20" r="3" fill="{accent}" stroke="none"/>
      <path d="M100 74 L112 74" fill="none" stroke="{accent}" stroke-width="1.3" opacity=".5" stroke-linecap="round" stroke-dasharray="3 4"/>
    </svg>'''


def motif_retain(accent="#d9c48f"):
    """Two groups split by a coin. One keeps more of its people."""
    def col(x, lost):
        out = []
        for i in range(9):
            cx = x + (i % 3) * 13
            cy = 34 + (i // 3) * 16
            faded = i >= 9 - lost
            o = '.22' if faded else '.9'
            out.append(f'<circle cx="{cx}" cy="{cy}" r="3.6" opacity="{o}"/>')
        return "".join(out)
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="60" y1="14" x2="60" y2="106" stroke="{accent}" stroke-width="1.3" opacity=".3" stroke-dasharray="3 6"/>
      <g fill="{accent}" stroke="none">
        {col(13, 3)}
      </g>
      <g fill="{accent}" stroke="none">
        {col(70, 1)}
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.4" stroke-linecap="round" opacity=".55">
        <path d="M20 92 L46 92"/>
        <path d="M77 92 L103 92"/>
      </g>
    </svg>'''


def motif_tipping(accent="#d9c48f"):
    """Below the line almost nothing moves; above it, the whole row goes over."""
    def row(y, committed, converted):
        out = []
        for i in range(20):
            cx = 12 + i * 5.1
            if i < committed:
                out.append(f'<circle cx="{cx:.1f}" cy="{y}" r="2.6" opacity="1"/>')
            elif i < committed + converted:
                out.append(f'<circle cx="{cx:.1f}" cy="{y}" r="2.6" opacity=".72"/>')
            else:
                out.append(f'<circle cx="{cx:.1f}" cy="{y}" r="2.2" opacity=".2"/>')
        return "".join(out)
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="{accent}" stroke="none">
        {row(40, 4, 1)}
      </g>
      <g fill="{accent}" stroke="none">
        {row(80, 5, 15)}
      </g>
      <line x1="10" y1="60" x2="110" y2="60" stroke="{accent}" stroke-width="1.3" opacity=".4" stroke-dasharray="4 5"/>
      <g fill="none" stroke="{accent}" stroke-width="1.4" stroke-linecap="round" opacity=".75">
        <path d="M34 50 L34 70"/>
        <path d="M30 66 L34 70 L38 66"/>
      </g>
    </svg>'''


def motif_untallied(accent="#d9c48f"):
    """Six pieces of work; four get a mark in the ledger, two do not."""
    rows = [True, True, False, True, False, True]
    out = []
    for i, counted in enumerate(rows):
        y = 26 + i * 14
        out.append(f'<rect x="18" y="{y - 3}" width="54" height="6" rx="3" '
                   f'fill="{accent}" opacity="{".85" if counted else ".38"}"/>')
        if counted:
            out.append(f'<path d="M84 {y} l4 4 l8 -9" fill="none" stroke="{accent}" '
                       f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            out.append(f'<path d="M84 {y} l12 0" fill="none" stroke="{accent}" stroke-width="1.4" '
                       f'stroke-linecap="round" opacity=".22" stroke-dasharray="2 4"/>')
    body = "".join(out)
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="78" y1="16" x2="78" y2="104" stroke="{accent}" stroke-width="1.2" opacity=".25"/>
      {body}
    </svg>'''


def motif_twopaths(accent="#d9c48f"):
    """Two entry paths to the same job. One starts higher and the lines never meet."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="14" y1="100" x2="110" y2="100" stroke="{accent}" stroke-width="1.3" opacity=".4" stroke-linecap="round"/>
      <path d="M22 38 L104 30" fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round"/>
      <path d="M22 78 L104 56" fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round" opacity=".55"/>
      <circle cx="22" cy="38" r="4" fill="{accent}" stroke="none"/>
      <circle cx="22" cy="78" r="4" fill="{accent}" stroke="none" opacity=".55"/>
      <g stroke="{accent}" stroke-width="1.3" fill="none" opacity=".6" stroke-linecap="round">
        <path d="M92 32 L92 54" stroke-dasharray="3 4"/>
        <path d="M88 36 L92 32 L96 36"/>
        <path d="M88 50 L92 54 L96 50"/>
      </g>
    </svg>'''


def motif_promote(accent="#d9c48f"):
    """The tallest bar is lifted out of the row, and up there it is the shortest."""
    bars = [(18, 22), (31, 34), (44, 52), (57, 28), (70, 18)]
    row = "".join(
        f'<rect x="{x}" y="{96 - h}" width="9" height="{h}" rx="2" opacity="{".9" if h == 52 else ".4"}"/>'
        for x, h in bars
    )
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <line x1="12" y1="96" x2="108" y2="96" stroke="{accent}" stroke-width="1.3" opacity=".4" stroke-linecap="round"/>
      <g fill="{accent}" stroke="none">
        {row}
      </g>
      <line x1="86" y1="52" x2="108" y2="52" stroke="{accent}" stroke-width="1.3" opacity=".45" stroke-linecap="round"/>
      <rect x="93" y="41" width="9" height="11" rx="2" fill="{accent}" opacity=".9"/>
      <g fill="none" stroke="{accent}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" opacity=".7">
        <path d="M53 38 C 66 24, 80 24, 95 32" stroke-dasharray="4 4"/>
        <path d="M91 27 L96 33 L89 35"/>
      </g>
    </svg>'''


def motif_smoothed(accent="#d9c48f"):
    """The same route twice: once with every snag, once remembered as a smooth line."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">
        <path d="M16 44 L30 44 L30 32 L46 32 L46 50 L62 50 L62 36 L78 36 L78 46 L92 46 L92 38 L104 38"
              stroke-width="1.9" opacity=".85"/>
        <path d="M16 84 C 44 84, 76 76, 104 76" stroke-width="1.9" opacity=".85"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".8">
        <circle cx="30" cy="44" r="2.6"/><circle cx="46" cy="32" r="2.6"/><circle cx="62" cy="50" r="2.6"/>
        <circle cx="78" cy="36" r="2.6"/><circle cx="92" cy="46" r="2.6"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".2">
        <circle cx="34" cy="83" r="2.4"/><circle cx="52" cy="81" r="2.4"/><circle cx="70" cy="79" r="2.4"/>
        <circle cx="88" cy="77" r="2.4"/>
      </g>
      <circle cx="16" cy="44" r="3.6" fill="{accent}" stroke="none"/>
      <circle cx="16" cy="84" r="3.6" fill="{accent}" stroke="none"/>
    </svg>'''


def motif_addbias(accent="#d9c48f"):
    """Two routes out of the same stack. The one that adds is lit; the one that removes is not."""
    stack = "".join(
        f'<rect x="46" y="{84 - i * 11}" width="28" height="9" rx="2"/>' for i in range(4)
    )
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="{accent}" stroke="none" opacity=".75">
        {stack}
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" opacity=".9">
        <path d="M78 46 L96 34"/>
        <path d="M90 34 L97 33 L96 40"/>
      </g>
      <rect x="92" y="18" width="22" height="9" rx="2" fill="{accent}" opacity=".9"/>
      <g fill="none" stroke="{accent}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"
         opacity=".22" stroke-dasharray="4 4">
        <path d="M42 70 L22 82"/>
      </g>
      <rect x="6" y="84" width="22" height="9" rx="2" fill="none" stroke="{accent}" stroke-width="1.2"
            opacity=".22" stroke-dasharray="3 3"/>
    </svg>'''


def motif_losthour(accent="#d9c48f"):
    """A notch cut out of the night, and the spike it leaves in the day."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <rect x="12" y="28" width="60" height="12" rx="3" fill="{accent}" opacity=".8"/>
      <rect x="72" y="28" width="14" height="12" rx="3" fill="none" stroke="{accent}"
            stroke-width="1.3" stroke-dasharray="3 3" opacity=".3"/>
      <rect x="86" y="28" width="22" height="12" rx="3" fill="{accent}" opacity=".8"/>
      <g fill="none" stroke="{accent}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" opacity=".6">
        <path d="M79 46 L79 62"/>
        <path d="M75 58 L79 62 L83 58"/>
      </g>
      <line x1="12" y1="96" x2="108" y2="96" stroke="{accent}" stroke-width="1.3" opacity=".4" stroke-linecap="round"/>
      <path d="M12 90 L34 90 L48 88 L62 86 L74 84 L79 70 L86 86 L96 88 L108 88"
            fill="none" stroke="{accent}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>'''


def motif_overprecise(accent="#d9c48f"):
    """A narrow claimed interval inside the wide range the answer actually sits in."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".28" stroke-linecap="round">
        <path d="M14 70 L106 70"/>
        <path d="M14 63 L14 77"/>
        <path d="M106 63 L106 77"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="2.1" opacity=".95" stroke-linecap="round">
        <path d="M50 70 L70 70"/>
        <path d="M50 62 L50 78"/>
        <path d="M70 62 L70 78"/>
      </g>
      <circle cx="88" cy="70" r="3.6" fill="{accent}" stroke="none" opacity=".85"/>
      <g fill="none" stroke="{accent}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" opacity=".7">
        <path d="M40 38 L40 26"/><path d="M36 30 L40 26 L44 30"/>
        <path d="M80 26 L80 38"/><path d="M76 34 L80 38 L84 34"/>
      </g>
    </svg>'''


def motif_drawn(accent="#d9c48f"):
    """Installed capability as an outline, the drawn share as fill. One team gets most of it."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.2" opacity=".26">
        <rect x="23" y="32" width="12" height="60" rx="1.5"/>
        <rect x="45" y="32" width="12" height="60" rx="1.5"/>
        <rect x="67" y="32" width="12" height="60" rx="1.5"/>
        <rect x="89" y="32" width="12" height="60" rx="1.5"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".9">
        <rect x="23" y="64" width="12" height="28" rx="1.5"/>
        <rect x="45" y="66" width="12" height="26" rx="1.5"/>
        <rect x="67" y="61" width="12" height="31" rx="1.5"/>
        <rect x="89" y="40" width="12" height="52" rx="1.5"/>
      </g>
      <path d="M14 32 L106 32" fill="none" stroke="{accent}" stroke-width="1.1"
            opacity=".5" stroke-dasharray="3 3"/>
      <path d="M14 92 L106 92" fill="none" stroke="{accent}" stroke-width="1.3"
            opacity=".75" stroke-linecap="round"/>
    </svg>'''


def motif_sidedoor(accent="#d9c48f"):
    """Two entrances, and the help that waits beyond each one."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".3">
        <path d="M30 40 L30 86 L54 86 L54 40 Z"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".9" stroke-linecap="round">
        <path d="M78 52 L78 86 L98 86 L98 52 Z"/>
        <path d="M66 69 L76 69"/><path d="M72 65 L76 69 L72 73"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="2" opacity=".85" stroke-linecap="round">
        <path d="M30 96 L54 96"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="2" opacity=".45" stroke-linecap="round" stroke-dasharray="2 4">
        <path d="M78 96 L87 96"/>
      </g>
    </svg>'''


def motif_fitgap(accent="#d9c48f"):
    """The same piece, fitting one frame and not the other."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".9" stroke-linejoin="round">
        <path d="M24 46 L48 46 L48 74 L24 74 Z"/>
        <path d="M30 52 L42 52 L42 68 L30 68 Z" opacity=".55"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".45" stroke-linejoin="round">
        <path d="M72 46 L96 46 L96 74 L72 74 Z"/>
      </g>
      <g fill="{accent}" stroke="none" opacity=".9">
        <rect x="78" y="56" width="12" height="16" rx="1.5"/>
      </g>
      <path d="M78 52 L90 52" fill="none" stroke="{accent}" stroke-width="1.4"
            opacity=".5" stroke-dasharray="2 3"/>
      <path d="M36 88 L36 96" fill="none" stroke="{accent}" stroke-width="1.4" opacity=".7" stroke-linecap="round"/>
      <path d="M84 88 L84 96" fill="none" stroke="{accent}" stroke-width="1.4" opacity=".35" stroke-linecap="round"/>
    </svg>'''


def motif_raisedbar(accent="#d9c48f"):
    """The same crossbar, hung higher on one side."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.2" opacity=".28">
        <path d="M28 92 L28 44"/><path d="M58 92 L58 44"/>
        <path d="M70 92 L70 44"/><path d="M100 92 L100 44"/>
        <path d="M18 92 L108 92"/>
      </g>
      <path d="M28 72 L58 72" fill="none" stroke="{accent}" stroke-width="2.3"
            opacity=".9" stroke-linecap="round"/>
      <path d="M70 52 L100 52" fill="none" stroke="{accent}" stroke-width="2.3"
            opacity=".9" stroke-linecap="round"/>
      <g fill="none" stroke="{accent}" stroke-width="1.4" opacity=".7" stroke-linecap="round">
        <path d="M85 40 L85 30"/><path d="M81 34 L85 30 L89 34"/>
      </g>
    </svg>'''


def motif_mic(accent="#d9c48f"):
    """Lines gathering on one person, then handed across."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <circle cx="38" cy="62" r="7" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".9"/>
      <circle cx="82" cy="62" r="7" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".9"/>
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".35" stroke-linecap="round">
        <path d="M22 40 L34 56"/><path d="M38 34 L38 53"/><path d="M54 40 L42 56"/>
      </g>
      <path d="M47 58 Q60 44 73 58" fill="none" stroke="{accent}" stroke-width="1.8"
            opacity=".95" stroke-linecap="round"/>
      <path d="M69 54 L73 58 L69 62" fill="none" stroke="{accent}" stroke-width="1.8"
            opacity=".95" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M26 88 L94 88" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".3"/>
    </svg>'''


def motif_override(accent="#d9c48f"):
    """The machine's line, crossed and sent elsewhere."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <rect x="22" y="52" width="24" height="20" rx="2" fill="none"
            stroke="{accent}" stroke-width="1.5" opacity=".9"/>
      <path d="M46 62 L86 62" fill="none" stroke="{accent}" stroke-width="1.5"
            opacity=".35" stroke-dasharray="3 3"/>
      <circle cx="90" cy="62" r="3.2" fill="{accent}" stroke="none" opacity=".35"/>
      <path d="M62 62 L86 40" fill="none" stroke="{accent}" stroke-width="2"
            opacity=".95" stroke-linecap="round"/>
      <path d="M80 40 L86 40 L86 46" fill="none" stroke="{accent}" stroke-width="2"
            opacity=".95" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M56 78 L68 90" fill="none" stroke="{accent}" stroke-width="1.5" opacity=".6" stroke-linecap="round"/>
      <path d="M68 78 L56 90" fill="none" stroke="{accent}" stroke-width="1.5" opacity=".6" stroke-linecap="round"/>
    </svg>'''


def motif_widen(accent="#d9c48f"):
    """A narrow fan opening into a wide one."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".85" stroke-linecap="round">
        <path d="M34 60 L58 52"/><path d="M34 60 L58 68"/>
      </g>
      <circle cx="32" cy="60" r="3" fill="{accent}" stroke="none" opacity=".9"/>
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".9" stroke-linecap="round">
        <path d="M72 60 L104 32"/><path d="M72 60 L104 48"/>
        <path d="M72 60 L104 72"/><path d="M72 60 L104 88"/>
      </g>
      <circle cx="70" cy="60" r="3" fill="{accent}" stroke="none" opacity=".9"/>
      <path d="M58 60 L68 60" fill="none" stroke="{accent}" stroke-width="1.3"
            opacity=".45" stroke-dasharray="2 3"/>
    </svg>'''


def motif_earlyscale(accent="#d9c48f"):
    """A curve that rises early and breaks, beside one that starts late and holds."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M20 88 Q34 46 48 36" fill="none" stroke="{accent}"
            stroke-width="1.8" opacity=".85" stroke-linecap="round"/>
      <g fill="none" stroke="{accent}" stroke-width="1.6" opacity=".9" stroke-linecap="round">
        <path d="M44 30 L54 42"/><path d="M54 30 L44 42"/>
      </g>
      <path d="M20 88 L56 84 Q84 80 102 38" fill="none" stroke="{accent}"
            stroke-width="2.1" opacity=".55" stroke-linecap="round"/>
      <circle cx="56" cy="84" r="2.8" fill="{accent}" stroke="none" opacity=".8"/>
      <path d="M16 92 L108 92" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".3"/>
    </svg>'''


def motif_repeat(accent="#d9c48f"):
    """One large circle, and a chain of smaller ones that keep coming."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <circle cx="38" cy="62" r="15" fill="none" stroke="{accent}"
            stroke-width="1.9" opacity=".9"/>
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".85">
        <circle cx="72" cy="62" r="6"/><circle cx="88" cy="62" r="6"/><circle cx="104" cy="62" r="6"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.2" opacity=".45" stroke-linecap="round">
        <path d="M78 62 L82 62"/><path d="M94 62 L98 62"/>
      </g>
      <path d="M56 62 L64 62" fill="none" stroke="{accent}" stroke-width="1.3"
            opacity=".4" stroke-dasharray="2 3"/>
      <path d="M23 86 L53 86" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".3"/>
      <path d="M66 86 L110 86" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".3"/>
    </svg>'''


def motif_leash(accent="#d9c48f"):
    """An unopened envelope, a slack line that still reaches the person — and the one beside them."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".85" stroke-linejoin="round">
        <rect x="18" y="48" width="26" height="18" rx="1.5"/>
        <path d="M18 48 L31 59 L44 48"/>
      </g>
      <path d="M44 62 Q58 82 72 66" fill="none" stroke="{accent}" stroke-width="1.5"
            opacity=".7" stroke-dasharray="3 3" stroke-linecap="round"/>
      <circle cx="76" cy="64" r="5.5" fill="none" stroke="{accent}" stroke-width="1.7" opacity=".95"/>
      <path d="M82 64 Q90 72 97 66" fill="none" stroke="{accent}" stroke-width="1.3"
            opacity=".45" stroke-dasharray="2 3" stroke-linecap="round"/>
      <circle cx="100" cy="64" r="4" fill="none" stroke="{accent}" stroke-width="1.4" opacity=".55"/>
      <path d="M14 86 L106 86" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".25"/>
    </svg>'''


def motif_constraint(accent="#d9c48f"):
    """A chain with one narrow link; below it, that link is wide and the narrow one has moved downstream."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".9">
        <rect x="18" y="38" width="20" height="14" rx="1.5"/>
        <rect x="42" y="42" width="20" height="6" rx="1.5"/>
        <rect x="66" y="38" width="20" height="14" rx="1.5"/>
        <rect x="90" y="38" width="14" height="14" rx="1.5"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.4" opacity=".45">
        <rect x="18" y="72" width="20" height="14" rx="1.5"/>
        <rect x="42" y="72" width="20" height="14" rx="1.5"/>
        <rect x="66" y="72" width="20" height="14" rx="1.5"/>
      </g>
      <rect x="90" y="76" width="14" height="6" rx="1.5" fill="none"
            stroke="{accent}" stroke-width="1.6" opacity=".95"/>
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".6" stroke-linecap="round"
         stroke-linejoin="round">
        <path d="M52 56 L52 66"/><path d="M48 62 L52 66 L56 62"/>
      </g>
    </svg>'''


def motif_fourgates(accent="#d9c48f"):
    """Four questions lined up at the gate; past it, four answers scattering on their own."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.8" opacity=".9" stroke-linecap="round">
        <path d="M20 38 L38 38"/><path d="M20 52 L38 52"/>
        <path d="M20 66 L38 66"/><path d="M20 80 L38 80"/>
      </g>
      <path d="M56 26 L56 94" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".8"/>
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".42" stroke-linecap="round"
         stroke-dasharray="3 3">
        <path d="M56 59 L100 30"/><path d="M56 59 L104 54"/>
        <path d="M56 59 L104 70"/><path d="M56 59 L98 92"/>
      </g>
      <circle cx="56" cy="59" r="2.6" fill="{accent}" stroke="none" opacity=".9"/>
    </svg>'''


def motif_summoned(accent="#d9c48f"):
    """A door opened from the inside; what came through is still there, and the door is barred."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".75" stroke-linecap="round">
        <path d="M88 34 L88 86"/><path d="M104 34 L104 86"/><path d="M88 34 L104 34"/>
      </g>
      <path d="M96 44 L96 76" fill="none" stroke="{accent}" stroke-width="2.1"
            opacity=".95" stroke-linecap="round"/>
      <path d="M84 60 L62 60" fill="none" stroke="{accent}" stroke-width="1.3"
            opacity=".4" stroke-dasharray="3 3" stroke-linecap="round"/>
      <circle cx="52" cy="60" r="13" fill="none" stroke="{accent}" stroke-width="1.9" opacity=".95"/>
      <circle cx="24" cy="60" r="5" fill="none" stroke="{accent}" stroke-width="1.5" opacity=".6"/>
      <path d="M16 86 L108 86" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".25"/>
    </svg>'''


def motif_trajectory(accent="#d9c48f"):
    """What a newcomer sees is the end point; the climb that led there is dashed out."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M16 100 L108 100" fill="none" stroke="{accent}" stroke-width="1.1" opacity=".22"/>
      <path d="M20 100 L20 30" fill="none" stroke="{accent}" stroke-width="1.1" opacity=".22"/>
      <path d="M24 90 C48 88, 70 70, 94 36" fill="none" stroke="{accent}" stroke-width="1.8"
            opacity=".5" stroke-dasharray="3 5" stroke-linecap="round"/>
      <path d="M74 36 L108 36" fill="none" stroke="{accent}" stroke-width="1.3"
            opacity=".4" stroke-linecap="round"/>
      <circle cx="94" cy="36" r="5.2" fill="{accent}" opacity=".95"/>
      <circle cx="24" cy="90" r="3.4" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".8"/>
    </svg>'''


def motif_twoways(accent="#d9c48f"):
    """One act of disclosure, two opposite directions depending on who can see."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M22 60 L52 60" fill="none" stroke="{accent}" stroke-width="1.3" opacity=".4"
            stroke-linecap="round"/>
      <circle cx="58" cy="60" r="6" fill="none" stroke="{accent}" stroke-width="2" opacity=".95"/>
      <g fill="none" stroke="{accent}" stroke-width="1.8" opacity=".85" stroke-linecap="round"
         stroke-linejoin="round">
        <path d="M66 54 L98 32"/><path d="M98 32 L88 32"/><path d="M98 32 L98 42"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.8" opacity=".5" stroke-linecap="round"
         stroke-linejoin="round">
        <path d="M66 66 L98 88"/><path d="M98 88 L88 88"/><path d="M98 88 L98 78"/>
      </g>
    </svg>'''


def motif_flatline(accent="#d9c48f"):
    """The day arcs over; the expected decline is dashed, what was measured stays flat."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M18 92 A 42 42 0 0 1 102 92" fill="none" stroke="{accent}" stroke-width="1.1"
            opacity=".22"/>
      <path d="M22 46 L100 86" fill="none" stroke="{accent}" stroke-width="1.5" opacity=".42"
            stroke-dasharray="4 5" stroke-linecap="round"/>
      <path d="M22 64 L100 64" fill="none" stroke="{accent}" stroke-width="2.3" opacity=".95"
            stroke-linecap="round"/>
      <circle cx="22" cy="64" r="3.2" fill="{accent}" opacity=".9"/>
      <circle cx="100" cy="64" r="3.2" fill="{accent}" opacity=".9"/>
    </svg>'''


def motif_cadence(accent="#d9c48f"):
    """Stacked circling gives way to one even beat."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.2" opacity=".25">
        <ellipse cx="38" cy="36" rx="18" ry="6"/><ellipse cx="38" cy="48" rx="18" ry="6"/>
        <ellipse cx="38" cy="60" rx="18" ry="6"/>
      </g>
      <path d="M22 26 L56 70" fill="none" stroke="{accent}" stroke-width="1.5" opacity=".55"
            stroke-linecap="round"/>
      <path d="M16 92 L108 92" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-width="2" opacity=".95" stroke-linecap="round">
        <path d="M24 84 L24 100"/><path d="M38 84 L38 100"/><path d="M52 84 L52 100"/>
        <path d="M66 84 L66 100"/><path d="M80 84 L80 100"/><path d="M94 84 L94 100"/>
      </g>
    </svg>'''


def motif_onegate(accent="#d9c48f"):
    """Every path runs through the same gate, so one rejection is every rejection."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".45" stroke-linecap="round">
        <path d="M18 30 L58 56"/><path d="M18 48 L58 58"/><path d="M18 72 L58 62"/>
        <path d="M18 90 L58 64"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="2.2" opacity=".95" stroke-linecap="round">
        <path d="M64 38 L64 54"/><path d="M64 66 L64 82"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".3" stroke-linecap="round">
        <path d="M70 60 L102 36"/><path d="M70 60 L102 60"/><path d="M70 60 L102 84"/>
      </g>
      <path d="M58 60 L40 60" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".7"
            stroke-dasharray="3 3" stroke-linecap="round"/>
      <circle cx="34" cy="60" r="4" fill="none" stroke="{accent}" stroke-width="1.7" opacity=".85"/>
    </svg>'''


def motif_nocontrol(accent="#d9c48f"):
    """Two arms to compare; the one you measure against thins out and never arrives."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M24 46 L102 46" fill="none" stroke="{accent}" stroke-width="2.1" opacity=".95"
            stroke-linecap="round"/>
      <circle cx="24" cy="46" r="3.2" fill="{accent}" opacity=".95"/>
      <circle cx="102" cy="46" r="3.2" fill="{accent}" opacity=".95"/>
      <path d="M24 80 L56 80" fill="none" stroke="{accent}" stroke-width="2" opacity=".6"
            stroke-linecap="round"/>
      <path d="M58 80 L94 80" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".28"
            stroke-dasharray="2 7" stroke-linecap="round"/>
      <circle cx="24" cy="80" r="3.2" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".7"/>
      <path d="M16 40 L16 86" fill="none" stroke="{accent}" stroke-width="1.4" opacity=".5"
            stroke-linecap="round"/>
      <path d="M110 40 L110 53" fill="none" stroke="{accent}" stroke-width="1.4" opacity=".5"
            stroke-linecap="round"/>
    </svg>'''


def motif_scoped(accent="#d9c48f"):
    """The whole capability is dashed out; the box they chose to test is small, and it passes."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <circle cx="62" cy="58" r="34" fill="none" stroke="{accent}" stroke-width="1.3"
              opacity=".3" stroke-dasharray="4 5"/>
      <rect x="48" y="44" width="28" height="28" fill="none" stroke="{accent}"
            stroke-width="2.1" opacity=".95"/>
      <path d="M14 58 L42 58" fill="none" stroke="{accent}" stroke-width="1.4" opacity=".45"
            stroke-dasharray="3 4" stroke-linecap="round"/>
      <path d="M54 58 L60 64 L71 50" fill="none" stroke="{accent}" stroke-width="2"
            opacity=".9" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M62 24 L62 18 M62 98 L62 104" fill="none" stroke="{accent}" stroke-width="1.2"
            opacity=".3" stroke-linecap="round"/>
    </svg>'''


def motif_relay(accent="#d9c48f"):
    """One team the whole way, against a chain of jurisdictions with a joint that fails."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M18 40 C44 28, 78 28, 102 40" fill="none" stroke="{accent}" stroke-width="2"
            opacity=".9" stroke-linecap="round"/>
      <circle cx="18" cy="40" r="3.2" fill="{accent}" opacity=".9"/>
      <circle cx="102" cy="40" r="3.2" fill="{accent}" opacity=".9"/>
      <g fill="none" stroke="{accent}" stroke-width="2" opacity=".75" stroke-linecap="round">
        <path d="M18 84 L33 84"/><path d="M41 84 L56 84"/><path d="M64 84 L79 84"/>
      </g>
      <path d="M89 84 L102 84" fill="none" stroke="{accent}" stroke-width="2" opacity=".2"
            stroke-dasharray="2 4" stroke-linecap="round"/>
      <g fill="none" stroke="{accent}" stroke-width="1.3" opacity=".55" stroke-linecap="round">
        <path d="M37 76 L37 92"/><path d="M60 76 L60 92"/><path d="M84 76 L84 92"/>
      </g>
      <circle cx="18" cy="84" r="3.2" fill="{accent}" opacity=".9"/>
      <circle cx="102" cy="84" r="3.2" fill="none" stroke="{accent}" stroke-width="1.5" opacity=".35"/>
    </svg>'''


def motif_mixedin(accent="#d9c48f"):
    """The span called overconfidence; its lower part is ability, which the ruler never removed."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M18 36 L96 36" fill="none" stroke="{accent}" stroke-width="2.1" opacity=".95"
            stroke-linecap="round"/>
      <path d="M18 60 L96 60" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".45"
            stroke-dasharray="4 4" stroke-linecap="round"/>
      <path d="M18 80 L96 80" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".7"
            stroke-linecap="round"/>
      <path d="M104 36 L104 80" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".4"
            stroke-linecap="round"/>
      <path d="M104 60 L104 80" fill="none" stroke="{accent}" stroke-width="2.6" opacity=".95"
            stroke-linecap="round"/>
      <path d="M100 36 L108 36 M100 80 L108 80" fill="none" stroke="{accent}" stroke-width="1.2"
            opacity=".4" stroke-linecap="round"/>
    </svg>'''


def motif_samereturn(accent="#d9c48f"):
    """The same signal sent twice; the return is not the same length."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M14 100 L106 100" fill="none" stroke="{accent}" stroke-width="1.1" opacity=".25"/>
      <rect x="26" y="80" width="18" height="18" fill="none" stroke="{accent}"
            stroke-width="1.8" opacity=".85"/>
      <rect x="78" y="80" width="18" height="18" fill="none" stroke="{accent}"
            stroke-width="1.8" opacity=".85"/>
      <g fill="none" stroke="{accent}" stroke-width="2.1" opacity=".95" stroke-linecap="round"
         stroke-linejoin="round">
        <path d="M35 74 L35 32"/><path d="M29 38 L35 32 L41 38"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="2.1" opacity=".45" stroke-linecap="round"
         stroke-linejoin="round">
        <path d="M87 74 L87 64"/><path d="M81 70 L87 64 L93 70"/>
      </g>
    </svg>'''


def motif_prefilled(accent="#d9c48f"):
    """An empty form and a pre-filled one; only the second comes back."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <rect x="14" y="26" width="36" height="50" fill="none" stroke="{accent}"
            stroke-width="1.4" opacity=".35"/>
      <g fill="none" stroke="{accent}" stroke-width="1.2" opacity=".2" stroke-dasharray="3 3">
        <path d="M21 40 L43 40"/><path d="M21 50 L43 50"/><path d="M21 60 L43 60"/>
      </g>
      <rect x="68" y="26" width="36" height="50" fill="none" stroke="{accent}"
            stroke-width="1.9" opacity=".95"/>
      <g fill="none" stroke="{accent}" stroke-width="1.6" opacity=".8" stroke-linecap="round">
        <path d="M75 40 L97 40"/><path d="M75 50 L92 50"/><path d="M75 60 L97 60"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.8" opacity=".9" stroke-linecap="round"
         stroke-linejoin="round">
        <path d="M86 84 C86 98, 52 98, 40 98"/><path d="M47 92 L40 98 L47 104"/>
      </g>
    </svg>'''


def motif_gainsplit(accent="#d9c48f"):
    """One tool handed to everyone at the same moment; the lines leave together and do not stay together."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M16 70 L46 70" fill="none" stroke="{accent}" stroke-width="2" opacity=".55"
            stroke-linecap="round"/>
      <path d="M46 26 L46 98" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".28"
            stroke-dasharray="3 4"/>
      <path d="M46 70 L104 34" fill="none" stroke="{accent}" stroke-width="2.3" opacity=".95"
            stroke-linecap="round"/>
      <path d="M46 70 L104 66" fill="none" stroke="{accent}" stroke-width="2" opacity=".4"
            stroke-linecap="round"/>
      <circle cx="46" cy="70" r="3.4" fill="{accent}" opacity=".9"/>
      <circle cx="104" cy="34" r="3" fill="{accent}" opacity=".9"/>
      <circle cx="104" cy="66" r="3" fill="none" stroke="{accent}" stroke-width="1.5" opacity=".45"/>
    </svg>'''


def motif_manydesigns(accent="#d9c48f"):
    """Many independent attempts, all the same small height, against one tall expectation."""
    bars = "".join(
        f'<path d="M{x} 94 L{x} 84"/>' for x in range(16, 105, 8)
    )
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M12 94 L108 94" fill="none" stroke="{accent}" stroke-width="1.1" opacity=".3"/>
      <g fill="none" stroke="{accent}" stroke-width="2.2" opacity=".9" stroke-linecap="round">
        {bars}
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".35" stroke-linecap="round"
         stroke-linejoin="round" stroke-dasharray="4 5">
        <path d="M60 84 L60 28"/>
      </g>
      <path d="M54 34 L60 28 L66 34" fill="none" stroke="{accent}" stroke-width="1.5"
            opacity=".35" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>'''


def motif_falsealarm(accent="#d9c48f"):
    """The one alarm that was wrong is loud; the quiet correct days leave no mark."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M16 88 L104 88" fill="none" stroke="{accent}" stroke-width="1.1" opacity=".25"/>
      <path d="M26 80 L44 44 L62 80 Z" fill="none" stroke="{accent}" stroke-width="2.1"
            opacity=".95" stroke-linejoin="round"/>
      <path d="M44 58 L44 68" fill="none" stroke="{accent}" stroke-width="2"
            opacity=".95" stroke-linecap="round"/>
      <circle cx="44" cy="74" r="1.6" fill="{accent}" opacity=".95"/>
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".22">
        <circle cx="76" cy="78" r="4"/><circle cx="88" cy="78" r="4"/><circle cx="100" cy="78" r="4"/>
      </g>
      <g fill="none" stroke="{accent}" stroke-width="1.5" opacity=".22">
        <circle cx="76" cy="64" r="4"/><circle cx="88" cy="64" r="4"/><circle cx="100" cy="64" r="4"/>
      </g>
    </svg>'''


def motif_anchored(accent="#d9c48f"):
    """The next rating does not start from nothing; the displayed average pulls the needle."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M22 84 A 38 38 0 0 1 98 84" fill="none" stroke="{accent}" stroke-width="1.3"
            opacity=".3"/>
      <path d="M36 56 L31 50" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".5"
            stroke-linecap="round"/>
      <path d="M60 84 L40 60" fill="none" stroke="{accent}" stroke-width="2.4" opacity=".95"
            stroke-linecap="round"/>
      <circle cx="60" cy="84" r="4" fill="{accent}" opacity=".95"/>
      <path d="M72 46 C62 42, 50 46, 43 55" fill="none" stroke="{accent}" stroke-width="1.4"
            opacity=".45" stroke-dasharray="3 3" stroke-linecap="round"/>
      <circle cx="76" cy="44" r="4.5" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".6"/>
    </svg>'''


def motif_cluster(accent="#d9c48f"):
    """Work thickens where neighbours are already known; the lone point stays unvisited."""
    dots = [(66, 46), (82, 54), (74, 66), (90, 72), (60, 64), (84, 38), (70, 82)]
    pts = "".join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="{accent}" opacity=".9"/>'
                  for x, y in dots)
    links = "".join(
        f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}"/>'
        for a, b in [(dots[0], dots[1]), (dots[1], dots[2]), (dots[2], dots[3]),
                     (dots[0], dots[4]), (dots[2], dots[4]), (dots[1], dots[5]),
                     (dots[4], dots[6]), (dots[2], dots[6])]
    )
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <g fill="none" stroke="{accent}" stroke-width="1.2" opacity=".4">{links}</g>
      {pts}
      <circle cx="22" cy="34" r="4.2" fill="none" stroke="{accent}" stroke-width="1.6" opacity=".4"/>
      <path d="M54 54 L38 42" fill="none" stroke="{accent}" stroke-width="1.3" opacity=".25"
            stroke-dasharray="3 4" stroke-linecap="round"/>
    </svg>'''


def motif_exo(accent="#d9c48f"):
    """With the frame on, the reach is high; take the frame off and the height is what it was."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M12 94 L108 94" fill="none" stroke="{accent}" stroke-width="1.1" opacity=".25"/>
      <path d="M34 94 L34 74" fill="none" stroke="{accent}" stroke-width="2.6" opacity=".95"
            stroke-linecap="round"/>
      <path d="M24 76 L24 34 L44 34 L44 76" fill="none" stroke="{accent}" stroke-width="1.5"
            opacity=".45" stroke-dasharray="4 4" stroke-linejoin="round"/>
      <circle cx="34" cy="34" r="3.4" fill="{accent}" opacity=".9"/>
      <path d="M86 94 L86 74" fill="none" stroke="{accent}" stroke-width="2.6" opacity=".95"
            stroke-linecap="round"/>
      <circle cx="86" cy="74" r="3.4" fill="{accent}" opacity=".9"/>
      <path d="M58 34 L70 34" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".2"
            stroke-dasharray="3 3"/>
    </svg>'''


def motif_liftedbar(accent="#d9c48f"):
    """The bar is raised and the gate still mostly empty: one through, the rest waiting."""
    return f'''<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M48 40 L48 94" fill="none" stroke="{accent}" stroke-width="1.8" opacity=".8"/>
      <path d="M76 40 L76 94" fill="none" stroke="{accent}" stroke-width="1.8" opacity=".8"/>
      <path d="M48 66 L76 66" fill="none" stroke="{accent}" stroke-width="1.4" opacity=".22"
            stroke-dasharray="3 4"/>
      <path d="M44 36 L80 36" fill="none" stroke="{accent}" stroke-width="2.3" opacity=".95"
            stroke-linecap="round"/>
      <g fill="none" stroke="{accent}" stroke-width="1.6" opacity=".45">
        <circle cx="18" cy="60" r="4"/><circle cx="18" cy="78" r="4"/><circle cx="32" cy="88" r="4"/>
        <circle cx="30" cy="68" r="4"/>
      </g>
      <path d="M84 72 L94 72" fill="none" stroke="{accent}" stroke-width="1.3" opacity=".35"
            stroke-dasharray="3 3" stroke-linecap="round"/>
      <circle cx="102" cy="72" r="4" fill="{accent}" opacity=".9"/>
    </svg>'''


MOTIFS = {"liftedbar": motif_liftedbar, "exo": motif_exo, "cluster": motif_cluster, "anchored": motif_anchored, "falsealarm": motif_falsealarm, "manydesigns": motif_manydesigns, "gainsplit": motif_gainsplit, "prefilled": motif_prefilled, "samereturn": motif_samereturn, "mixedin": motif_mixedin, "relay": motif_relay, "scoped": motif_scoped, "nocontrol": motif_nocontrol, "trajectory": motif_trajectory, "twoways": motif_twoways, "flatline": motif_flatline,
          "cadence": motif_cadence, "onegate": motif_onegate,
          "broken-ladder": motif_broken_ladder, "between": motif_between, "three-failures": motif_three_failures, "trellis": motif_trellis, "rewire": motif_rewire, "progress": motif_progress, "doors": motif_doors, "rethink": motif_rethink, "catchup": motif_catchup, "fork": motif_fork, "sensemaking": motif_sensemaking, "converge": motif_converge, "hourglass": motif_hourglass, "candor": motif_candor, "practice": motif_practice, "gap": motif_gap, "focus": motif_focus, "hierarchy": motif_hierarchy, "splitspeed": motif_splitspeed, "oneonone": motif_oneonone, "watch": motif_watch, "jagged": motif_jagged, "unplug": motif_unplug, "blueprint": motif_blueprint, "comfort": motif_comfort, "upflow": motif_upflow, "scale": motif_scale, "disclose": motif_disclose, "debt": motif_debt, "pulley": motif_pulley, "stamp": motif_stamp, "partition": motif_partition, "source": motif_source, "vasa": motif_vasa, "hangul": motif_hangul, "canal": motif_canal, "outsight": motif_outsight, "inquiry": motif_inquiry, "gate": motif_gate, "offload": motif_offload, "scatter": motif_scatter, "shadow": motif_shadow, "course": motif_course, "strata": motif_strata, "pair": motif_pair, "baseline": motif_baseline, "bend": motif_bend, "cord": motif_cord, "span": motif_span, "packed": motif_packed, "amp": motif_amp, "jcurve": motif_jcurve, "ties": motif_ties, "pump": motif_pump, "frontdoor": motif_frontdoor, "echo": motif_echo, "mismatch": motif_mismatch, "reorder": motif_reorder, "podium": motif_podium, "fattail": motif_fattail, "retain": motif_retain, "tipping": motif_tipping, "untallied": motif_untallied, "twopaths": motif_twopaths, "promote": motif_promote, "smoothed": motif_smoothed, "addbias": motif_addbias, "losthour": motif_losthour, "overprecise": motif_overprecise, "drawn": motif_drawn, "sidedoor": motif_sidedoor, "fitgap": motif_fitgap, "raisedbar": motif_raisedbar, "mic": motif_mic, "override": motif_override, "widen": motif_widen, "earlyscale": motif_earlyscale, "repeat": motif_repeat, "leash": motif_leash, "constraint": motif_constraint, "fourgates": motif_fourgates, "summoned": motif_summoned, "none": lambda accent=None: ""}

# ---- per-volume metadata ----
VOLUMES = [
    {
        "vol": 11,
        "eyebrow": "Vol. 11 · The Apprenticeship Gap",
        "title": "사라진 사다리",
        "sub": "AI가 신입의 일을 삼킬 때,\n전문가는 어떻게 자라는가",
        "source": "원전 · McKinsey · Matt Beane",
        "c1": "#16233a", "c2": "#080b12",  # bg gradient
        "accent": "#d9c48f",
        "motif": "broken-ladder",
    },
    {
        "vol": 14,
        "eyebrow": "Vol. 14 · The Augmented Coach",
        "title": "나누어 기르다",
        "sub": "코칭은 통째로 자동화되지 않는다. 과업마다 나누어 설계한다",
        "source": "원전 · Terblanche · ICF · Passmore et al.",
        "c1": "#17281d", "c2": "#0b130e",
        "accent": "#d9c48f",
        "motif": "trellis",
    },
    {
        "vol": 15,
        "eyebrow": "Vol. 15 · The Agentic Organization",
        "title": "일을 다시 짜다",
        "sub": "덧대면 값이 나오지 않는다. 일을 다시 짜야 한다",
        "source": "원전 · McKinsey · State of AI 2025",
        "c1": "#1b2338", "c2": "#0a0e18",
        "accent": "#d9c48f",
        "motif": "rewire",
    },
    {
        "vol": 16,
        "eyebrow": "Vol. 16 · The Progress Principle",
        "title": "만드는 동안",
        "sub": "동기는 진척에서 온다. 만드는 과정을 내주면 의미도 옅어진다",
        "source": "원전 · Amabile & Kramer · Pink",
        "c1": "#2a1e26", "c2": "#140a10",
        "accent": "#d9c48f",
        "motif": "progress",
    },
    {
        "vol": 17,
        "eyebrow": "Vol. 17 · The Delegation Line",
        "title": "되돌릴 수 있는가",
        "sub": "맡길 결정과 쥘 결정을 가르는 선. 능력이 아니라 되돌림이 정한다",
        "source": "원전 · Gary Klein · Kahneman · Bezos",
        "c1": "#1e2630", "c2": "#0b0f14",
        "accent": "#d9c48f",
        "motif": "doors",
    },
    {
        "vol": 18,
        "eyebrow": "Vol. 18 · Think Again",
        "title": "고쳐 생각하다",
        "sub": "확신이 싸진 시대, 리더의 근육은 답을 내는 힘보다 고쳐 생각하는 힘이다",
        "source": "원전 · Adam Grant · Tetlock",
        "c1": "#1f1a30", "c2": "#0d0a18",
        "accent": "#d9c48f",
        "motif": "rethink",
    },
    {
        "vol": 19,
        "eyebrow": "Vol. 19 · The Reskilling Economy",
        "title": "배우는 속도",
        "sub": "직무는 빨리 바뀌고 배움은 못 따라간다. 메우는 건 갈아 끼우기보다 다시 기르기다",
        "source": "원전 · WEF Future of Jobs · David Autor",
        "c1": "#282013", "c2": "#130f08",
        "accent": "#d9c48f",
        "motif": "catchup",
    },
    {
        "vol": 20,
        "eyebrow": "Vol. 20 · Power and Progress",
        "title": "방향을 고르다",
        "sub": "기술은 저절로 좋아지지 않는다. AI가 누구에게 이로울지는 무엇을 넓힐지의 선택이 정한다",
        "source": "원전 · Acemoglu & Johnson · MIT",
        "c1": "#2a151a", "c2": "#130a0c",
        "accent": "#d9c48f",
        "motif": "fork",
    },
    {
        "vol": 21,
        "eyebrow": "Vol. 21 · Sensemaking",
        "title": "지도가 없을 때",
        "sub": "정보가 넘칠수록 모자란 건 의미다. 지도가 없을 때 쓸 만한 해석을 짓는 일",
        "source": "원전 · Karl Weick · Ronald Heifetz",
        "c1": "#1a1f28", "c2": "#0c0f15",
        "accent": "#d9c48f",
        "motif": "sensemaking",
    },
    {
        "vol": 22,
        "eyebrow": "Vol. 22 · The Homogenization Effect",
        "title": "평균으로 끌리다",
        "sub": "각자는 나아지고 모두는 비슷해진다. 리더가 지킬 것은 평균이 아니라 바깥값이다",
        "source": "원전 · Doshi & Hauser · Meincke et al.",
        "c1": "#281526", "c2": "#120a11",
        "accent": "#d9c48f",
        "motif": "converge",
    },
    {
        "vol": 23,
        "eyebrow": "Vol. 23 · The Speed Trap",
        "title": "느림의 값",
        "sub": "실행이 공짜가 될수록 드러나는 것: 빨라지면 안 되는 결정들. 값은 언제 느려질지 아는 데 있다",
        "source": "원전 · Rita McGrath · Roger Martin",
        "c1": "#16262b", "c2": "#0a1013",
        "accent": "#d9c48f",
        "motif": "hourglass",
    },
    {
        "vol": 24,
        "eyebrow": "Vol. 24 · Beyond the Draft",
        "title": "초안 너머",
        "sub": "AI가 초안을 쓰는 시대, 고칠 것은 문장이 아니라 그 문장을 고른 판단이다",
        "source": "원전 · Kim Scott · Radical Candor",
        "c1": "#1e2417", "c2": "#0e120a",
        "accent": "#d9c48f",
        "motif": "candor",
    },
    {
        "vol": 25,
        "eyebrow": "Vol. 25 · The Right Kind of Practice",
        "title": "숙련의 재발명",
        "sub": "지름길이 흔해질수록 희소해지는 것은 의도된 연습이다",
        "source": "원전 · Anders Ericsson · Peak",
        "c1": "#2a1a13", "c2": "#130a07",
        "accent": "#d9c48f",
        "motif": "practice",
    },
    {
        "vol": 26,
        "eyebrow": "Vol. 26 · The Accountability Gap",
        "title": "떠넘길 수 없는 것",
        "sub": "결정은 맡겨도 책임은 떠넘길 수 없다. 공백은 통제 있는 자리에 붙들어 메운다",
        "source": "원전 · Matthias · Elish · EU AI Act",
        "c1": "#241a1a", "c2": "#100a0a",
        "accent": "#d9c48f",
        "motif": "gap",
    },
    {
        "vol": 27,
        "eyebrow": "Vol. 27 · Attention Span",
        "title": "집중력이라는 자원",
        "sub": "화면 앞 집중은 47초로 줄었다. 산출은 무한해도 집중력은 유한하다",
        "source": "원전 · Gloria Mark · UC Irvine",
        "c1": "#181d29", "c2": "#0a0d15",
        "accent": "#d9c48f",
        "motif": "focus",
    },
    {
        "vol": 28,
        "eyebrow": "Vol. 28 · Power Distance",
        "title": "말할 수 있는 위계",
        "sub": "권력거리가 큰 곳에서 안전감은 선언이 아니라 설계다",
        "source": "원전 · Hofstede · Edmondson",
        "c1": "#1e2622", "c2": "#0d120f",
        "accent": "#d9c48f",
        "motif": "hierarchy",
    },
    {
        "vol": 29,
        "eyebrow": "Vol. 29 · Ppalli-Ppalli",
        "title": "빨리빨리",
        "sub": "빨리빨리는 강점이자 약점이다. 늦추지 말고 속도를 가른다",
        "source": "원전 · 한국의 속도 문화 · 성수·삼풍",
        "c1": "#241a12", "c2": "#120a06",
        "accent": "#d9c48f",
        "motif": "splitspeed",
    },
    {
        "vol": 30,
        "eyebrow": "Vol. 30 · The 1:1 Playbook",
        "title": "AI 1:1 설계도",
        "sub": "상태는 도구에 맡기고, 1:1은 사람에게 돌려준다",
        "source": "원전 · Andy Grove · High Output Management",
        "c1": "#1b241d", "c2": "#0c120e",
        "accent": "#d9c48f",
        "motif": "oneonone",
    },
    {
        "vol": 31,
        "eyebrow": "Vol. 31 · Convenience as Surveillance",
        "title": "감시가 된 편의",
        "sub": "돕겠다며 들어온 도구가 지켜보는 도구가 된다. 편의는 미끼일 수 있다",
        "source": "원전 · Shoshana Zuboff · 직장 모니터링",
        "c1": "#1e1a24", "c2": "#0e0b12",
        "accent": "#d9c48f",
        "motif": "watch",
    },
    {
        "vol": 32,
        "eyebrow": "Vol. 32 · The Jagged Frontier",
        "title": "끄는 자리",
        "sub": "경계 밖에서 AI는 돕는 대신 더 틀리게 한다. 쓰는 법만큼 안 쓰는 자리를 안다",
        "source": "원전 · Dell'Acqua & Mollick · Harvard/BCG",
        "c1": "#1a2028", "c2": "#0b0e13",
        "accent": "#d9c48f",
        "motif": "jagged",
    },
    {
        "vol": 33,
        "eyebrow": "Vol. 33 · Psychological Detachment",
        "title": "꺼두는 시간",
        "sub": "일이 꺼지지 않으면 사람이 꺼진다. 회복은 마음이 일에서 떨어져 있는 동안 일어난다",
        "source": "원전 · Sabine Sonnentag · Fritz",
        "c1": "#1c1830", "c2": "#0d0b18",
        "accent": "#d9c48f",
        "motif": "unplug",
    },
    {
        "vol": 34,
        "eyebrow": "Vol. 34 · The Rewiring Playbook",
        "title": "다시 짜는 법",
        "sub": "얹지 말고 다시 짜라 했다. 이번엔 그 다시 짜기를 실습한다",
        "source": "원전 · McKinsey · Gartner",
        "c1": "#1c2130", "c2": "#0c0e16",
        "accent": "#d9c48f",
        "motif": "blueprint",
    },
    {
        "vol": 35,
        "eyebrow": "Vol. 35 · The Companionship Paradox",
        "title": "위로를 맡기면",
        "sub": "덜 외로우려다 더 외로워진다. 곁을 맡길수록 사람에게 가는 길이 멀어진다",
        "source": "원전 · OpenAI · MIT Media Lab · Sherry Turkle",
        "c1": "#241a28", "c2": "#110b14",
        "accent": "#d9c48f",
        "motif": "comfort",
    },
    {
        "vol": 36,
        "eyebrow": "Vol. 36 · Reverse Mentoring",
        "title": "거꾸로 배우기",
        "sub": "AI 앞에서 전문성의 기울기가 뒤집혔다. 위가 배우는 조직만 아래도 배운다",
        "source": "원전 · Jack Welch · HBR",
        "c1": "#232817", "c2": "#11130a",
        "accent": "#d9c48f",
        "motif": "upflow",
    },
    {
        "vol": 37,
        "eyebrow": "Vol. 37 · Bias at Scale",
        "title": "어제를 배운 기계",
        "sub": "AI는 편향을 지우지 않는다. 조용히, 일관되게, 대량으로 확장한다",
        "source": "원전 · Reuters · NYC LL144",
        "c1": "#2a151f", "c2": "#140a0f",
        "accent": "#d9c48f",
        "motif": "scale",
    },
    {
        "vol": 38,
        "eyebrow": "Vol. 38 · The Transparency Dilemma",
        "title": "밝히면 잃는다",
        "sub": "AI를 썼다고 밝히면 신뢰가 준다. 그래도 밝혀야 하는 이유",
        "source": "원전 · Schilke & Reimann · EU AI Act",
        "c1": "#1a2226", "c2": "#0b0f11",
        "accent": "#d9c48f",
        "motif": "disclose",
    },
    {
        "vol": 39,
        "eyebrow": "Vol. 39 · The Integration Tax",
        "title": "보이지 않는 청구서",
        "sub": "AI가 만든 일은 눈에 보이고, AI가 만든 일거리는 안 보인다",
        "source": "원전 · DORA · BCG · MIT",
        "c1": "#1f1c25", "c2": "#0e0c12",
        "accent": "#d9c48f",
        "motif": "debt",
    },
    {
        "vol": 40,
        "eyebrow": "Vol. 40 · Hwaseong, 1794",
        "title": "조선 정조 대왕의 프로젝트 리더십",
        "sub": "10년 걸릴 공사를 2년 8개월에. 사람을 압박하지 않고 설계와 기술로",
        "source": "원전 · 화성성역의궤 · 규장각",
        "c1": "#2a2118", "c2": "#120c07",
        "accent": "#d9c48f",
        "motif": "pulley",
    },
    {
        "vol": 41,
        "eyebrow": "Vol. 41 · Rubber-Stamp Oversight",
        "title": "사람이 있다는 착각",
        "sub": "최종 승인은 사람이 한다. 그 기록만 남고 판단은 이미 기계가 했을 수 있다",
        "source": "원전 · Bainbridge · Lee et al. · Schemmer",
        "c1": "#26202a", "c2": "#110d14",
        "accent": "#d9c48f",
        "motif": "stamp",
    },
    {
        "vol": 42,
        "eyebrow": "Vol. 42 · The Competence-Judgment Tradeoff",
        "title": "부끄러우면 숨긴다",
        "sub": "사람에게는 변명이 붙고 기계에는 사실이 나온다. 리더가 받는 보고는 이미 걸러져 있다",
        "source": "원전 · MIT Sloan · Sussman, So & Yang",
        "c1": "#241f1a", "c2": "#100d0a",
        "accent": "#d9c48f",
        "motif": "partition",
    },
]

def render_cover(m):
    num = str(m["vol"])
    motif_svg = MOTIFS.get(m.get("motif", "none"), MOTIFS["none"])(m.get("accent", "#d9c48f"))
    sub_html = "<br>".join(html.escape(line) for line in m["sub"].split("\n"))
    motif_block = f'<div class="g-motif">{motif_svg}</div>' if motif_svg else ""
    mw = max((len(w) for w in m["title"].split()), default=0)
    _word = {5: 16, 6: 13, 7: 11.5}.get(mw, 10 if mw >= 8 else 0)
    tl = len(m["title"].replace(" ", ""))
    _total = 11.5 if tl >= 12 else (13 if tl >= 10 else 0)
    cands = [x for x in (_word, _total) if x]
    _gt = min(cands) if cands else 0
    gt = f";--gt:{_gt}cqw" if _gt else ""
    return (
        f'<figure class="gcover" style="--c1:{m["c1"]};--c2:{m["c2"]}{gt}" '
        f'role="img" aria-label="{html.escape(m["title"])} 커버">\n'
        f'  <span class="g-num">{num}</span>\n'
        f'  <span class="g-eyebrow">{html.escape(m["eyebrow"])}</span>\n'
        f'  {motif_block}\n'
        f'  <div class="g-body">\n'
        f'    <div class="g-title">{html.escape(m["title"])}</div>\n'
        f'    <div class="g-sub">{sub_html}</div>\n'
        f'  </div>\n'
        f'  <div class="g-src">{html.escape(m["source"])}</div>\n'
        f'</figure>'
    )

GCOVER_CSS = """  /* ---- generated cover component (.gcover) — data-driven, scales with width ---- */
  .gcover{container-type:inline-size;position:relative;aspect-ratio:600/1050;overflow:hidden;
    background:linear-gradient(158deg,var(--c1,#16233a),var(--c2,#080b12));color:#fff}
  .gcover .g-num{position:absolute;right:-3cqw;top:-6cqw;font-family:var(--serif-display);
    font-weight:900;font-size:82cqw;line-height:1;color:rgba(255,255,255,.05)}
  .gcover .g-eyebrow{position:absolute;top:8cqw;left:9cqw;right:9cqw;font-family:var(--mono);
    font-size:3cqw;letter-spacing:.26em;color:#9fb2cc;text-transform:uppercase}
  .gcover .g-motif{position:absolute;top:26cqw;left:0;right:0;display:flex;justify-content:center}
  .gcover .g-motif svg{width:34cqw;height:auto}
  .gcover .g-body{position:absolute;left:9cqw;right:9cqw;bottom:13cqw}
  .gcover .g-title{font-family:var(--serif);font-weight:700;font-size:var(--gt,19cqw);line-height:1.02;
    letter-spacing:-.03em;word-break:keep-all}
  .gcover .g-sub{font-family:var(--serif);font-size:4.6cqw;line-height:1.45;color:#cdd5e2;
    margin-top:3.4cqw;word-break:keep-all}
  .gcover .g-src{position:absolute;left:9cqw;right:9cqw;bottom:5cqw;font-family:var(--mono);
    font-size:2.9cqw;letter-spacing:.1em;color:#8595a9;padding-top:3cqw;border-top:1px solid rgba(255,255,255,.14)}
"""

def main():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "gcover.css"), "w", encoding="utf-8") as f:
        f.write(GCOVER_CSS)
    for m in VOLUMES:
        snippet = render_cover(m)
        with open(os.path.join(OUT, f"vol-{m['vol']:02d}.cover.html"), "w", encoding="utf-8") as f:
            f.write(snippet)
        print(f"wrote vol-{m['vol']:02d}.cover.html ({len(snippet)} chars)")
    print("wrote gcover.css")

if __name__ == "__main__":
    main()
