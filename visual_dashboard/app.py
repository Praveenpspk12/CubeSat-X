
import sys
import subprocess
from pathlib import Path
from html import escape

import streamlit as st

# ==========================================================
# CUBESAT-X | MISSION CONTROL
# Apple-inspired light interface
# Presentation redesign only. Simulation interfaces unchanged.
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from visual_dashboard.simulation_controller import SimulationController


st.set_page_config(
    page_title="CubeSat-X | Mission Control",
    page_icon="C",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ----------------------------------------------------------
# SESSION STATE
# ----------------------------------------------------------

if "controller" not in st.session_state:
    st.session_state.controller = SimulationController()

if "fault_result" not in st.session_state:
    st.session_state.fault_result = None

if "test_result" not in st.session_state:
    st.session_state.test_result = None

controller = st.session_state.controller


# ----------------------------------------------------------
# DESIGN SYSTEM
# ----------------------------------------------------------

st.markdown(
    """
    <style>
    :root {
        --background: #eef2f7;
        --surface: #ffffff;
        --surface-soft: #f5f8fc;
        --border: #d5deea;
        --text: #14243a;
        --secondary: #43536a;
        --muted: #64748b;
        --blue: #1769d2;
        --blue-dark: #1054ad;
        --blue-soft: #e5efff;
        --green: #13764d;
        --green-soft: #e4f5eb;
        --amber: #98600c;
        --amber-soft: #fff2d8;
        --red: #b52e36;
        --red-soft: #ffebed;
    }

    html, body, [class*="css"] {
        font-family: -apple-system, BlinkMacSystemFont,
            "SF Pro Display", "SF Pro Text",
            "Segoe UI", Arial, sans-serif !important;
        color: var(--text) !important;
        font-size: 16px !important;
    }

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background: var(--background) !important;
        color: var(--text) !important;
    }

    [data-testid="stHeader"] {
        background: #eef2f7 !important;
    }

    [data-testid="stSidebar"] {
        background: #ffffff !important;
        border-right: 1px solid var(--border) !important;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding: 28px 18px !important;
    }

    [data-testid="stSidebar"] * {
        color: var(--text);
    }

    [data-testid="stSidebar"] label {
        font-size: 15px !important;
        color: var(--secondary) !important;
    }

    .block-container {
        max-width: 1500px;
        padding-top: 2.5rem;
        padding-bottom: 4rem;
        padding-left: 3rem;
        padding-right: 3rem;
    }

    /* Global typography */

    h1, h2, h3, h4 {
        color: var(--text) !important;
        font-weight: 750 !important;
        letter-spacing: -0.6px !important;
    }

    h1 { font-size: 36px !important; }
    h2 { font-size: 28px !important; }
    h3 { font-size: 22px !important; }
    h4 { font-size: 19px !important; }

    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    .stMarkdown p {
        color: var(--secondary) !important;
        font-size: 16px !important;
        line-height: 1.75 !important;
    }

    [data-testid="stCaptionContainer"] p,
    .stCaption {
        color: var(--muted) !important;
        font-size: 14px !important;
    }

    hr {
        border: none !important;
        border-top: 1px solid var(--border) !important;
        margin: 1.7rem 0 !important;
    }

    /* Brand */

    .brand-mark {
        font-size: 25px;
        font-weight: 800;
        letter-spacing: -1px;
        color: #14243a;
        margin: 4px 0 5px;
    }

    .brand-sub {
        color: #53647a;
        font-size: 14px;
        font-weight: 500;
        margin-bottom: 26px;
    }

    .sidebar-heading {
        color: #53647a;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1.2px;
        text-transform: uppercase;
        margin: 18px 0 12px;
    }

    .sidebar-note {
        color: #43536a;
        font-size: 14px;
        line-height: 2;
    }

    /* Main header */

    .eyebrow {
        color: #1769d2;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 1.7px;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    .main-title {
        color: #14243a;
        font-size: 46px;
        line-height: 1.15;
        font-weight: 800;
        letter-spacing: -2px;
        margin: 0 0 10px;
    }

    .main-subtitle {
        color: #53647a;
        font-size: 17px;
        line-height: 1.6;
    }

    .top-status {
        display: inline-flex;
        align-items: center;
        gap: 9px;
        padding: 11px 17px;
        border-radius: 999px;
        background: #e4f5eb;
        border: 1px solid #b9e3ca;
        color: #13764d;
        font-size: 13px;
        font-weight: 800;
        white-space: nowrap;
    }

    .status-dot {
        width: 9px;
        height: 9px;
        border-radius: 50%;
        background: #15965d;
    }

    /* Section hierarchy */

    .section-heading {
        color: #14243a;
        font-size: 23px;
        font-weight: 800;
        letter-spacing: -0.6px;
        margin: 36px 0 8px;
    }

    .section-kicker {
        color: #53647a;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1.3px;
        text-transform: uppercase;
        margin-bottom: 18px;
    }

    /* Metrics */

    .metric-card {
        background: #ffffff;
        border: 1px solid #d5deea;
        border-top: 4px solid #2878d8;
        border-radius: 15px;
        padding: 23px;
        min-height: 155px;
        box-shadow: 0 5px 18px rgba(24, 43, 69, 0.06);
    }

    .metric-label {
        color: #43536a;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 0.8px;
        text-transform: uppercase;
    }

    .metric-value {
        color: #14243a;
        font-size: 34px;
        font-weight: 800;
        line-height: 1.25;
        letter-spacing: -1px;
        margin-top: 20px;
        overflow-wrap: anywhere;
    }

    .metric-note {
        color: #64748b;
        font-size: 14px;
        margin-top: 9px;
        line-height: 1.5;
    }

    /* Information panels */

    .panel {
        background: #ffffff;
        border: 1px solid #d5deea;
        border-radius: 15px;
        padding: 23px;
        min-height: 110px;
        margin-bottom: 15px;
        box-shadow: 0 5px 18px rgba(24, 43, 69, 0.05);
    }

    .panel-heading {
        color: #14243a;
        font-size: 18px;
        font-weight: 800;
        margin-bottom: 14px;
    }

    .panel-copy {
        color: #43536a;
        font-size: 15px;
        line-height: 2;
    }

    .panel-copy b {
        color: #14243a;
        font-weight: 750;
    }

    /* Notices */

    .notice {
        background: #e5efff;
        border: 1px solid #b9d2f6;
        border-left: 5px solid #1769d2;
        border-radius: 12px;
        padding: 18px 21px;
        color: #193e70;
        font-size: 15px;
        line-height: 1.8;
        margin: 14px 0 22px;
    }

    .notice-neutral {
        background: #ffffff;
        border: 1px solid #d5deea;
        border-left: 5px solid #71839a;
        border-radius: 12px;
        padding: 18px 21px;
        color: #43536a;
        font-size: 15px;
        line-height: 1.8;
        margin: 12px 0 18px;
    }

    /* Spacecraft image */

    [data-testid="stImage"] img {
        border-radius: 15px;
        border: 1px solid #d5deea;
        box-shadow: 0 8px 24px rgba(24, 43, 69, 0.10);
    }

    .image-caption {
        color: #64748b;
        font-size: 13px;
        line-height: 1.7;
        margin-top: 10px;
    }

    /* Subsystem cards */

    .subsystem-card {
        background: #ffffff;
        border: 1px solid #d5deea;
        border-radius: 14px;
        padding: 22px;
        min-height: 140px;
        margin-bottom: 15px;
        box-shadow: 0 5px 18px rgba(24, 43, 69, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .subsystem-number {
        color: #1769d2;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1px;
    }

    .subsystem-name {
        color: #14243a;
        font-size: 17px;
        font-weight: 800;
        margin-top: 15px;
    }

    .subsystem-desc {
        color: #53647a;
        font-size: 14px;
        margin-top: 8px;
        line-height: 1.6;
    }

    /* Buttons */

    div[data-testid="stButton"] button {
        background: #1769d2 !important;
        color: #ffffff !important;
        border: 1px solid #1769d2 !important;
        border-radius: 11px !important;
        min-height: 51px !important;
        font-size: 16px !important;
        font-weight: 750 !important;
        letter-spacing: 0.1px;
        box-shadow: 0 4px 12px rgba(23, 105, 210, 0.16);
        transition: all 0.18s ease;
    }

    div[data-testid="stButton"] button:hover {
        background: #1054ad !important;
        border-color: #1054ad !important;
        color: #ffffff !important;
        transform: translateY(-1px);
        box-shadow: 0 7px 16px rgba(23, 105, 210, 0.22);
    }

    div[data-testid="stButton"] button p {
        color: #ffffff !important;
        font-size: 16px !important;
        font-weight: 750 !important;
    }

    div[data-testid="stButton"] button:focus {
        color: #ffffff !important;
        box-shadow: 0 0 0 3px rgba(23, 105, 210, 0.2);
    }

    /* Sidebar navigation */

    [data-testid="stSidebar"] [role="radiogroup"] {
        gap: 8px !important;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        padding: 10px 11px !important;
        border-radius: 10px !important;
        font-size: 15px !important;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background: #eaf1fb !important;
    }

    /* Native Streamlit metrics */

    [data-testid="stMetric"] {
        background: #ffffff !important;
        border: 1px solid #d5deea !important;
        border-radius: 13px !important;
        padding: 19px !important;
        box-shadow: 0 4px 15px rgba(24, 43, 69, 0.05);
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] p {
        color: #43536a !important;
        font-size: 14px !important;
        font-weight: 750 !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] div {
        color: #14243a !important;
        font-size: 30px !important;
        font-weight: 800 !important;
        letter-spacing: -0.6px;
    }

    [data-testid="stMetricDelta"] {
        font-size: 14px !important;
    }

    /* Dataframes */

    [data-testid="stDataFrame"] {
        border: 1px solid #d5deea !important;
        border-radius: 12px !important;
        overflow: hidden;
    }

    /* Expanders */

    [data-testid="stExpander"] {
        border: 1px solid #d5deea !important;
        border-radius: 12px !important;
        background: #ffffff !important;
    }

    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary p {
        color: #14243a !important;
        font-size: 15px !important;
        font-weight: 750 !important;
    }

    /* Inputs */

    [data-testid="stSelectbox"] label,
    [data-testid="stTextInput"] label,
    [data-testid="stNumberInput"] label {
        color: #14243a !important;
        font-size: 15px !important;
        font-weight: 700 !important;
    }

    [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
    [data-testid="stTextInput"] input {
        border-color: #c6d2e1 !important;
        border-radius: 9px !important;
        font-size: 15px !important;
        color: #14243a !important;
    }

    /* Alerts and code */

    [data-testid="stAlert"] {
        border-radius: 12px !important;
        font-size: 15px !important;
    }

    [data-testid="stCode"] {
        border-radius: 12px !important;
    }

    /* Footer */

    .footer {
        color: #53647a;
        font-size: 13px;
        font-weight: 700;
        text-align: center;
        letter-spacing: 0.8px;
        line-height: 1.8;
        padding: 20px 0 8px;
    }

    footer {
        visibility: hidden;
    }

    @media (max-width: 768px) {
        .main-title {
            font-size: 34px;
        }

        .block-container {
            padding: 1.2rem 1rem 2rem;
        }

        .metric-value {
            font-size: 27px;
        }

        .section-heading {
            font-size: 21px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ----------------------------------------------------------
# REUSABLE UI FUNCTIONS
# ----------------------------------------------------------

def section(title, kicker=None):
    st.markdown(
        f'<div class="section-heading">{escape(str(title))}</div>',
        unsafe_allow_html=True,
    )

    if kicker:
        st.markdown(
            f'<div class="section-kicker">{escape(str(kicker))}</div>',
            unsafe_allow_html=True,
        )


def metric_card(label, value, note):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{escape(str(label))}</div>
            <div class="metric-value">{escape(str(value))}</div>
            <div class="metric-note">{escape(str(note))}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def panel(title, description):
    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-heading">{escape(str(title))}</div>
            <div class="panel-copy">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def run_telemetry_cycle():
    result = controller.run_cycle()

    if result["status"] == "SUCCESS":
        st.success(result["message"])
    else:
        st.warning(result["message"])

    return result


def latest_telemetry():
    if controller.last_result:
        return controller.last_result["telemetry"]

    return None


# ----------------------------------------------------------
# SIDEBAR
# ----------------------------------------------------------

with st.sidebar:
    st.markdown(
        '<div class="brand-mark">CubeSat-X</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="brand-sub">Satellite mission control</div>',
        unsafe_allow_html=True,
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-heading">Workspace</div>',
        unsafe_allow_html=True,
    )

    page = st.radio(
        "MISSION NAVIGATION",
        [
            "Mission Overview",
            "Telemetry",
            "Communication",
            "Fault & Safe Mode",
            "RF Link Budget",
            "Verification",
        ],
        key="navigation",
        label_visibility="collapsed",
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-heading">System information</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="sidebar-note">
            <b>Platform</b> &nbsp; Python<br>
            <b>Interface</b> &nbsp; Streamlit<br>
            <b>Environment</b> &nbsp; Software simulation
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-heading">Mission statistics</div>',
        unsafe_allow_html=True,
    )

    st.metric("Simulation cycles", controller.cycle_count)
    st.metric("Packets received", controller.successful_packets)
    st.metric("Packets failed", controller.failed_packets)

    st.markdown("---")

    if st.button("Reset mission", use_container_width=True):
        controller.reset_mission()
        st.session_state.fault_result = None
        st.session_state.test_result = None
        st.rerun()


# ----------------------------------------------------------
# CURRENT SATELLITE STATE
# ----------------------------------------------------------

telemetry = latest_telemetry()

if telemetry is None:
    operating_mode = controller.simulator.obc.operating_mode
    battery = controller.simulator.obc.sensors.battery_percentage
    temperature = controller.simulator.obc.sensors.temperature
else:
    operating_mode = telemetry["operating_mode"]
    battery = telemetry["battery_percentage"]
    temperature = telemetry["temperature"]


# ----------------------------------------------------------
# GLOBAL HEADER
# ----------------------------------------------------------

head_left, head_right = st.columns([3.2, 1])

with head_left:
    st.markdown(
        '<div class="eyebrow">SPACE SYSTEMS / ENGINEERING CONSOLE</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="main-title">CubeSat-X</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="main-subtitle">'
        'Satellite avionics and mission simulation platform'
        '</div>',
        unsafe_allow_html=True,
    )

with head_right:
    st.markdown(
        """
        <div style="display:flex;justify-content:flex-end;padding-top:15px;">
            <span class="top-status">
                <span class="status-dot"></span>
                SIMULATION ACTIVE
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")


# ==========================================================
# PAGE 1 | MISSION OVERVIEW
# ==========================================================

if page == "Mission Overview":

    section("Mission overview", "CURRENT SIMULATION SNAPSHOT")

    st.markdown(
        """
        <div class="notice">
            This console is connected to the CubeSat-X software simulation
            engine. Sensor readings, telemetry packets and communication
            events are simulated locally.
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(4)

    cards = [
        ("Satellite status", operating_mode, "Onboard computer operating mode"),
        ("Battery level", f"{battery:.2f}%", "Simulated battery percentage"),
        ("Temperature", f"{temperature:.2f} °C", "Simulated sensor reading"),
        (
            "Packets received",
            str(controller.successful_packets),
            f"{controller.failed_packets} failed packets",
        ),
    ]

    for col, card in zip(cols, cards):
        with col:
            metric_card(*card)

    section("Mission control", "TELEMETRY EXECUTION")

    st.write(
        "Run one telemetry cycle through the simulated "
        "satellite-to-ground-station pipeline."
    )

    if st.button("Run telemetry cycle", use_container_width=True):
        run_telemetry_cycle()

    # ------------------------------------------------------
    # MISSION PERFORMANCE
    # ------------------------------------------------------

    section("Mission performance", "TELEMETRY AND LINK PERFORMANCE")

    history = controller.telemetry_history[-20:]

    if history:
        chart_left, chart_right = st.columns(2)

        with chart_left:
            st.markdown("### Temperature trend")
            st.caption("Recent simulated onboard temperature readings")

            st.line_chart(
                {
                    "Temperature (°C)": [
                        item["temperature"] for item in history
                    ]
                },
                height=260,
                use_container_width=True,
            )

        with chart_right:
            st.markdown("### Battery trend")
            st.caption("Recent simulated battery-level readings")

            st.line_chart(
                {
                    "Battery (%)": [
                        item["battery_percentage"] for item in history
                    ]
                },
                height=260,
                use_container_width=True,
            )

    else:
        st.info(
            "Mission performance charts will appear after the first "
            "successful telemetry collection."
        )

    total_packets = (
        controller.successful_packets + controller.failed_packets
    )

    success_rate = (
        controller.successful_packets / total_packets
        if total_packets else 0
    )

    st.markdown("### Communication reliability")

    reliability_left, reliability_right = st.columns([2, 1])

    with reliability_left:
        st.progress(success_rate)
        st.caption(
            f"Packet delivery success rate: {success_rate * 100:.1f}%"
        )

    with reliability_right:
        st.metric("Total packets processed", total_packets)

    section("Spacecraft overview", "REFERENCE PHOTOGRAPH AND MISSION DETAILS")

    craft_col, info_col = st.columns([1.15, 1])

    with craft_col:
        try:
            st.image(
                "https://commons.wikimedia.org/wiki/Special:FilePath/"
                "Qarman_CubeSat_deployed_from_ISS.jpg?width=1200",
                use_container_width=True,
            )

            st.markdown(
                """
                <div class="image-caption">
                    QARMAN CubeSat deployed from the International Space Station.
                    Photograph: NASA / Public domain.
                    Reference image only — not the CubeSat-X spacecraft.
                </div>
                """,
                unsafe_allow_html=True,
            )

        except Exception:
            st.markdown(
                """
                <div class="notice-neutral">
                    <b>CubeSat reference image</b><br>
                    The external photograph could not be loaded.
                    The simulation remains fully functional.
                </div>
                """,
                unsafe_allow_html=True,
            )

    with info_col:
        panel(
            "Mission information",
            f"<b>Satellite:</b> {escape(str(controller.simulator.config['satellite_id']))}<br>"
            f"<b>Mission:</b> {escape(str(controller.simulator.config['mission_name']))}<br>"
            "<b>Architecture:</b> Python software simulation<br>"
            "<b>Onboard computer:</b> Integrated<br>"
            "<b>Power monitoring:</b> Integrated<br>"
            "<b>Telemetry:</b> Integrated<br>"
            "<b>Ground station:</b> Integrated",
        )

        panel(
            "Current operating state",
            f"<b>Mode:</b> {escape(str(operating_mode))}<br>"
            f"<b>Battery:</b> {battery:.2f}%<br>"
            f"<b>Temperature:</b> {temperature:.2f} °C<br>"
            f"<b>Simulation cycles:</b> {controller.cycle_count}",
        )

    section("Mission subsystems", "SOFTWARE MODULES")

    subsystems = [
        ("01", "Onboard computer", "Satellite control and monitoring"),
        ("02", "Power system", "Battery and voltage monitoring"),
        ("03", "Sensors", "Simulated environmental readings"),
        ("04", "Communication", "Telemetry packets and commands"),
        ("05", "Ground station", "Packet reception and validation"),
        ("06", "Verification", "Automated software testing"),
    ]

    grid = st.columns(3)

    for index, (number, name, description) in enumerate(subsystems):
        with grid[index % 3]:
            st.markdown(
                f"""
                <div class="subsystem-card">
                    <div class="subsystem-number">MODULE / {number}</div>
                    <div class="subsystem-name">{escape(name)}</div>
                    <div class="subsystem-desc">{escape(description)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ==========================================================
# PAGE 2 | TELEMETRY
# ==========================================================

elif page == "Telemetry":

    section("Telemetry monitoring", "ONBOARD SENSOR DATA")

    if st.button("Collect new telemetry", use_container_width=True):
        run_telemetry_cycle()

    telemetry = latest_telemetry()

    if telemetry is None:
        st.info(
            "No telemetry has been collected yet. "
            "Run a telemetry cycle to populate the display."
        )

    else:
        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("Temperature", f"{telemetry['temperature']:.2f} °C")

        with c2:
            st.metric("Battery voltage", f"{telemetry['battery_voltage']:.2f} V")

        with c3:
            st.metric("Battery level", f"{telemetry['battery_percentage']:.2f}%")

        c4, c5, c6 = st.columns(3)

        with c4:
            st.metric("Power status", telemetry["power_status"])

        with c5:
            st.metric("Operating mode", telemetry["operating_mode"])

        with c6:
            st.metric("Satellite ID", telemetry["satellite_id"])

    section("Telemetry history", "SUCCESSFULLY RECEIVED PACKETS")

    if controller.telemetry_history:

        history = controller.telemetry_history

        temperature_data = {
            "Temperature (°C)": [
                item["temperature"] for item in history
            ]
        }

        battery_data = {
            "Battery (%)": [
                item["battery_percentage"] for item in history
            ]
        }

        chart_left, chart_right = st.columns(2)

        with chart_left:
            st.markdown("**Temperature trend**")
            st.line_chart(temperature_data)

        with chart_right:
            st.markdown("**Battery trend**")
            st.line_chart(battery_data)

        st.dataframe(
            history,
            use_container_width=True,
            hide_index=True,
        )

    else:
        panel(
            "Telemetry history",
            "Historical readings will appear after successful "
            "simulated packet reception.",
        )


# ==========================================================
# PAGE 3 | COMMUNICATION
# ==========================================================

elif page == "Communication":

    section("Communication system", "SATELLITE-TO-GROUND-STATION LINK")

    total_packets = (
        controller.successful_packets + controller.failed_packets
    )

    success_rate = (
        controller.successful_packets / total_packets * 100
        if total_packets else 0
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Successful packets", controller.successful_packets)

    with c2:
        st.metric("Failed packets", controller.failed_packets)

    with c3:
        st.metric("Delivery success rate", f"{success_rate:.1f}%")

    section("Telemetry transmission", "SIMULATED DATA PATH")

    st.markdown(
        """
        <div class="notice-neutral">
            <b>ONBOARD COMPUTER</b> &nbsp; → &nbsp;
            TELEMETRY PACKET &nbsp; → &nbsp;
            SIMULATED CHANNEL &nbsp; → &nbsp;
            <b>GROUND STATION</b>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("Transmit telemetry", use_container_width=True):
        run_telemetry_cycle()

    section("Communication configuration", "CHANNEL PARAMETERS")

    channel = controller.simulator.communication

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Latency", f"{channel.latency:.2f} s")

    with c2:
        st.metric(
            "Packet loss probability",
            f"{channel.packet_loss_probability * 100:.1f}%",
        )

    with c3:
        st.metric(
            "Corruption probability",
            f"{channel.corruption_probability * 100:.1f}%",
        )

    section("Packet history", "RECENT TRANSMISSION RESULTS")

    if controller.communication_history:

        st.dataframe(
            controller.communication_history,
            use_container_width=True,
            hide_index=True,
        )

    else:
        st.info("No communication events recorded yet.")

    panel(
        "Packet integrity",
        "CRC32 checksum validation is performed by the existing telemetry "
        "and ground-station modules. Packet delivery and validation are "
        "simulated in software.",
    )


# ==========================================================
# PAGE 4 | FAULT & SAFE MODE
# ==========================================================

elif page == "Fault & Safe Mode":

    section("Fault injection & safe mode", "SIMULATED FAILURE SCENARIOS")

    st.warning(
        "Fault injection deliberately changes simulated satellite conditions. "
        "Use Reset mission in the sidebar to restore the initial simulation state."
    )

    c1, c2 = st.columns(2)

    with c1:

        panel(
            "Battery fault",
            "Inject a low-battery condition to exercise power monitoring "
            "and safe-mode protection.",
        )

        if st.button("Inject low battery", use_container_width=True):
            st.session_state.fault_result = controller.inject_low_battery()
            st.rerun()

    with c2:

        panel(
            "Thermal fault",
            "Inject a high-temperature condition to exercise thermal "
            "protection logic.",
        )

        if st.button("Inject high temperature", use_container_width=True):
            st.session_state.fault_result = controller.inject_high_temperature()
            st.rerun()

    if st.session_state.fault_result is not None:

        section("Fault telemetry result")

        st.json(st.session_state.fault_result)

    section("Safe mode commands", "ONBOARD COMMAND HANDLER")

    cmd1, cmd2 = st.columns(2)

    with cmd1:
        if st.button("Enter safe mode", use_container_width=True):
            st.json(controller.execute_command("ENTER_SAFE_MODE"))

    with cmd2:
        if st.button("Exit safe mode", use_container_width=True):
            st.json(controller.execute_command("EXIT_SAFE_MODE"))

    section("Communication fault", "CHANNEL FAILURE / RECOVERY")

    fault_col, reset_col = st.columns(2)

    with fault_col:
        if st.button("Inject communication failure", use_container_width=True):
            controller.inject_communication_failure()
            st.warning("Simulated packet-loss probability set to 100%.")

    with reset_col:
        if st.button("Restore communication", use_container_width=True):
            controller.reset_communication()
            st.success("Original packet-loss setting restored.")

    section("Current satellite state", "LIVE SIMULATOR VALUES")

    s1, s2, s3 = st.columns(3)

    with s1:
        st.metric(
            "Operating mode",
            controller.simulator.obc.operating_mode,
        )

    with s2:
        st.metric(
            "Battery level",
            f"{controller.simulator.obc.sensors.battery_percentage:.2f}%",
        )

    with s3:
        st.metric(
            "Temperature",
            f"{controller.simulator.obc.sensors.temperature:.2f} °C",
        )


# ==========================================================
# PAGE 5 | RF LINK BUDGET
# ==========================================================

elif page == "RF Link Budget":

    section("RF link budget", "THEORETICAL RADIO-FREQUENCY ANALYSIS")

    st.markdown(
        """
        <div class="notice">
            These are theoretical RF link-budget calculations only.
            No real radio transmission, antenna operation or RF measurement
            is performed by this software.
        </div>
        """,
        unsafe_allow_html=True,
    )

    report = controller.get_rf_report()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Frequency", f"{report['frequency_mhz']} MHz")

    with c2:
        st.metric("Distance", f"{report['distance_km']} km")

    with c3:
        st.metric("Link margin", f"{report['link_margin']:.2f} dB")

    section("Calculated link budget", "PARAMETER BREAKDOWN")

    parameters = [
        ("Transmitter power", "30 dBm"),
        ("Transmit antenna gain", "2 dBi"),
        ("Receive antenna gain", "12 dBi"),
        (
            "Free-space path loss",
            f"{report['free_space_path_loss']:.2f} dB",
        ),
        ("Other losses", "2 dB"),
        (
            "Received signal power",
            f"{report['received_power']:.2f} dBm",
        ),
        ("Receiver sensitivity", "-110 dBm"),
        ("Link margin", f"{report['link_margin']:.2f} dB"),
    ]

    left, right = st.columns([2, 1])

    with left:

        for label, value in parameters:

            st.markdown(
                f"""
                <div class="panel"
                     style="min-height:0;padding:13px 16px;margin-bottom:8px;">
                    <span style="color:#69717d;font-size:12px;">
                        {escape(label)}
                    </span>
                    <span style="float:right;color:#252a32;
                                 font-size:12px;font-weight:650;">
                        {escape(value)}
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with right:

        panel(
            "Calculation scope",
            "Frequency: 437 MHz<br>"
            "Range: 500 km<br>"
            "Method: Free-space path loss<br>"
            "Output: Estimated received power and link margin",
        )


# ==========================================================
# PAGE 6 | VERIFICATION
# ==========================================================

elif page == "Verification":

    section("Software verification", "AUTOMATED TEST EXECUTION")

    st.markdown(
        """
        <div class="notice">
            Run the project's automated pytest suite against the current
            source code. Tests execute locally in the project Python
            environment.
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("Run all tests", use_container_width=True):

        with st.spinner("Running CubeSat-X verification suite..."):

            try:

                result = subprocess.run(
                    [
                        sys.executable,
                        "-m",
                        "pytest",
                        "-v",
                        "-p",
                        "no:cacheprovider",
                    ],
                    cwd=str(PROJECT_ROOT),
                    capture_output=True,
                    text=True,
                    timeout=120,
                )

                st.session_state.test_result = {
                    "returncode": result.returncode,
                    "stdout": result.stdout,
                    "stderr": result.stderr,
                }

            except subprocess.TimeoutExpired:

                st.session_state.test_result = {
                    "returncode": -1,
                    "stdout": "",
                    "stderr": "Test execution timed out.",
                }

            except Exception as error:

                st.session_state.test_result = {
                    "returncode": -1,
                    "stdout": "",
                    "stderr": str(error),
                }

    result = st.session_state.test_result

    if result is not None:

        if result["returncode"] == 0:
            st.success("All automated tests passed.")

        else:
            st.error("Verification failed. Review the output below.")

        st.code(
            result["stdout"] or result["stderr"],
            language="text",
        )

    section("Verification coverage", "TESTED SOFTWARE CAPABILITIES")

    panel(
        "Automated software testing",
        "Satellite behaviour, telemetry generation, communication, "
        "CRC32 packet validation, RF link-budget calculations, "
        "fault injection, mission logging, command handling and "
        "mission configuration validation.",
    )


# ----------------------------------------------------------
# EVENT LOG & FOOTER
# ----------------------------------------------------------

with st.expander("Mission event log"):
    st.text(controller.get_mission_events())

st.markdown("---")

st.markdown(
    """
    <div class="footer">
        CUBESAT-X &nbsp; · &nbsp;
        SOFTWARE-ONLY SATELLITE SIMULATION &nbsp; · &nbsp;
        NOT CONNECTED TO REAL SATELLITE HARDWARE
    </div>
    """,
    unsafe_allow_html=True,
)
