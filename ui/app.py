"""
ui/app.py

ACP Protocol Debugger — Streamlit UI.

Run from the repo root:
    streamlit run ui/app.py

Features:
  - FSM state diagram: all 8 states, current state highlighted
  - Two-column agent chat view: Planner (left) | Executor (right)
  - Protocol events shown as timeline between them
  - Step-through mode: Next Step button advances one protocol event at a time
  - Run All: disables stepping, runs to completion
  - Expandable full content for every event (agent outputs, eval decisions, etc.)
  - Event log tab: full structured chronological log
  - Metrics tab: session summary when complete
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import streamlit as st

from ui.runner import SessionRunner, StepEvent
from acp.backend import BackendConfig

# ── Page config ───────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="ACP Protocol Debugger",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────

st.markdown("""
<style>
  .event-card {
    border-radius: 8px;
    padding: 8px 12px;
    margin: 4px 0;
    font-size: 13px;
    line-height: 1.4;
  }
  .card-planner  { background: #EFF6FF; border-left: 3px solid #3B82F6; }
  .card-executor { background: #ECFDF5; border-left: 3px solid #10B981; }
  .card-protocol { background: #F8FAFC; border-left: 3px solid #94A3B8; }
  .card-noise    { background: #FEF3C7; border-left: 3px solid #F59E0B; }
  .card-end-ok   { background: #D1FAE5; border-left: 3px solid #059669; }
  .card-end-fail { background: #FEE2E2; border-left: 3px solid #EF4444; }
  .card-error    { background: #FEE2E2; border-left: 3px solid #DC2626; }
  .badge {
    display: inline-block;
    border-radius: 4px;
    padding: 1px 7px;
    font-size: 11px;
    font-weight: 600;
    margin-right: 5px;
  }
  .badge-pass    { background:#D1FAE5; color:#065F46; }
  .badge-fail    { background:#FEE2E2; color:#991B1B; }
  .badge-approve { background:#D1FAE5; color:#065F46; }
  .badge-reject  { background:#FEF3C7; color:#92400E; }
  .badge-corrupt { background:#FEF3C7; color:#92400E; }
  .step-num { color:#94A3B8; font-size:11px; }
</style>
""", unsafe_allow_html=True)

# ── Session state init ────────────────────────────────────────────────────────

if "runner" not in st.session_state:
    st.session_state.runner = SessionRunner()
if "started" not in st.session_state:
    st.session_state.started = False

runner: SessionRunner = st.session_state.runner


# ── FSM SVG diagram ───────────────────────────────────────────────────────────

def _fsm_svg(current: str) -> str:
    """Render the ACP FSM as an SVG with the current state highlighted."""

    STROKE = {
        "INIT":        "#94A3B8",
        "NEGOTIATING": "#F59E0B",
        "AGREED":      "#D97706",
        "EXECUTING":   "#10B981",
        "HOLD":        "#10B981",
        "VERIFYING":   "#3B82F6",
        "COMMITTED":   "#059669",
        "ABORTED":     "#EF4444",
    }
    FILL = {
        "INIT":        "#F8FAFC",
        "NEGOTIATING": "#FFFBEB",
        "AGREED":      "#FEF3C7",
        "EXECUTING":   "#ECFDF5",
        "HOLD":        "#ECFDF5",
        "VERIFYING":   "#EFF6FF",
        "COMMITTED":   "#D1FAE5",
        "ABORTED":     "#FEF2F2",
    }

    # node top-left positions; boxes are W×H
    W, H = 100, 30
    nodes = {
        "INIT":        (10,  25),
        "NEGOTIATING": (130, 25),
        "AGREED":      (250, 25),
        "EXECUTING":   (370, 25),
        "VERIFYING":   (490, 25),
        "COMMITTED":   (610, 25),
        "HOLD":        (370, 90),
        "ABORTED":     (490, 90),
    }

    def cx(s): return nodes[s][0] + W // 2
    def cy(s): return nodes[s][1] + H // 2
    def right(s): return (nodes[s][0] + W, cy(s))
    def left(s):  return (nodes[s][0],     cy(s))
    def bot(s):   return (cx(s), nodes[s][1] + H)
    def top(s):   return (cx(s), nodes[s][1])

    p: list[str] = []
    p.append('<svg xmlns="http://www.w3.org/2000/svg" width="730" height="135" '
             'style="font-family:system-ui,sans-serif;display:block">')

    # Arrow markers
    p.append('''<defs>
  <marker id="ah"  markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
    <polygon points="0,0 7,3.5 0,7" fill="#64748B"/></marker>
  <marker id="aho" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
    <polygon points="0,0 7,3.5 0,7" fill="#F59E0B"/></marker>
  <marker id="ahr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
    <polygon points="0,0 7,3.5 0,7" fill="#EF4444"/></marker>
</defs>''')

    def line(x1, y1, x2, y2, color="#64748B", mid="ah", dash="", w=1.5):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                f'stroke="{color}" stroke-width="{w}" marker-end="url(#{mid})"{da}/>')

    # ── Happy-path arrows ─────────────────────────────────────────────────────
    for src, dst in [("INIT","NEGOTIATING"),("NEGOTIATING","AGREED"),
                     ("AGREED","EXECUTING"),("EXECUTING","VERIFYING"),
                     ("VERIFYING","COMMITTED")]:
        r = right(src); l = left(dst)
        p.append(line(r[0], r[1], l[0]-5, l[1]))

    # ── EXECUTING ↔ HOLD ──────────────────────────────────────────────────────
    bex, bey = bot("EXECUTING");  tex, tey = top("HOLD")
    p.append(line(bex-6, bey, tex-6, tey-5))                            # down
    p.append(line(tex+6, tey, bex+6, bey+5, dash="4,3"))                # up dashed

    # ── VERIFYING → ABORTED ───────────────────────────────────────────────────
    bvx, bvy = bot("VERIFYING"); tax, tay = top("ABORTED")
    p.append(line(bvx, bvy, tax, tay-5, color="#EF4444", mid="ahr"))

    # ── VERIFYING → EXECUTING (retry, routed below boxes) ────────────────────
    vbx, vby = bot("VERIFYING"); ebx, eby = bot("EXECUTING")
    p.append(f'<path d="M{vbx},{vby} L{vbx},{vby+28} L{ebx},{eby+28} L{ebx},{eby+5}" '
             f'stroke="#F59E0B" stroke-width="1.5" fill="none" '
             f'stroke-dasharray="5,3" marker-end="url(#aho)"/>')
    p.append(f'<text x="{(vbx+ebx)//2}" y="{vby+42}" text-anchor="middle" '
             f'font-size="9" fill="#D97706">retry</text>')

    # ── NEGOTIATING self-loop (renegotiation) ─────────────────────────────────
    nx, ny = nodes["NEGOTIATING"]
    p.append(f'<path d="M{nx+28},{ny} C{nx+28},{ny-24} {nx+72},{ny-24} {nx+72},{ny}" '
             f'stroke="#F59E0B" stroke-width="1.5" fill="none" marker-end="url(#aho)"/>')
    p.append(f'<text x="{nx+50}" y="{ny-18}" text-anchor="middle" '
             f'font-size="9" fill="#D97706">reject loop</text>')

    # ── Draw boxes on top of arrows ───────────────────────────────────────────
    for state, (x, y) in nodes.items():
        sc = STROKE.get(state, "#94A3B8")
        fc = FILL.get(state, "#F8FAFC")
        is_cur = (state == current)
        sw = 3 if is_cur else 1.5
        fw = "bold" if is_cur else "normal"

        if is_cur:
            p.append(f'<rect x="{x-4}" y="{y-4}" width="{W+8}" height="{H+8}" '
                     f'rx="8" fill="{sc}" opacity="0.18"/>')

        p.append(f'<rect x="{x}" y="{y}" width="{W}" height="{H}" '
                 f'rx="5" fill="{fc}" stroke="{sc}" stroke-width="{sw}"/>')

        label = state

        p.append(f'<text x="{x+W//2}" y="{y+H//2+4}" text-anchor="middle" '
                 f'font-size="11" font-weight="{fw}" fill="{sc}">{label}</text>')

    p.append("</svg>")
    return "".join(p)


# ── Event card renderer ───────────────────────────────────────────────────────

def _decision_badge(decision: str) -> str:
    cls = {
        "PASS":      "badge-pass",
        "FAIL":      "badge-fail",
        "APPROVE":   "badge-approve",
        "REJECT":    "badge-reject",
        "CORRUPTED": "badge-corrupt",
    }.get(decision, "")
    return f'<span class="badge {cls}">{decision}</span>' if cls else ""


def render_event(ev: StepEvent, show_step: bool = True) -> None:
    """Render a single StepEvent as a styled card with an expander for full content."""

    # Pick card style
    if ev.kind == "session_end":
        css = "card-end-ok" if "COMMITTED" in ev.detail else "card-end-fail"
    elif ev.kind == "error":
        css = "card-error"
    elif "NOISE" in ev.event:
        css = "card-noise"
    elif ev.agent in ("Planner",):
        css = "card-planner"
    elif ev.agent in ("Executor",):
        css = "card-executor"
    else:
        css = "card-protocol"

    step_span = f'<span class="step-num">#{ev.step_num} </span>' if show_step else ""
    badge = _decision_badge(ev.decision)
    agent_span = f"<b>{ev.agent}</b> · " if ev.agent else ""
    detail_text = ev.detail[:160] + ("..." if len(ev.detail) > 160 else "")

    st.markdown(
        f'<div class="event-card {css}">'
        f'{step_span}{agent_span}{badge}'
        f'<b>{ev.event}</b>  '
        f'<span style="color:#475569">{detail_text}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # Expandable full content
    if ev.content and ev.kind in ("output", "analysis", "error"):
        with st.expander("Full content", expanded=False):
            if isinstance(ev.content, str):
                st.code(ev.content, language="json" if ev.content.strip().startswith("{") else None)
            elif isinstance(ev.content, dict):
                st.json(ev.content)
            else:
                st.write(ev.content)


# ── Sidebar ───────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("## ACP Debugger")
    st.divider()

    scenario_name = st.selectbox(
        "Scenario",
        options=list(SessionRunner.SCENARIOS.keys()),
        format_func=lambda k: SessionRunner.SCENARIO_LABELS.get(k, k),
    )

    noise_rate = st.slider("Noise Rate (ε)", 0.0, 0.5, 0.2, 0.05,
                           help="Probability that each execution output is corrupted")

    backend_choice = st.radio("LLM Backend", ["anthropic", "ollama", "lm_studio"])
    if backend_choice == "anthropic":
        backend = BackendConfig.anthropic()
    elif backend_choice == "ollama":
        ollama_model = st.text_input("Ollama model", "llama3.1:8b")
        backend = BackendConfig.ollama(model=ollama_model)
    else:
        backend = BackendConfig.lm_studio()

    step_mode = st.toggle("Step-through mode", value=True,
                          help="Pause after each protocol event and wait for Next Step")

    st.divider()

    col_a, col_b = st.columns(2)
    start_clicked = col_a.button(
        "Start", type="primary", use_container_width=True,
        disabled=runner.is_running,
    )
    reset_clicked = col_b.button("Reset", use_container_width=True)

    if start_clicked:
        runner.reset()
        runner.start(scenario_name, noise_rate, backend, step_mode=step_mode)
        st.session_state.started = True
        st.rerun()

    if reset_clicked:
        runner.reset()
        st.session_state.started = False
        st.rerun()

    st.divider()
    if runner.is_running:
        st.success("Running")
    elif runner.is_done and st.session_state.started:
        last = runner.all_events[-1] if runner.all_events else None
        if last and last.kind == "session_end":
            label = "Complete — COMMITTED" if "COMMITTED" in last.detail else "Complete — ABORTED"
            st.info(label)
        else:
            st.info("Complete")
    elif st.session_state.started:
        st.warning("Paused — click Next Step")
    else:
        st.caption("Configure above and press Start")


# ── Drain pending events ──────────────────────────────────────────────────────

if st.session_state.started:
    runner.drain_events()

events = runner.all_events
current_fsm = runner.current_fsm_state


# ── Header ────────────────────────────────────────────────────────────────────

c_title, c_state = st.columns([4, 1])
with c_title:
    st.markdown("# ACP Protocol Debugger")
with c_state:
    state_colors = {
        "INIT": "gray", "NEGOTIATING": "orange", "AGREED": "orange",
        "EXECUTING": "green", "HOLD": "green", "VERIFYING": "blue",
        "COMMITTED": "green", "ABORTED": "red",
    }
    st.markdown(f"**State**")
    st.markdown(
        f'<span style="font-size:1.1em;font-weight:bold;color:'
        f'{"#059669" if current_fsm == "COMMITTED" else "#EF4444" if current_fsm == "ABORTED" else "#1D4ED8"}">'
        f'{current_fsm}</span> '
        f'<span style="color:#94A3B8;font-size:0.85em">step {runner.step_num}</span>',
        unsafe_allow_html=True,
    )

# FSM diagram
st.markdown(_fsm_svg(current_fsm), unsafe_allow_html=True)
st.divider()


# ── Step controls ─────────────────────────────────────────────────────────────

if st.session_state.started and not runner.is_done:
    ctrl_cols = st.columns([1, 1, 1, 4])

    with ctrl_cols[0]:
        next_clicked = st.button(
            "Next Step",
            type="primary",
            use_container_width=True,
            disabled=not step_mode,
            help="Advance one protocol event (triggers LLM call if it's an agent turn)",
        )
    with ctrl_cols[1]:
        run_all_clicked = st.button(
            "Run All",
            use_container_width=True,
            help="Disable stepping and run the session to completion",
        )
    with ctrl_cols[2]:
        st.write("")  # spacer

    if next_clicked:
        prev_count = len(runner.all_events)
        runner.next_step()
        # Poll until the new event arrives (LLM calls can take up to ~60s)
        deadline = time.time() + 90
        while time.time() < deadline:
            runner.drain_events()
            if len(runner.all_events) > prev_count:
                break
            time.sleep(0.25)
        st.rerun()

    if run_all_clicked:
        runner.run_all()
        # Poll until session is done
        while not runner.is_done:
            time.sleep(0.4)
            runner.drain_events()
        runner.drain_events()
        st.rerun()

    st.divider()
elif st.session_state.started and runner.is_done:
    st.divider()


# ── Main content tabs ─────────────────────────────────────────────────────────

tab_proto, tab_log, tab_metrics = st.tabs(["Protocol View", "Event Log", "Metrics"])


# ── Protocol View tab ─────────────────────────────────────────────────────────

with tab_proto:
    if not events:
        st.info("Press **Start** then **Next Step** to begin stepping through the protocol.")
    else:
        col_l, col_c, col_r = st.columns([5, 3, 5])

        with col_l:
            st.markdown(
                '<div style="text-align:center;padding:6px 0;background:#EFF6FF;'
                'border-radius:8px;margin-bottom:8px;font-weight:600;color:#1D4ED8">'
                'Planner (Requesting)</div>',
                unsafe_allow_html=True,
            )
        with col_c:
            st.markdown(
                '<div style="text-align:center;padding:6px 0;background:#F8FAFC;'
                'border-radius:8px;margin-bottom:8px;font-weight:600;color:#475569">'
                'Protocol</div>',
                unsafe_allow_html=True,
            )
        with col_r:
            st.markdown(
                '<div style="text-align:center;padding:6px 0;background:#ECFDF5;'
                'border-radius:8px;margin-bottom:8px;font-weight:600;color:#065F46">'
                'Executor (Responding)</div>',
                unsafe_allow_html=True,
            )

        # Render each event in the appropriate column
        for ev in events:
            left_col, mid_col, right_col = st.columns([5, 3, 5])

            is_planner  = ev.agent == "Planner"
            is_executor = ev.agent == "Executor"

            if is_planner:
                with left_col:
                    render_event(ev)
            elif is_executor:
                with right_col:
                    render_event(ev)
            else:
                # Protocol / FSM / noise events — span full width via center column
                # but also show a subtle marker in left or right if relevant
                with mid_col:
                    render_event(ev)


# ── Event Log tab ─────────────────────────────────────────────────────────────

with tab_log:
    if not events:
        st.info("No events yet. Start a session to see the log.")
    else:
        # Filter controls
        filter_kinds = st.multiselect(
            "Filter by type",
            options=["protocol", "output", "analysis", "session_end", "error"],
            default=["protocol", "output", "analysis", "session_end", "error"],
        )

        filtered = [e for e in events if e.kind in filter_kinds]

        for ev in filtered:
            ts = time.strftime("%H:%M:%S", time.localtime(ev.timestamp))
            kind_color = {
                "protocol": "#64748B",
                "output":   "#10B981",
                "analysis": "#3B82F6",
                "session_end": "#059669",
                "error":    "#EF4444",
            }.get(ev.kind, "#64748B")

            with st.expander(
                f"#{ev.step_num:03d}  [{ts}]  {ev.event}"
                + (f"  [{ev.decision}]" if ev.decision else "")
                + f"  — {ev.detail[:80]}",
                expanded=False,
            ):
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.markdown(f"**FSM state:** `{ev.fsm_state}`")
                    st.markdown(f"**Kind:** `{ev.kind}`")
                    if ev.agent:
                        st.markdown(f"**Agent:** `{ev.agent}`")
                    if ev.decision:
                        st.markdown(f"**Decision:** `{ev.decision}`")
                with col2:
                    st.markdown(f"**Detail:** {ev.detail}")
                    if ev.content:
                        if isinstance(ev.content, str):
                            st.code(ev.content,
                                    language="json" if ev.content.strip().startswith("{") else None)
                        elif isinstance(ev.content, dict):
                            st.json(ev.content)
                        else:
                            st.write(ev.content)


# ── Metrics tab ───────────────────────────────────────────────────────────────

with tab_metrics:
    end_event = next((e for e in events if e.kind == "session_end"), None)

    if not end_event:
        st.info("Metrics will appear when the session completes.")
    else:
        m = end_event.content  # SessionMetrics object

        success = getattr(m, "success", False)
        st.markdown(f"## {'COMMITTED' if success else 'ABORTED'}")

        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Steps",        getattr(m, "steps", "—"))
        c2.metric("Retries",      getattr(m, "retries", "—"))
        c3.metric("Error Objects",getattr(m, "error_objects_issued", "—"))
        c4.metric("Tokens",       getattr(m, "tokens", "—"))
        c5.metric("Duration",     f"{getattr(m, 'duration_seconds', 0):.1f}s")

        st.divider()

        c6, c7 = st.columns(2)
        c6.metric("Contract Revisions", getattr(m, "contract_revisions", "—"))
        c7.metric("Negotiation Rounds", getattr(m, "negotiation_rounds", "—"))

        st.divider()
        st.markdown("#### Event breakdown")

        kind_counts: dict[str, int] = {}
        decision_counts: dict[str, int] = {}
        for ev in events:
            kind_counts[ev.kind] = kind_counts.get(ev.kind, 0) + 1
            if ev.decision:
                decision_counts[ev.decision] = decision_counts.get(ev.decision, 0) + 1

        cc1, cc2 = st.columns(2)
        with cc1:
            st.markdown("**By event type**")
            for k, v in sorted(kind_counts.items()):
                st.markdown(f"- `{k}`: {v}")
        with cc2:
            st.markdown("**By decision**")
            for k, v in sorted(decision_counts.items()):
                st.markdown(f"- `{k}`: {v}")

        # Full protocol trace
        st.divider()
        st.markdown("#### Full protocol trace")
        trace_lines = []
        for ev in events:
            agent_tag = f" [{ev.agent}]" if ev.agent else ""
            decision_tag = f" → {ev.decision}" if ev.decision else ""
            trace_lines.append(
                f"#{ev.step_num:03d}  {ev.fsm_state:<12}  "
                f"{ev.event:<22}{agent_tag}{decision_tag}  {ev.detail[:60]}"
            )
        st.code("\n".join(trace_lines), language=None)
