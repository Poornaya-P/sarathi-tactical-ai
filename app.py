"""
SARATHI — Strategic Autonomous Reconnaissance & Tactical Hierarchical Intelligence
DRDO Prototype Platform v1.0

Single-page Streamlit application.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import math
import json
import random
import copy
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum, auto
import requests

# ─────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="SARATHI — Tactical AI Platform",
    page_icon="⚔",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────
# GLOBAL STYLES
# ─────────────────────────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@400;600;700&family=Orbitron:wght@400;700;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif;
    background-color: #040c14;
    color: #c8d8f0;
}

.stApp { background: #040c14; }

/* Header */
.sarathi-header {
    background: linear-gradient(135deg, #040c14 0%, #081828 50%, #040c14 100%);
    border-bottom: 1px solid #1a3a5a;
    padding: 16px 24px;
    margin: -1rem -1rem 1.5rem -1rem;
    display: flex;
    align-items: center;
    gap: 20px;
    position: relative;
}
.sarathi-header::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, #c8941a, #ff6a00, #c8941a, transparent);
}
.sarathi-title {
    font-family: 'Orbitron', monospace;
    font-size: 28px;
    font-weight: 900;
    letter-spacing: 6px;
    background: linear-gradient(135deg, #f0c040, #ff6a00);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
}
.sarathi-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    color: #3a6080;
    letter-spacing: 3px;
    margin: 2px 0 0 0;
}
.status-badge {
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    padding: 3px 10px;
    border: 1px solid #1a4a2a;
    background: rgba(0,80,40,0.2);
    color: #00e87a;
    letter-spacing: 2px;
    margin-left: auto;
}

/* Cards */
.metric-card {
    background: linear-gradient(135deg, #070f1c, #0a1828);
    border: 1px solid #1a3050;
    border-left: 3px solid #c8941a;
    padding: 14px 18px;
    margin-bottom: 10px;
}
.metric-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 9px;
    color: #3a6080;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 4px;
}
.metric-value {
    font-family: 'Orbitron', monospace;
    font-size: 22px;
    font-weight: 700;
    color: #f0c040;
}
.metric-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    color: #3a6080;
    margin-top: 2px;
}

/* Section headers */
.section-header {
    font-family: 'Orbitron', monospace;
    font-size: 11px;
    letter-spacing: 4px;
    color: #c8941a;
    text-transform: uppercase;
    border-bottom: 1px solid #1a3050;
    padding-bottom: 8px;
    margin: 20px 0 14px 0;
}

/* Unit badges */
.unit-badge {
    display: inline-block;
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    padding: 3px 8px;
    margin: 2px;
    border: 1px solid;
    letter-spacing: 1px;
}
.unit-blue { border-color: #1a6aff; color: #4a9aff; background: rgba(26,106,255,0.1); }
.unit-red  { border-color: #ff2a2a; color: #ff6a6a; background: rgba(255,42,42,0.1); }

/* Recommendation box */
.recommendation {
    background: linear-gradient(135deg, #080f1a, #0c1828);
    border: 1px solid #1a3050;
    border-left: 4px solid #ff6a00;
    padding: 16px 20px;
    margin: 10px 0;
    font-family: 'Rajdhani', sans-serif;
    font-size: 15px;
    line-height: 1.6;
}
.rec-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 9px;
    color: #ff6a00;
    letter-spacing: 3px;
    margin-bottom: 8px;
}

/* Threat row */
.threat-row {
    background: rgba(255,42,42,0.05);
    border: 1px solid rgba(255,42,42,0.2);
    padding: 8px 12px;
    margin: 4px 0;
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
    display: flex;
    justify-content: space-between;
}
.opp-row {
    background: rgba(0,232,122,0.05);
    border: 1px solid rgba(0,232,122,0.2);
    padding: 8px 12px;
    margin: 4px 0;
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #050d18 !important;
    border-right: 1px solid #1a3050;
}
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stSlider label,
section[data-testid="stSidebar"] .stNumberInput label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    color: #3a6080;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* Buttons */
.stButton button {
    font-family: 'Orbitron', monospace !important;
    font-size: 10px !important;
    letter-spacing: 3px !important;
    text-transform: uppercase !important;
    background: transparent !important;
    border: 1px solid #c8941a !important;
    color: #f0c040 !important;
    padding: 8px 20px !important;
    transition: all 0.2s !important;
}
.stButton button:hover {
    background: rgba(200,148,26,0.1) !important;
    border-color: #f0c040 !important;
}

/* Win prob bar */
.winprob-container {
    background: #070f1c;
    border: 1px solid #1a3050;
    padding: 16px;
    margin: 10px 0;
}
.winprob-track {
    background: rgba(255,42,42,0.3);
    height: 20px;
    position: relative;
    border: 1px solid #1a3050;
}
.winprob-fill {
    height: 100%;
    background: linear-gradient(90deg, #00e87a, #f0c040);
    transition: width 0.5s ease;
}
.winprob-label {
    font-family: 'Orbitron', monospace;
    font-size: 24px;
    font-weight: 700;
    text-align: center;
    margin-bottom: 8px;
}

/* Divider */
.tactical-divider {
    border: none;
    border-top: 1px solid #1a3050;
    margin: 16px 0;
    position: relative;
}

/* Scrollable log */
.combat-log {
    background: #040c14;
    border: 1px solid #1a3050;
    padding: 10px;
    height: 200px;
    overflow-y: auto;
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
    line-height: 1.8;
}

/* Table styling */
.stDataFrame { border: 1px solid #1a3050 !important; }

/* Hide streamlit branding */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 0 !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# DATA MODELS
# ─────────────────────────────────────────────────────────────────

TERRAIN_TYPES = {
    "open":     {"color": "#1a3a1a", "label": "Open Ground"},
    "urban":    {"color": "#4a2020", "label": "Urban / Built-up"},
    "forest":   {"color": "#1a4a1a", "label": "Dense Forest"},
    "mountain": {"color": "#4a3820", "label": "Mountain / Hill"},
    "desert":   {"color": "#6a5010", "label": "Desert / Arid"},
    "water":    {"color": "#0e2a5a", "label": "Water / Wetland"},
}

# Core effectiveness matrix — the heart of SARATHI
EFFECTIVENESS_MATRIX = {
    #                     open   urban  forest  mountain  desert  water
    "infantry":         [1.00,  1.80,  1.50,   0.80,     0.70,   0.00],
    "armor":            [1.60,  0.60,  0.40,   0.20,     1.80,   0.00],
    "artillery":        [1.40,  0.90,  0.70,   2.40,     1.30,   0.00],
    "uav":              [1.40,  0.70,  0.50,   1.30,     1.60,   1.00],
    "air_defense":      [1.30,  1.40,  1.10,   2.00,     1.20,   0.00],
    "special_forces":   [1.00,  1.60,  1.80,   1.40,     1.20,   0.40],
    "engineer":         [1.20,  1.30,  0.90,   1.10,     1.00,   0.60],
    "logistics":        [1.50,  0.80,  0.60,   0.40,     1.20,   0.00],
}

TERRAIN_ORDER = ["open", "urban", "forest", "mountain", "desert", "water"]

UNIT_ICONS = {
    "infantry":       "🪖",
    "armor":          "🛡",
    "artillery":      "💥",
    "uav":            "🚁",
    "air_defense":    "🎯",
    "special_forces": "⚡",
    "engineer":       "🔧",
    "logistics":      "📦",
}

UNIT_STATS_BASE = {
    "infantry":       {"hp": 100, "atk": 25,  "def": 0.30, "range_km": 0.4,  "speed": 5},
    "armor":          {"hp": 100, "atk": 80,  "def": 0.75, "range_km": 2.0,  "speed": 60},
    "artillery":      {"hp": 100, "atk": 120, "def": 0.20, "range_km": 30.0, "speed": 35},
    "uav":            {"hp": 30,  "atk": 40,  "def": 0.05, "range_km": 5.0,  "speed": 120},
    "air_defense":    {"hp": 100, "atk": 90,  "def": 0.40, "range_km": 25.0, "speed": 40},
    "special_forces": {"hp": 100, "atk": 45,  "def": 0.25, "range_km": 0.6,  "speed": 8},
    "engineer":       {"hp": 100, "atk": 15,  "def": 0.20, "range_km": 0.2,  "speed": 20},
    "logistics":      {"hp": 80,  "atk": 5,   "def": 0.10, "range_km": 0.1,  "speed": 70},
}

WARFRONT_PRESETS = {
    "Kurukshetra Sector (Historical)": {"lat": 29.96, "lon": 76.82, "terrain_mix": {"open": 5, "agricultural": 3, "urban": 2}},
    "Kashmir LOC — Forest Belt":       {"lat": 34.10, "lon": 74.80, "terrain_mix": {"forest": 5, "mountain": 4, "urban": 1}},
    "Thar Desert — Western Front":     {"lat": 26.90, "lon": 70.90, "terrain_mix": {"desert": 7, "open": 2, "urban": 1}},
    "Siachen Glacier":                 {"lat": 35.42, "lon": 77.10, "terrain_mix": {"mountain": 8, "open": 2}},
    "Coastal Sector — Arabian Sea":    {"lat": 22.60, "lon": 72.10, "terrain_mix": {"water": 3, "urban": 4, "open": 3}},
    "Northeast — Jungle Terrain":      {"lat": 27.10, "lon": 93.60, "terrain_mix": {"forest": 6, "mountain": 3, "urban": 1}},
    "Custom":                          {"lat": 28.61, "lon": 77.20, "terrain_mix": {}},
}

# ─────────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────────────────────────

def init_state():
    defaults = {
        "units": [],           # list of unit dicts
        "turn": 0,
        "combat_log": [],
        "assessment": None,
        "grid_size": 12,
        "terrain_grid": None,
        "selected_warfront": list(WARFRONT_PRESETS.keys())[0],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ─────────────────────────────────────────────────────────────────
# TERRAIN GRID GENERATION
# ─────────────────────────────────────────────────────────────────

def generate_terrain_grid(warfront_key: str, grid_size: int) -> np.ndarray:
    """Generate a terrain grid based on warfront characteristics."""
    preset = WARFRONT_PRESETS[warfront_key]
    mix = preset.get("terrain_mix", {"open": 5})

    terrain_pool = []
    for terrain, weight in mix.items():
        t = terrain if terrain in TERRAIN_TYPES else "open"
        terrain_pool.extend([t] * weight)

    if not terrain_pool:
        terrain_pool = ["open"] * 10

    random.seed(warfront_key.__hash__() % 9999)
    grid = np.empty((grid_size, grid_size), dtype=object)

    # Generate with spatial coherence using simple noise
    for r in range(grid_size):
        for c in range(grid_size):
            # Base terrain
            t = random.choice(terrain_pool)
            # Spatial coherence: inherit from neighbors
            if r > 0 and random.random() < 0.45:
                t = grid[r-1, c]
            elif c > 0 and random.random() < 0.35:
                t = grid[r, c-1]
            grid[r, c] = t

    return grid

# ─────────────────────────────────────────────────────────────────
# SARATHI BRAIN LOGIC
# ─────────────────────────────────────────────────────────────────

def get_terrain_modifier(unit_type: str, terrain: str) -> float:
    idx = TERRAIN_ORDER.index(terrain) if terrain in TERRAIN_ORDER else 0
    row = EFFECTIVENESS_MATRIX.get(unit_type, EFFECTIVENESS_MATRIX["infantry"])
    return row[idx]

def compute_effective_stats(unit: dict, terrain: str) -> dict:
    base = UNIT_STATS_BASE[unit["type"]]
    mod = get_terrain_modifier(unit["type"], terrain)
    return {
        "hp":        unit["hp"],
        "atk":       round(base["atk"] * mod, 1),
        "def":       round(min(0.95, base["def"] * (1 + (mod - 1) * 0.5)), 3),
        "range_km":  round(base["range_km"] * (0.8 + mod * 0.2), 2),
        "mod":       round(mod, 3),
        "terrain":   terrain,
    }

def get_unit_terrain(unit: dict, grid: np.ndarray) -> str:
    r, c = unit["row"], unit["col"]
    if grid is not None and 0 <= r < grid.shape[0] and 0 <= c < grid.shape[1]:
        return grid[r, c]
    return "open"

def sarathi_recommend(unit: dict, grid: np.ndarray, all_units: list) -> dict:
    """
    SARATHI deployment recommendation for a single unit.
    Scans all grid cells, scores each, returns best position.
    """
    if grid is None:
        return {"row": unit["row"], "col": unit["col"], "score": 0, "terrain": "open", "reason": "No terrain data"}

    gs = grid.shape[0]
    enemies = [u for u in all_units if u["faction"] != unit["faction"] and u["hp"] > 0]
    friendlies = [u for u in all_units if u["faction"] == unit["faction"] and u["id"] != unit["id"] and u["hp"] > 0]

    best_score = -1e9
    best_pos   = (unit["row"], unit["col"])
    best_info  = {}

    for r in range(gs):
        for c in range(gs):
            terrain = grid[r, c]
            if terrain == "water" and unit["type"] not in ("uav",):
                continue

            mod = get_terrain_modifier(unit["type"], terrain)
            score = mod * 20.0

            # Enemy proximity scoring
            if enemies:
                base_range = UNIT_STATS_BASE[unit["type"]]["range_km"] * 10  # in grid cells approx
                min_edist = min(math.sqrt((r-e["row"])**2 + (c-e["col"])**2) for e in enemies)

                if unit["type"] in ("artillery", "uav", "air_defense"):
                    ideal = base_range * 0.7
                    score -= abs(min_edist - ideal) * 1.5
                elif unit["type"] == "logistics":
                    score += min_edist * 2.0
                else:
                    if min_edist <= base_range:
                        score += 5.0
                    else:
                        score -= (min_edist - base_range) * 0.5

            # Friendly mutual support
            if friendlies:
                avg_fdist = np.mean([math.sqrt((r-f["row"])**2 + (c-f["col"])**2) for f in friendlies])
                score -= abs(avg_fdist - 3.0) * 0.5

            # Stability bonus — don't move unnecessarily
            if r == unit["row"] and c == unit["col"]:
                score += 2.0

            if score > best_score:
                best_score = score
                best_pos   = (r, c)
                best_info  = {"terrain": terrain, "mod": mod, "score": round(score, 2)}

    # Generate human-readable reason
    terrain = best_info.get("terrain", "open")
    mod     = best_info.get("mod", 1.0)
    reasons = {
        "infantry":       f"Forest/Urban cover maximizes infantry survivability ({mod:.2f}x modifier)",
        "armor":          f"Open/Desert terrain enables armored maneuver and speed ({mod:.2f}x modifier)",
        "artillery":      f"Elevated/mountain position extends effective range ({mod:.2f}x modifier)",
        "uav":            f"Open sky with desert terrain maximizes sensor range ({mod:.2f}x modifier)",
        "air_defense":    f"Mountain height expands radar horizon and intercept envelope ({mod:.2f}x modifier)",
        "special_forces": f"Forest concealment minimizes signature and enhances approach ({mod:.2f}x modifier)",
        "engineer":       f"Urban position allows obstacle preparation and force protection ({mod:.2f}x modifier)",
        "logistics":      f"Rear-area open ground enables resupply routes away from contact ({mod:.2f}x modifier)",
    }

    return {
        "row":     best_pos[0],
        "col":     best_pos[1],
        "terrain": terrain,
        "mod":     mod,
        "score":   best_info.get("score", 0),
        "reason":  reasons.get(unit["type"], f"Optimal position found ({mod:.2f}x modifier)"),
    }

def win_probability(units: list) -> float:
    blue = [u for u in units if u["faction"] == "blue" and u["hp"] > 0]
    red  = [u for u in units if u["faction"] == "red"  and u["hp"] > 0]
    if not blue: return 0.0
    if not red:  return 1.0

    def strength(ul):
        s = 0.0
        for u in ul:
            base = UNIT_STATS_BASE[u["type"]]
            mod  = u.get("terrain_mod", 1.0)
            s += (u["hp"] / base["hp"]) * base["atk"] * mod
        return s

    bs = strength(blue)
    rs = strength(red)
    # Lanchester square law approximation
    total = bs + rs
    if total == 0: return 0.5
    raw = bs / total
    # Sigmoid sharpening
    x = (raw - 0.5) * 6
    return round(1 / (1 + math.exp(-x)), 4)

def full_assessment(units: list, grid: np.ndarray) -> dict:
    """Full battlefield assessment — what SARATHI tells the commander."""
    blue = [u for u in units if u["faction"] == "blue" and u["hp"] > 0]
    red  = [u for u in units if u["faction"] == "red"  and u["hp"] > 0]

    wp = win_probability(units)

    # Threat detection
    threats = []
    for e in red:
        for b in blue:
            er = UNIT_STATS_BASE[e["type"]]["range_km"] * 10
            dist = math.sqrt((e["row"]-b["row"])**2 + (e["col"]-b["col"])**2)
            if dist <= er:
                threats.append({
                    "enemy": e["label"],
                    "type":  e["type"],
                    "threatening": b["label"],
                    "distance_km": round(dist * 0.1, 2),
                    "enemy_hp": e["hp"],
                })

    # Opportunity detection
    opportunities = []
    for b in blue:
        br = UNIT_STATS_BASE[b["type"]]["range_km"] * 10
        for e in red:
            dist = math.sqrt((b["row"]-e["row"])**2 + (b["col"]-e["col"])**2)
            if dist <= br and b.get("ammo", 10) > 0:
                mod = b.get("terrain_mod", 1.0)
                base_atk = UNIT_STATS_BASE[b["type"]]["atk"]
                opportunities.append({
                    "unit":     b["label"],
                    "type":     b["type"],
                    "target":   e["label"],
                    "exp_dmg":  round(base_atk * mod, 1),
                    "dist_km":  round(dist * 0.1, 2),
                })

    # Strategic recommendation
    if wp > 0.75:
        rec = "ADVANCE — Force advantage established. Exploit terrain corridors. Push to objective."
    elif wp > 0.60:
        rec = "ENGAGE — Favourable odds. Maintain pressure. Exploit identified opportunities."
    elif wp > 0.50:
        rec = "ENGAGE SELECTIVELY — Marginal advantage. Target high-value enemy units first."
    elif wp > 0.40:
        rec = "HOLD — Force parity. Improve terrain positions before committing to engagement."
    elif wp > 0.25:
        rec = "CONSOLIDATE — Unfavourable odds. Concentrate forces. Deny key terrain to enemy."
    else:
        rec = "DEFENSIVE — Significant disadvantage. Preserve combat power. Request reinforcement."

    return {
        "win_probability": wp,
        "win_prob":        wp,
        "blue_count":      len(blue),
        "red_count":       len(red),
        "threats":         threats,
        "opportunities":   opportunities,
        "recommendation":  rec,
        "turn":            st.session_state.turn,
    }

def simulate_turn(units: list, grid: np.ndarray) -> Tuple[list, list]:
    """Execute one turn of combat simulation."""
    log = []
    updated = copy.deepcopy(units)

    blue_alive = [u for u in updated if u["faction"] == "blue" and u["hp"] > 0]
    red_alive  = [u for u in updated if u["faction"] == "red"  and u["hp"] > 0]

    def process_attacks(attackers, defenders):
        for attacker in attackers:
            if attacker["hp"] <= 0: continue
            if not defenders: continue

            base_range = UNIT_STATS_BASE[attacker["type"]]["range_km"] * 10
            in_range = [d for d in defenders if
                        d["hp"] > 0 and
                        math.sqrt((attacker["row"]-d["row"])**2 + (attacker["col"]-d["col"])**2) <= base_range]

            if not in_range:
                log.append(f"[HOLD] {attacker['label']} — no targets in range")
                continue

            # Target weakest enemy in range
            target = min(in_range, key=lambda d: d["hp"])

            # Compute damage
            mod     = attacker.get("terrain_mod", 1.0)
            base_atk = UNIT_STATS_BASE[attacker["type"]]["atk"]
            damage  = base_atk * mod * random.uniform(0.8, 1.2)
            defense = UNIT_STATS_BASE[target["type"]]["def"]
            mitigated = damage * (1 - defense)

            # Apply
            for u in updated:
                if u["id"] == target["id"]:
                    u["hp"] = max(0, round(u["hp"] - mitigated, 1))
                    if u["hp"] == 0:
                        log.append(f"[DESTROYED] {target['label']} eliminated by {attacker['label']} (dmg: {mitigated:.1f})")
                    else:
                        log.append(f"[ATTACK] {attacker['label']} → {target['label']} | DMG: {mitigated:.1f} | HP: {u['hp']:.0f}")

    process_attacks(blue_alive, red_alive)
    process_attacks(red_alive, blue_alive)

    st.session_state.turn += 1
    return updated, log

# ─────────────────────────────────────────────────────────────────
# PLOTLY GRID MAP
# ─────────────────────────────────────────────────────────────────

def build_grid_figure(units: list, grid: np.ndarray, grid_size: int, recommendations: dict = None) -> go.Figure:
    fig = go.Figure()

    terrain_colors = {
        "open":     "#1a3a1a",
        "urban":    "#4a2020",
        "forest":   "#1a4020",
        "mountain": "#4a3820",
        "desert":   "#6a4a10",
        "water":    "#0e2a5a",
    }

    # Draw terrain grid
    if grid is not None:
        for r in range(grid_size):
            for c in range(grid_size):
                terrain = grid[r, c]
                color   = terrain_colors.get(terrain, "#1a2a1a")
                fig.add_shape(
                    type="rect",
                    x0=c, y0=r, x1=c+1, y1=r+1,
                    fillcolor=color,
                    line=dict(color="#0a1828", width=0.5),
                    layer="below"
                )
                # Terrain label on hover via scatter
    else:
        # Empty grid
        for r in range(grid_size):
            for c in range(grid_size):
                fig.add_shape(
                    type="rect",
                    x0=c, y0=r, x1=c+1, y1=r+1,
                    fillcolor="#0a1828",
                    line=dict(color="#1a3050", width=0.5),
                    layer="below"
                )

    # Draw recommendation markers
    if recommendations:
        for uid, rec in recommendations.items():
            fig.add_shape(
                type="circle",
                x0=rec["col"]+0.1, y0=rec["row"]+0.1,
                x1=rec["col"]+0.9, y1=rec["row"]+0.9,
                line=dict(color="#f0c040", width=2, dash="dash"),
                fillcolor="rgba(240,192,64,0.08)",
            )

    # Draw units
    blue_units = [u for u in units if u["faction"] == "blue"]
    red_units  = [u for u in units if u["faction"] == "red"]

    for faction_units, color, border in [
        (blue_units, "rgba(26,106,255,0.85)", "#4a9aff"),
        (red_units,  "rgba(200,30,30,0.85)",  "#ff6a6a"),
    ]:
        if not faction_units: continue
        xs = [u["col"] + 0.5 for u in faction_units]
        ys = [u["row"] + 0.5 for u in faction_units]
        texts = [UNIT_ICONS.get(u["type"], "●") for u in faction_units]
        hovers = [
            f"<b>{u['label']}</b><br>"
            f"Type: {u['type'].replace('_',' ').title()}<br>"
            f"HP: {u['hp']}<br>"
            f"Terrain: {u.get('current_terrain','?')}<br>"
            f"Effectiveness: {u.get('terrain_mod',1.0):.2f}x<br>"
            f"Faction: {u['faction'].upper()}"
            for u in faction_units
        ]
        fig.add_trace(go.Scatter(
            x=xs, y=ys,
            mode="markers+text",
            marker=dict(
                size=28,
                color=color,
                line=dict(color=border, width=2),
                symbol="square",
            ),
            text=texts,
            textfont=dict(size=14),
            textposition="middle center",
            hovertext=hovers,
            hoverinfo="text",
            name=faction_units[0]["faction"].upper() if faction_units else "",
            showlegend=True,
        ))

    # HP bars under each unit
    for u in units:
        if u["hp"] <= 0: continue
        hp_pct = u["hp"] / UNIT_STATS_BASE[u["type"]]["hp"]
        bar_color = "#00e87a" if hp_pct > 0.6 else "#ffad00" if hp_pct > 0.3 else "#ff3b3b"
        fig.add_shape(
            type="rect",
            x0=u["col"]+0.1, y0=u["row"]+0.04,
            x1=u["col"]+0.1+(0.8*hp_pct), y1=u["row"]+0.12,
            fillcolor=bar_color,
            line=dict(width=0),
        )

    fig.update_layout(
        paper_bgcolor="#040c14",
        plot_bgcolor="#040c14",
        font=dict(color="#c8d8f0", family="Share Tech Mono"),
        xaxis=dict(
            range=[-0.2, grid_size+0.2],
            showgrid=False, zeroline=False,
            showticklabels=False,
        ),
        yaxis=dict(
            range=[-0.2, grid_size+0.2],
            showgrid=False, zeroline=False,
            showticklabels=False,
            scaleanchor="x",
        ),
        margin=dict(l=10, r=10, t=10, b=10),
        legend=dict(
            bgcolor="rgba(4,12,20,0.8)",
            bordercolor="#1a3050",
            borderwidth=1,
            font=dict(family="Share Tech Mono", size=10),
        ),
        height=520,
        clickmode="event",
    )

    # Grid lines
    for i in range(grid_size + 1):
        fig.add_shape(type="line", x0=i, y0=0, x1=i, y1=grid_size,
                      line=dict(color="#0a1828", width=0.8))
        fig.add_shape(type="line", x0=0, y0=i, x1=grid_size, y1=i,
                      line=dict(color="#0a1828", width=0.8))

    return fig


# ─────────────────────────────────────────────────────────────────
# EFFECTIVENESS MATRIX FIGURE
# ─────────────────────────────────────────────────────────────────

def build_effectiveness_heatmap() -> go.Figure:
    unit_types  = list(EFFECTIVENESS_MATRIX.keys())
    terrain_labels = [TERRAIN_TYPES[t]["label"] for t in TERRAIN_ORDER]
    z = [EFFECTIVENESS_MATRIX[u] for u in unit_types]
    unit_labels = [u.replace("_", " ").title() for u in unit_types]

    fig = go.Figure(data=go.Heatmap(
        z=z,
        x=terrain_labels,
        y=unit_labels,
        colorscale=[
            [0.0,  "#200a0a"],
            [0.25, "#4a1010"],
            [0.5,  "#6a4a00"],
            [0.75, "#1a6a1a"],
            [1.0,  "#00e87a"],
        ],
        zmin=0, zmax=2.5,
        text=[[f"{v:.2f}x" for v in row] for row in z],
        texttemplate="%{text}",
        textfont=dict(size=11, family="Share Tech Mono", color="white"),
        hovertemplate="<b>%{y}</b> in <b>%{x}</b><br>Effectiveness: <b>%{z:.2f}x</b><extra></extra>",
        showscale=True,
        colorbar=dict(
            tickfont=dict(family="Share Tech Mono", color="#c8d8f0", size=10),
            title=dict(text="MODIFIER", font=dict(family="Share Tech Mono", color="#c8941a", size=10)),
            bgcolor="#040c14",
            bordercolor="#1a3050",
        ),
    ))

    fig.update_layout(
        paper_bgcolor="#040c14",
        plot_bgcolor="#040c14",
        font=dict(color="#c8d8f0", family="Share Tech Mono", size=11),
        xaxis=dict(
            tickfont=dict(size=10, color="#c8d8f0"),
            side="bottom",
        ),
        yaxis=dict(
            tickfont=dict(size=10, color="#c8d8f0"),
            autorange="reversed",
        ),
        margin=dict(l=10, r=10, t=20, b=10),
        height=320,
    )
    return fig


def build_unit_radar(unit_type: str, terrain: str) -> go.Figure:
    base = UNIT_STATS_BASE[unit_type]
    mod  = get_terrain_modifier(unit_type, terrain)

    categories = ["Attack", "Defense", "Speed", "Range", "Survivability"]

    # Normalize to 0-1 scale for radar
    max_vals = {"atk": 120, "def": 1.0, "speed": 120, "range_km": 30, "hp": 100}
    base_vals = [
        base["atk"] / max_vals["atk"],
        base["def"] / max_vals["def"],
        base["speed"] / max_vals["speed"],
        min(base["range_km"] / max_vals["range_km"], 1.0),
        base["hp"] / max_vals["hp"],
    ]
    eff_vals = [
        min((base["atk"] * mod) / max_vals["atk"], 1.0),
        min((base["def"] * (1 + (mod-1)*0.5)) / max_vals["def"], 1.0),
        base["speed"] / max_vals["speed"],
        min((base["range_km"] * (0.8 + mod*0.2)) / max_vals["range_km"], 1.0),
        base["hp"] / max_vals["hp"],
    ]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=base_vals, theta=categories,
        fill="toself",
        name="Base",
        line=dict(color="#1a6aff", width=1.5),
        fillcolor="rgba(26,106,255,0.1)",
    ))
    fig.add_trace(go.Scatterpolar(
        r=eff_vals, theta=categories,
        fill="toself",
        name=f"With {terrain.title()} terrain",
        line=dict(color="#f0c040", width=2),
        fillcolor="rgba(240,192,64,0.15)",
    ))
    fig.update_layout(
        polar=dict(
            bgcolor="#040c14",
            radialaxis=dict(
                visible=True, range=[0, 1],
                tickfont=dict(size=8, color="#3a6080"),
                gridcolor="#1a3050",
                linecolor="#1a3050",
            ),
            angularaxis=dict(
                tickfont=dict(size=10, color="#c8d8f0", family="Share Tech Mono"),
                gridcolor="#1a3050",
                linecolor="#1a3050",
            ),
        ),
        paper_bgcolor="#040c14",
        font=dict(color="#c8d8f0", family="Share Tech Mono"),
        legend=dict(
            bgcolor="rgba(4,12,20,0.8)",
            bordercolor="#1a3050",
            font=dict(size=10),
        ),
        margin=dict(l=40, r=40, t=30, b=30),
        height=260,
    )
    return fig


def build_win_prob_gauge(wp: float) -> go.Figure:
    color = "#00e87a" if wp > 0.6 else "#ffad00" if wp > 0.4 else "#ff3b3b"
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=round(wp * 100, 1),
        number=dict(suffix="%", font=dict(family="Orbitron", color=color, size=36)),
        gauge=dict(
            axis=dict(
                range=[0, 100],
                tickfont=dict(family="Share Tech Mono", color="#3a6080", size=9),
                tickcolor="#1a3050",
            ),
            bar=dict(color=color, thickness=0.25),
            bgcolor="#040c14",
            bordercolor="#1a3050",
            steps=[
                dict(range=[0, 30],  color="#200a0a"),
                dict(range=[30, 50], color="#1a1a08"),
                dict(range=[50, 70], color="#081808"),
                dict(range=[70, 100],color="#081a08"),
            ],
            threshold=dict(
                line=dict(color="#f0c040", width=2),
                thickness=0.75,
                value=50,
            ),
        ),
        title=dict(text="BLUE WIN PROBABILITY", font=dict(family="Share Tech Mono", color="#3a6080", size=10)),
        domain=dict(x=[0, 1], y=[0, 1]),
    ))
    fig.update_layout(
        paper_bgcolor="#040c14",
        font=dict(color="#c8d8f0"),
        margin=dict(l=20, r=20, t=20, b=20),
        height=200,
    )
    return fig


# ─────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("""
    <div style='font-family: Orbitron, monospace; font-size: 14px; color: #c8941a; 
                letter-spacing: 4px; padding: 10px 0 16px 0; border-bottom: 1px solid #1a3050;'>
        ⚔ SARATHI
    </div>
    <div style='font-family: Share Tech Mono, monospace; font-size: 9px; color: #3a6080;
                letter-spacing: 2px; margin: 8px 0 16px 0;'>
        TACTICAL COMMAND PLATFORM v1.0
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">WARFRONT SELECTION</div>', unsafe_allow_html=True)
    selected_wf = st.selectbox(
        "SELECT WARFRONT",
        list(WARFRONT_PRESETS.keys()),
        index=0,
        key="wf_select"
    )

    grid_size = st.slider("GRID SIZE (km²)", 8, 20, 12, 2)

    if st.button("⬛ GENERATE TERRAIN", use_container_width=True):
        st.session_state.terrain_grid = generate_terrain_grid(selected_wf, grid_size)
        st.session_state.grid_size    = grid_size
        st.session_state.units        = []
        st.session_state.turn         = 0
        st.session_state.combat_log   = []
        st.session_state.assessment   = None
        st.rerun()

    st.markdown('<div class="section-header">DEPLOY UNIT</div>', unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        faction = st.selectbox("FACTION", ["BLUE", "RED"])
    with col_b:
        unit_type = st.selectbox("TYPE", [
            "infantry", "armor", "artillery", "uav",
            "air_defense", "special_forces", "engineer", "logistics"
        ], format_func=lambda x: x.replace("_"," ").upper())

    col_r, col_c = st.columns(2)
    with col_r:
        row = st.number_input("ROW", 0, max(grid_size-1, 11), 0)
    with col_c:
        col_val = st.number_input("COL", 0, max(grid_size-1, 11), 0)

    label = st.text_input("UNIT LABEL", value=f"{unit_type[:3].upper()}-{len(st.session_state.units)+1}")

    if st.button("➕ DEPLOY UNIT", use_container_width=True):
        grid = st.session_state.terrain_grid
        terrain = grid[row, col_val] if grid is not None else "open"
        mod = get_terrain_modifier(unit_type, terrain)
        unit = {
            "id":              f"u{len(st.session_state.units):03d}",
            "label":           label,
            "type":            unit_type,
            "faction":         faction.lower(),
            "row":             int(row),
            "col":             int(col_val),
            "hp":              UNIT_STATS_BASE[unit_type]["hp"],
            "ammo":            20,
            "current_terrain": terrain,
            "terrain_mod":     mod,
        }
        st.session_state.units.append(unit)
        st.session_state.combat_log.append(
            f"[DEPLOYED] {label} ({unit_type}) | {faction} | ({row},{col_val}) | {terrain.upper()} | {mod:.2f}x"
        )
        st.rerun()

    st.markdown('<div class="section-header">SIMULATION</div>', unsafe_allow_html=True)

    if st.button("🧠 RUN SARATHI ANALYSIS", use_container_width=True):
        grid = st.session_state.terrain_grid
        if grid is not None:
            # Update terrain mods
            for u in st.session_state.units:
                t = get_unit_terrain(u, grid)
                u["current_terrain"] = t
                u["terrain_mod"]     = get_terrain_modifier(u["type"], t)
        st.session_state.assessment = full_assessment(st.session_state.units, grid)
        st.rerun()

    if st.button("⚔ SIMULATE NEXT TURN", use_container_width=True):
        if st.session_state.units:
            updated, log = simulate_turn(st.session_state.units, st.session_state.terrain_grid)
            st.session_state.units = updated
            st.session_state.combat_log.extend(log)
            st.session_state.assessment = full_assessment(updated, st.session_state.terrain_grid)
            st.rerun()

    if st.button("🔄 RESET BATTLEFIELD", use_container_width=True):
        st.session_state.units       = []
        st.session_state.turn        = 0
        st.session_state.combat_log  = []
        st.session_state.assessment  = None
        st.rerun()

    # Force summary
    st.markdown('<div class="section-header">FORCE SUMMARY</div>', unsafe_allow_html=True)
    blue_u = [u for u in st.session_state.units if u["faction"] == "blue" and u["hp"] > 0]
    red_u  = [u for u in st.session_state.units if u["faction"] == "red"  and u["hp"] > 0]
    st.markdown(f"""
    <div style='font-family: Share Tech Mono, monospace; font-size: 11px; line-height: 2;'>
        <span style='color:#4a9aff'>BLUE FORCES: {len(blue_u)}</span><br>
        <span style='color:#ff6a6a'>RED FORCES:  {len(red_u)}</span><br>
        <span style='color:#3a6080'>TURN:        {st.session_state.turn}</span>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# MAIN LAYOUT
# ─────────────────────────────────────────────────────────────────

# Header
st.markdown("""
<div class="sarathi-header">
    <div>
        <div class="sarathi-title">SARATHI</div>
        <div class="sarathi-sub">STRATEGIC AUTONOMOUS RECONNAISSANCE & TACTICAL HIERARCHICAL INTELLIGENCE</div>
    </div>
    <div style="margin-left: auto; text-align: right;">
        <div class="status-badge">● SYSTEM OPERATIONAL</div>
        <div style="font-family: Share Tech Mono, monospace; font-size: 9px; color: #3a6080; margin-top: 6px; letter-spacing: 2px;">
            DRDO PROTOTYPE · CLASSIFIED
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Top metrics row
grid = st.session_state.terrain_grid
units = st.session_state.units
assessment = st.session_state.assessment
blue_alive = [u for u in units if u["faction"] == "blue" and u["hp"] > 0]
red_alive  = [u for u in units if u["faction"] == "red"  and u["hp"] > 0]
wp = win_probability(units)

m1, m2, m3, m4, m5 = st.columns(5)
with m1:
    st.markdown(f"""<div class="metric-card">
        <div class="metric-label">BLUE FORCES</div>
        <div class="metric-value" style="color:#4a9aff">{len(blue_alive)}</div>
        <div class="metric-sub">UNITS OPERATIONAL</div>
    </div>""", unsafe_allow_html=True)
with m2:
    st.markdown(f"""<div class="metric-card">
        <div class="metric-label">RED FORCES</div>
        <div class="metric-value" style="color:#ff6a6a">{len(red_alive)}</div>
        <div class="metric-sub">UNITS OPERATIONAL</div>
    </div>""", unsafe_allow_html=True)
with m3:
    wp_color = "#00e87a" if wp > 0.6 else "#ffad00" if wp > 0.4 else "#ff3b3b"
    st.markdown(f"""<div class="metric-card">
        <div class="metric-label">WIN PROBABILITY</div>
        <div class="metric-value" style="color:{wp_color}">{round(wp*100,1)}%</div>
        <div class="metric-sub">BLUE FORCE ADVANTAGE</div>
    </div>""", unsafe_allow_html=True)
with m4:
    st.markdown(f"""<div class="metric-card">
        <div class="metric-label">SIMULATION TURN</div>
        <div class="metric-value">{st.session_state.turn}</div>
        <div class="metric-sub">ENGAGEMENT CYCLES</div>
    </div>""", unsafe_allow_html=True)
with m5:
    terrain_count = len(np.unique(grid)) if grid is not None else 0
    st.markdown(f"""<div class="metric-card">
        <div class="metric-label">TERRAIN ZONES</div>
        <div class="metric-value">{grid.size if grid is not None else 0}</div>
        <div class="metric-sub">{terrain_count} TERRAIN TYPES</div>
    </div>""", unsafe_allow_html=True)

# Main content: 3 tabs
tab1, tab2, tab3 = st.tabs([
    "  ⚔  TACTICAL MAP  ",
    "  📊  EFFECTIVENESS MATRIX  ",
    "  🧠  SARATHI ANALYSIS  ",
])

# ─── TAB 1: TACTICAL MAP ─────────────────────────────────────────
with tab1:
    left, right = st.columns([3, 1], gap="medium")

    with left:
        st.markdown('<div class="section-header">TACTICAL OPERATIONS MAP</div>', unsafe_allow_html=True)

        if grid is None:
            st.markdown("""
            <div style="background:#070f1c; border:1px solid #1a3050; padding:60px; 
                        text-align:center; font-family: Share Tech Mono, monospace;">
                <div style="font-size:40px; margin-bottom:16px; color:#1a3050">◈</div>
                <div style="color:#3a6080; letter-spacing:3px; font-size:12px">
                    SELECT WARFRONT AND GENERATE TERRAIN
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Get SARATHI recommendations for all units
            recs = {}
            for u in units:
                if u["hp"] > 0:
                    recs[u["id"]] = sarathi_recommend(u, grid, units)

            fig = build_grid_figure(units, grid, st.session_state.grid_size, recs if assessment else None)
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

            st.markdown("""
            <div style="font-family: Share Tech Mono, monospace; font-size: 10px; 
                        color: #3a6080; text-align: center; letter-spacing: 2px;">
                ◈ DASHED GOLD CIRCLES = SARATHI RECOMMENDED POSITIONS
                &nbsp;|&nbsp; USE SIDEBAR TO DEPLOY UNITS
            </div>
            """, unsafe_allow_html=True)

    with right:
        st.markdown('<div class="section-header">DEPLOYED FORCES</div>', unsafe_allow_html=True)

        if not units:
            st.markdown("""
            <div style="font-family: Share Tech Mono, monospace; font-size: 10px;
                        color: #3a6080; padding: 20px; text-align: center; letter-spacing: 2px;">
                NO UNITS DEPLOYED
            </div>""", unsafe_allow_html=True)
        else:
            for u in units:
                if u["hp"] <= 0:
                    status_color = "#3a3a3a"
                    status_text  = "DESTROYED"
                elif u["hp"] < 30:
                    status_color = "#ff3b3b"
                    status_text  = "CRITICAL"
                elif u["hp"] < 70:
                    status_color = "#ffad00"
                    status_text  = "DEGRADED"
                else:
                    status_color = "#00e87a"
                    status_text  = "OPERATIONAL"

                border = "#1a6aff" if u["faction"] == "blue" else "#ff3b3b"
                hp_pct = u["hp"] / UNIT_STATS_BASE[u["type"]]["hp"] * 100
                bar_color = "#00e87a" if hp_pct > 60 else "#ffad00" if hp_pct > 30 else "#ff3b3b"

                st.markdown(f"""
                <div style="border:1px solid {border}22; border-left:3px solid {border};
                            background:#070f1c; padding:10px 12px; margin-bottom:8px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-family:Share Tech Mono,monospace; font-size:11px; color:{border}">
                            {UNIT_ICONS.get(u['type'],'●')} {u['label']}
                        </span>
                        <span style="font-family:Share Tech Mono,monospace; font-size:9px; color:{status_color};">
                            {status_text}
                        </span>
                    </div>
                    <div style="font-family:Share Tech Mono,monospace; font-size:9px; color:#3a6080; margin:4px 0;">
                        {u['type'].replace('_',' ').upper()} · ({u['row']},{u['col']}) · {u.get('current_terrain','?').upper()}
                    </div>
                    <div style="background:#0a1828; height:4px; margin-top:6px;">
                        <div style="background:{bar_color}; height:4px; width:{hp_pct:.0f}%;"></div>
                    </div>
                    <div style="font-family:Share Tech Mono,monospace; font-size:9px; color:#3a6080; margin-top:3px;
                                display:flex; justify-content:space-between;">
                        <span>HP: {u['hp']:.0f}</span>
                        <span>MOD: {u.get('terrain_mod',1.0):.2f}x</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

        # Combat log
        st.markdown('<div class="section-header">COMBAT LOG</div>', unsafe_allow_html=True)
        log_html = ""
        for entry in reversed(st.session_state.combat_log[-20:]):
            color = "#ff6a6a" if "DESTROYED" in entry else \
                    "#f0c040" if "DEPLOYED" in entry else \
                    "#ffad00" if "ATTACK" in entry else "#3a6080"
            log_html += f'<div style="color:{color}; padding:1px 0;">{entry}</div>'
        st.markdown(f'<div class="combat-log">{log_html}</div>', unsafe_allow_html=True)


# ─── TAB 2: EFFECTIVENESS MATRIX ─────────────────────────────────
with tab2:
    st.markdown('<div class="section-header">UNIT × TERRAIN EFFECTIVENESS MATRIX</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="font-family: Rajdhani, sans-serif; font-size: 14px; color: #6a8aaa; 
                margin-bottom: 16px; line-height: 1.6;">
        Terrain multiplier applied to unit's base attack power, defense, and effective range. 
        Values &gt;1.0 indicate terrain advantage; &lt;1.0 indicates disadvantage. 
        0.00 indicates terrain is impassable for that unit type.
    </div>
    """, unsafe_allow_html=True)

    st.plotly_chart(build_effectiveness_heatmap(), use_container_width=True, config={"displayModeBar": False})

    # Detailed table
    st.markdown('<div class="section-header">DETAILED EFFECTIVENESS TABLE</div>', unsafe_allow_html=True)
    rows = []
    for utype, mods in EFFECTIVENESS_MATRIX.items():
        row = {"Unit Type": utype.replace("_", " ").title()}
        for terrain, mod in zip(TERRAIN_ORDER, mods):
            row[terrain.title()] = f"{mod:.2f}x"
        rows.append(row)
    df = pd.DataFrame(rows).set_index("Unit Type")
    st.dataframe(
        df.style
          .applymap(lambda v: f"color: {'#00e87a' if float(v[:-1])>=1.5 else '#ffad00' if float(v[:-1])>=1.0 else '#ff6a6a' if float(v[:-1])>0 else '#3a3a3a'}"),
        use_container_width=True,
        height=320,
    )

    # Unit radar analysis
    st.markdown('<div class="section-header">UNIT PERFORMANCE ANALYSIS</div>', unsafe_allow_html=True)
    r_col1, r_col2 = st.columns(2)
    with r_col1:
        sel_unit    = st.selectbox("SELECT UNIT TYPE", list(UNIT_STATS_BASE.keys()),
                                   format_func=lambda x: x.replace("_"," ").title())
    with r_col2:
        sel_terrain = st.selectbox("SELECT TERRAIN", TERRAIN_ORDER,
                                   format_func=lambda x: TERRAIN_TYPES[x]["label"])

    rad_col, stat_col = st.columns([3, 2])
    with rad_col:
        st.plotly_chart(build_unit_radar(sel_unit, sel_terrain), use_container_width=True,
                        config={"displayModeBar": False})
    with stat_col:
        base = UNIT_STATS_BASE[sel_unit]
        mod  = get_terrain_modifier(sel_unit, sel_terrain)
        eff_atk   = round(base["atk"] * mod, 1)
        eff_def   = round(min(0.95, base["def"] * (1 + (mod-1)*0.5)), 3)
        eff_range = round(base["range_km"] * (0.8 + mod*0.2), 2)

        st.markdown(f"""
        <div style="margin-top: 20px;">
        <div class="metric-label">BASE STATS</div>
        <div style="font-family: Share Tech Mono, monospace; font-size: 11px; 
                    line-height: 2.2; color: #6a8aaa; margin-bottom: 16px;">
            ATK:   {base['atk']}<br>
            DEF:   {base['def']:.0%}<br>
            RANGE: {base['range_km']} km<br>
            SPEED: {base['speed']} km/h<br>
            HP:    {base['hp']}
        </div>

        <div class="metric-label">WITH {sel_terrain.upper()} TERRAIN ({mod:.2f}x)</div>
        <div style="font-family: Share Tech Mono, monospace; font-size: 11px; line-height: 2.2;">
            <span style="color:{'#00e87a' if eff_atk > base['atk'] else '#ff6a6a'}">
                ATK:   {eff_atk} {'▲' if eff_atk > base['atk'] else '▼' if eff_atk < base['atk'] else '—'}
            </span><br>
            <span style="color:{'#00e87a' if eff_def > base['def'] else '#ff6a6a'}">
                DEF:   {eff_def:.0%} {'▲' if eff_def > base['def'] else '▼' if eff_def < base['def'] else '—'}
            </span><br>
            <span style="color:{'#00e87a' if eff_range > base['range_km'] else '#ff6a6a'}">
                RANGE: {eff_range} km {'▲' if eff_range > base['range_km'] else '▼'}
            </span>
        </div>
        </div>
        """, unsafe_allow_html=True)


# ─── TAB 3: SARATHI ANALYSIS ─────────────────────────────────────
with tab3:
    if assessment is None:
        st.markdown("""
        <div style="background:#070f1c; border:1px solid #1a3050; padding:60px; 
                    text-align:center; font-family: Share Tech Mono, monospace; margin-top:20px;">
            <div style="font-size:40px; margin-bottom:16px; color:#1a3050">◈</div>
            <div style="color:#3a6080; letter-spacing:3px; font-size:12px">
                DEPLOY UNITS AND RUN SARATHI ANALYSIS TO GENERATE ASSESSMENT
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        a = assessment
        wp = a.get("win_probability", a.get("win_prob", 0.5))
        wp_color = "#00e87a" if wp > 0.6 else "#ffad00" if wp > 0.4 else "#ff3b3b"

        # Top row: gauge + recommendation
        g_col, r_col = st.columns([2, 3], gap="medium")

        with g_col:
            st.plotly_chart(build_win_prob_gauge(wp), use_container_width=True,
                            config={"displayModeBar": False})
            # Force strength bars
            b_str = sum(
                (u["hp"]/UNIT_STATS_BASE[u["type"]]["hp"]) * UNIT_STATS_BASE[u["type"]]["atk"] * u.get("terrain_mod",1.0)
                for u in units if u["faction"]=="blue" and u["hp"]>0
            )
            r_str = sum(
                (u["hp"]/UNIT_STATS_BASE[u["type"]]["hp"]) * UNIT_STATS_BASE[u["type"]]["atk"] * u.get("terrain_mod",1.0)
                for u in units if u["faction"]=="red" and u["hp"]>0
            )
            total = b_str + r_str or 1
            b_pct = round(b_str / total * 100, 1)
            r_pct = round(r_str / total * 100, 1)

            st.markdown(f"""
            <div style="margin-top: 10px;">
                <div class="metric-label">COMBAT POWER INDEX</div>
                <div style="background:#0a1828; height:12px; margin:8px 0 4px 0; border:1px solid #1a3050;">
                    <div style="background:linear-gradient(90deg,#1a6aff,#4a9aff); height:100%; width:{b_pct}%;"></div>
                </div>
                <div style="font-family:Share Tech Mono,monospace; font-size:10px; display:flex; justify-content:space-between;">
                    <span style="color:#4a9aff">BLUE {b_pct}%</span>
                    <span style="color:#ff6a6a">RED {r_pct}%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with r_col:
            st.markdown('<div class="section-header">STRATEGIC RECOMMENDATION</div>', unsafe_allow_html=True)
            st.markdown(f"""
            <div class="recommendation">
                <div class="rec-label">▶ SARATHI DIRECTIVE — TURN {a['turn']}</div>
                {a['recommendation']}
            </div>
            """, unsafe_allow_html=True)

            # Per-unit recommendations
            st.markdown('<div class="section-header">UNIT-LEVEL DEPLOYMENT ORDERS</div>', unsafe_allow_html=True)
            for u in [x for x in units if x["faction"]=="blue" and x["hp"]>0]:
                rec = sarathi_recommend(u, grid, units)
                moved = rec["row"] != u["row"] or rec["col"] != u["col"]
                action = "REPOSITION" if moved else "HOLD POSITION"
                action_color = "#f0c040" if moved else "#00e87a"
                st.markdown(f"""
                <div style="border:1px solid #1a3050; background:#070f1c; 
                            padding:10px 14px; margin:6px 0;">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                        <span style="font-family:Share Tech Mono,monospace; font-size:11px; color:#4a9aff;">
                            {UNIT_ICONS.get(u['type'],'●')} {u['label']}
                        </span>
                        <span style="font-family:Share Tech Mono,monospace; font-size:9px; 
                                     color:{action_color}; border:1px solid {action_color}44; padding:2px 8px;">
                            {action}
                        </span>
                    </div>
                    <div style="font-family:Rajdhani,sans-serif; font-size:13px; color:#8aaaca; line-height:1.5;">
                        {rec['reason']}
                    </div>
                    <div style="font-family:Share Tech Mono,monospace; font-size:9px; color:#3a6080; margin-top:6px;">
                        {'→ MOVE TO' if moved else '◈ CURRENT'} ({rec['row']},{rec['col']}) · 
                        {rec['terrain'].upper()} · EFFECTIVENESS: {rec['mod']:.2f}x
                    </div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown('<div class="tactical-divider"></div>', unsafe_allow_html=True)

        # Threats and Opportunities
        t_col, o_col = st.columns(2, gap="medium")

        with t_col:
            st.markdown('<div class="section-header">⚠ THREAT ASSESSMENT</div>', unsafe_allow_html=True)
            if not a["threats"]:
                st.markdown("""
                <div style="font-family:Share Tech Mono,monospace; font-size:10px; 
                            color:#00e87a; padding:12px; border:1px solid #1a4a2a; background:rgba(0,80,40,0.1);">
                    ✓ NO IMMEDIATE THREATS DETECTED
                </div>""", unsafe_allow_html=True)
            else:
                for t in a["threats"]:
                    st.markdown(f"""
                    <div class="threat-row">
                        <div>
                            <span style="color:#ff6a6a">{t['enemy']}</span>
                            <span style="color:#3a6080"> → </span>
                            <span style="color:#ffad00">{t['threatening']}</span>
                        </div>
                        <div style="color:#3a6080">{t['distance_km']} km</div>
                    </div>
                    """, unsafe_allow_html=True)

        with o_col:
            st.markdown('<div class="section-header">✦ FIRE OPPORTUNITIES</div>', unsafe_allow_html=True)
            if not a["opportunities"]:
                st.markdown("""
                <div style="font-family:Share Tech Mono,monospace; font-size:10px; 
                            color:#3a6080; padding:12px; border:1px solid #1a3050;">
                    NO TARGETS IN ENGAGEMENT RANGE
                </div>""", unsafe_allow_html=True)
            else:
                for o in a["opportunities"]:
                    st.markdown(f"""
                    <div class="opp-row">
                        <span style="color:#4a9aff">{o['unit']}</span>
                        <span style="color:#3a6080"> can engage </span>
                        <span style="color:#ff6a6a">{o['target']}</span>
                        <span style="color:#3a6080"> — EXP DMG: </span>
                        <span style="color:#f0c040">{o['exp_dmg']}</span>
                        <span style="color:#3a6080"> @ {o['dist_km']} km</span>
                    </div>
                    """, unsafe_allow_html=True)

        # Full unit status table
        st.markdown('<div class="section-header">FULL FORCE STATUS</div>', unsafe_allow_html=True)
        if units:
            table_rows = []
            for u in units:
                base = UNIT_STATS_BASE[u["type"]]
                mod  = u.get("terrain_mod", 1.0)
                hp_pct = u["hp"] / base["hp"] * 100
                status = "DESTROYED" if u["hp"]<=0 else "CRITICAL" if u["hp"]<30 else "DEGRADED" if u["hp"]<70 else "OPERATIONAL"
                table_rows.append({
                    "Label":       u["label"],
                    "Faction":     u["faction"].upper(),
                    "Type":        u["type"].replace("_"," ").title(),
                    "Position":    f"({u['row']},{u['col']})",
                    "Terrain":     u.get("current_terrain","?").title(),
                    "HP":          f"{u['hp']:.0f}%",
                    "Terrain Mod": f"{mod:.2f}x",
                    "Eff. ATK":    f"{round(base['atk']*mod,1)}",
                    "Eff. DEF":    f"{min(0.95,base['def']*(1+(mod-1)*0.5)):.0%}",
                    "Status":      status,
                })
            df_status = pd.DataFrame(table_rows)
            st.dataframe(df_status, use_container_width=True, hide_index=True, height=280)
