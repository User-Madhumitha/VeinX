"""Screen renderers for the VeinX interactive product mockup."""

import csv
import json
from collections import defaultdict
from datetime import datetime, time
from html import escape
from io import StringIO

import streamlit as st
import streamlit.components.v1 as components

from veinx.data import DEVICE_READINGS, SCAN_HISTORY, WEEKLY_ACTIVITY
from veinx.image_quality import inspect_image
from veinx.routines import build_routine
from veinx.ui import metric_card, page_heading


def _navigate(page):
    st.session_state.page = page
    st.rerun()


def _section_title(title, caption=None):
    st.markdown(f'<div class="section-heading">{title}</div>', unsafe_allow_html=True)
    if caption:
        st.markdown(f'<div class="section-caption">{caption}</div>', unsafe_allow_html=True)


def _session_scans():
    return st.session_state.setdefault("veinx_scans", [])


def _symptom_entries():
    return st.session_state.setdefault("veinx_symptom_entries", [])


def _render_voice_player(text):
    text_json = json.dumps(text).replace("</", "<\\/")
    components.html(
        f"""
        <div style="font-family:Arial,sans-serif;display:flex;align-items:center;gap:10px;flex-wrap:wrap">
          <button id="speak" style="border:0;border-radius:10px;padding:11px 16px;background:#0e9b91;color:#fff;font-weight:700;cursor:pointer">
            ▶ &nbsp; Read routine aloud
          </button>
          <button id="stop" style="border:1px solid #dce7ec;border-radius:10px;padding:10px 14px;background:#fff;color:#17334b;font-weight:600;cursor:pointer">
            Stop voice
          </button>
          <span id="voice-status" aria-live="polite" style="font-size:12px;color:#718397">Voice uses your browser; no audio is uploaded.</span>
        </div>
        <script>
        (() => {{
          const text = {text_json};
          const status = document.getElementById("voice-status");
          let activeUtterance = null;
          document.getElementById("speak").addEventListener("click", () => {{
            if (!("speechSynthesis" in window)) {{
              status.textContent = "Voice playback is not supported by this browser.";
              return;
            }}
            const speech = window.speechSynthesis;
            speech.cancel();
            let started = false;
            const startSpeech = () => {{
              const voices = speech.getVoices();
              if (!voices.length) return false;
              const utterance = new SpeechSynthesisUtterance(text);
              utterance.rate = 0.95;
              const voice = voices.find(item => item.lang.toLowerCase().startsWith("en"));
              if (voice) utterance.voice = voice;
              utterance.onend = () => {{
                if (activeUtterance !== utterance) return;
                activeUtterance = null;
                status.textContent = "Routine readout complete.";
              }};
              utterance.onerror = event => {{
                if (activeUtterance !== utterance) return;
                activeUtterance = null;
                status.textContent = "Voice playback error: " + event.error;
              }};
              activeUtterance = utterance;
              status.textContent = "Speaking your routine…";
              speech.speak(utterance);
              return true;
            }};
            if (startSpeech()) {{
              started = true;
            }} else {{
              status.textContent = "Waiting for a browser voice…";
              speech.onvoiceschanged = () => {{
                if (!started && startSpeech()) {{
                  started = true;
                  speech.onvoiceschanged = null;
                }}
              }};
              setTimeout(() => {{
                if (!started) {{
                  speech.onvoiceschanged = null;
                  status.textContent = "No browser voice is available; the routine text remains visible below.";
                }}
              }}, 1500);
            }}
          }});
          document.getElementById("stop").addEventListener("click", () => {{
            activeUtterance = null;
            if ("speechSynthesis" in window) window.speechSynthesis.cancel();
            status.textContent = "Voice playback stopped.";
          }});
        }})();
        </script>
        """,
        height=62,
        scrolling=False,
    )


def render_home():
    page_heading("YOUR VEINX WORKSPACE", "Good morning, Alex", "A clearer view of your screening and daily support.")
    st.markdown(
        """
        <div class="hero">
          <div class="hero-eyebrow">WELCOME TO VEINX</div>
          <div class="hero-title">Proactive vein care, thoughtfully connected.</div>
          <div class="hero-copy">
            Explore a concept for preliminary image screening and wearable compression support.
            Review your demo activity or start a new guided screening.
          </div>
          <div class="hero-chip">✦ &nbsp; AI-assisted screening concept &nbsp;·&nbsp; Wearable simulation</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(4, gap="medium")
    saved_scans = _session_scans()
    latest = max(saved_scans, key=lambda scan: scan["timestamp"]) if saved_scans else None
    latest_date = (
        datetime.fromisoformat(latest["timestamp"]).strftime("%b %d")
        if latest
        else "Dec 04"
    )
    metrics = [
        ("Image scans", f"{len(SCAN_HISTORY) + len(saved_scans):02}", "Sample + current-session entries", "◉"),
        ("Latest scan", latest_date, "Saved this session" if latest else "Fictional sample entry", "⌕"),
        ("Band status", "Ready", "Simulation · not connected", "⌁"),
        ("Active support", "00:00", "No session in progress", "◷"),
    ]
    for column, metric in zip(cols, metrics):
        with column:
            metric_card(*metric)

    st.write("")
    left, right = st.columns([1.45, 1], gap="medium")
    with left:
        _section_title("Your activity", "A simple view of recent demo screening activity.")
        st.line_chart(WEEKLY_ACTIVITY, x="Week", y="Scans", color="#0e9b91", height=230)
    with right:
        _section_title("Quick access", "Pick up where you left off.")
        for label, icon, page in [
            ("Start a vein screening", "⌕", "AI vein screening"),
            ("Build my daily routine", "✦", "Daily routine"),
            ("Open compression band", "⌁", "Compression band"),
            ("View patient history", "◷", "Patient history"),
        ]:
            if st.button(f"{icon}  {label}", key=f"quick_{page}", use_container_width=True):
                _navigate(page)
        st.markdown(
            '<div class="notice"><strong>Prototype notice</strong><br>'
            'VeinX is a project demonstration. Screening outputs are illustrative and are not medical diagnoses.</div>',
            unsafe_allow_html=True,
        )


def render_daily_routine():
    page_heading(
        "DAILY WELLNESS",
        "Your daily routine",
        "A flexible day plan with voice readout and simple progress tracking.",
    )
    st.markdown(
        """
        <div class="notice" style="margin-bottom:18px">
          <strong>Demo assistant</strong> · Routine suggestions are generated from your selections using simple
          rules—not a connected AI model. This is general wellness content, not medical advice or treatment.
        </div>
        """,
        unsafe_allow_html=True,
    )

    routine = st.session_state.get("daily_routine")
    today = datetime.now().date().isoformat()
    if not routine or routine["date"] != today:
        version = st.session_state.get("routine_version", 0) + 1
        st.session_state.routine_version = version
        st.session_state.daily_routine = {
            "date": today,
            "tasks": build_routine(time(8, 0), "Mostly seated", 60, "A balanced day"),
            "version": version,
        }
        routine = st.session_state.daily_routine

    with st.form("routine_preferences"):
        st.markdown("#### Personalize your plan")
        pref_cols = st.columns(3)
        with pref_cols[0]:
            start_time = st.time_input("Usual start time", value=time(8, 0))
        with pref_cols[1]:
            work_pattern = st.selectbox(
                "Typical day",
                ["Mostly seated", "A mix of sitting and standing", "Mostly on my feet"],
            )
        with pref_cols[2]:
            reminder_interval = st.selectbox(
                "Break reminder interval",
                [30, 45, 60, 90],
                index=2,
                format_func=lambda minutes: f"Every {minutes} minutes",
                disabled=work_pattern != "Mostly seated",
            )
        focus = st.selectbox(
            "Today's focus",
            ["A balanced day", "Movement breaks", "Mindful check-ins"],
        )
        personal_reminder = st.text_input(
            "Optional personal reminder",
            max_chars=100,
            placeholder="For example: take my water bottle",
        )
        generate = st.form_submit_button("Generate today's routine", type="primary")

    if generate:
        tasks = build_routine(start_time, work_pattern, reminder_interval, focus)
        if personal_reminder.strip():
            tasks.append(
                {
                    "time": "Anytime",
                    "title": "Your personal reminder",
                    "detail": personal_reminder.strip(),
                }
            )
        version = st.session_state.routine_version + 1
        st.session_state.routine_version = version
        st.session_state.daily_routine = {"date": today, "tasks": tasks, "version": version}
        routine = st.session_state.daily_routine

    tasks = routine["tasks"]
    st.write("")
    done_count = sum(
        st.session_state.get(f"routine_done_{routine['version']}_{index}", False)
        for index in range(len(tasks))
    )
    progress_cols = st.columns([1.3, 1])
    with progress_cols[0]:
        st.markdown("#### Today's plan")
        st.caption("Check off items as you go. Your progress stays in this app session.")
    with progress_cols[1]:
        st.progress(done_count / len(tasks), text=f"{done_count} of {len(tasks)} complete")

    routine_lines = []
    for index, task in enumerate(tasks):
        key = f"routine_done_{routine['version']}_{index}"
        with st.container(border=True):
            task_cols = st.columns([.08, .92])
            with task_cols[0]:
                st.checkbox(
                    task["title"],
                    key=key,
                    label_visibility="collapsed",
                )
            with task_cols[1]:
                st.markdown(
                    f'<div class="page-kicker">{escape(task["time"])}</div>'
                    f'<div class="section-heading">{escape(task["title"])}</div>'
                    f'<div class="section-caption">{escape(task["detail"])}</div>',
                    unsafe_allow_html=True,
                )
            routine_lines.append(f"{task['time']}: {task['title']}. {task['detail']}")

    st.markdown("#### Voice assistant")
    voice_text = (
        "Hello. Here is your VeinX routine for today. "
        + " ".join(routine_lines)
        + " These are optional general wellness prompts. Follow your healthcare professional's advice."
    )
    _render_voice_player(voice_text)
    st.caption(
        "Voice playback uses your browser's built-in speech synthesis. The routine and completion status are not saved beyond this app session."
    )


def render_screening():
    page_heading(
        "IMAGE-ASSISTED SCREENING",
        "AI vein screening",
        "Upload a leg image to explore the preliminary screening workflow.",
    )
    left, right = st.columns([1.06, .94], gap="large")
    quality = None
    with left:
        _section_title("1. Add an image", "Choose a clear, well-lit image of the area you want to review.")
        uploaded = st.file_uploader(
            "Upload leg image",
            type=["jpg", "jpeg", "png"],
            help="Images remain in this demo session and are not sent to a medical service.",
        )
        if uploaded:
            try:
                quality = inspect_image(uploaded.getvalue())
            except ValueError as exc:
                st.error(str(exc))
        if uploaded and quality:
            st.image(uploaded, caption="Image preview · uploaded for this demo", use_container_width=True)
        elif not uploaded:
            st.markdown(
                """
                <div class="card" style="text-align:center;padding:36px 20px;margin-top:8px">
                  <div style="font-size:30px;color:#44bcb5">＋</div>
                  <div class="section-heading" style="margin-top:8px">Your image preview will appear here</div>
                  <div class="section-caption" style="margin:5px 0 0">JPG or PNG · For demonstration only</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        area = st.selectbox("Image area", ["Left calf", "Right calf", "Left ankle", "Right ankle", "Other"])
        if uploaded and quality:
            st.markdown(f"**Image capture check:** {quality['summary']}")
            q1, q2, q3 = st.columns(3)
            q1.metric("Resolution", f"{quality['width']} × {quality['height']}")
            q2.metric("Brightness", f"{quality['brightness']} / 255")
            q3.metric("Edge detail", f"{quality['edge_activity']}")
            st.caption("Simple capture heuristics only; these values do not assess vein health.")
            if quality["tips"]:
                for tip in quality["tips"]:
                    st.caption(f"• {tip}")
        analyze = st.button(
            "Run capture check & save demo entry",
            type="primary",
            disabled=uploaded is None or quality is None,
            use_container_width=True,
        )
        if analyze:
            scans = _session_scans()
            scans.append(
                {
                    "timestamp": datetime.now().astimezone().isoformat(timespec="minutes"),
                    "area": area,
                    "file": uploaded.name,
                    "resolution": f"{quality['width']} × {quality['height']}",
                    "capture_check": quality["summary"],
                    "source": "This session",
                }
            )
            st.session_state.last_saved_scan = scans[-1]
            st.success("Capture check complete. A demo entry was added to Patient history.")

    with right:
        _section_title("2. Capture check", "Technical image checks only; no vein detection is performed.")
        latest_scan = st.session_state.get("last_saved_scan")
        if latest_scan:
            image_name = escape(latest_scan["file"])
            st.markdown(
                f"""
                <div class="result-card">
                  <div class="result-tag">Demo entry saved</div>
                  <div class="result-title">Image received</div>
                  <div class="result-copy">
                    <b>{image_name}</b> passed through basic file and image-capture checks.
                    No veins were identified, classified, or assessed.
                  </div>
                  <div class="soft-divider"></div>
                  <div class="result-copy">Your entry is available in Patient history for this app session.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div class="card" style="min-height:210px;display:grid;place-items:center;text-align:center">
                  <div>
                    <div style="font-size:25px;margin-bottom:10px">◉</div>
                    <div class="section-heading">Your demo summary will appear here</div>
                    <div class="section-caption" style="margin-top:7px">Add an image to preview the workflow.</div>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown(
            """
            <div class="notice" style="margin-top:15px">
              <strong>Important medical disclaimer</strong><br>
              Image capture checks are not a preliminary medical assessment. This prototype does not run an AI
              model or provide diagnosis or medical advice. For concerns, consult a qualified healthcare professional.
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_wearable():
    page_heading(
        "WEARABLE SUPPORT",
        "Smart compression band",
        "Explore a simulated control panel for a future wearable support concept.",
    )
    st.markdown(
        """
        <div class="notice" style="margin-bottom:18px">
          <strong>Simulation only</strong> · No physical band is connected. Controls and sensor readings on this page
          are interface demonstrations and do not control a medical device.
        </div>
        """,
        unsafe_allow_html=True,
    )
    top = st.columns([1.2, 1, 1], gap="medium")
    with top[0]:
        st.markdown(
            """
            <div class="card">
              <div class="metric-label">DEVICE CONNECTION · SIMULATED</div>
              <div class="metric-value" style="font-size:21px">● &nbsp; Demo band ready</div>
              <div class="metric-foot">Bluetooth status is not connected to hardware</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top[1]:
        st.metric("Compression level", f"{st.session_state.get('compression_level', 3)} / 5", "Demo setting")
    with top[2]:
        duration = st.session_state.get("session_duration", "20 minutes")
        st.metric("Session duration", duration, "Selectable demo timer")

    st.write("")
    controls, monitor = st.columns([.9, 1.1], gap="large")
    with controls:
        _section_title("Session controls", "Adjust the simulated support experience.")
        level = st.select_slider("Compression level", options=[1, 2, 3, 4, 5], value=st.session_state.get("compression_level", 3))
        st.session_state.compression_level = level
        st.caption("Levels are illustrative UI settings only; they do not represent pressure values.")
        phase = st.radio(
            "Support phase",
            ["Compression", "Relaxation"],
            horizontal=True,
            key="band_phase",
        )
        duration = st.selectbox(
            "Session duration",
            ["10 minutes", "20 minutes", "30 minutes", "45 minutes"],
            index=["10 minutes", "20 minutes", "30 minutes", "45 minutes"].index(
                st.session_state.get("session_duration", "20 minutes")
            ),
        )
        st.session_state.session_duration = duration
        start_col, stop_col = st.columns(2)
        with start_col:
            if st.button("Start demo session", type="primary", use_container_width=True):
                st.session_state.band_session_active = True
        with stop_col:
            if st.button("End session", use_container_width=True):
                st.session_state.band_session_active = False
        session_active = st.session_state.get("band_session_active", False)
        if session_active:
            st.success(f"Demo session active · {phase.lower()} phase · simulated only")
        else:
            st.info(f"Demo session is idle · {phase.lower()} selected · simulated only")
        st.markdown(
            '<div class="info-card"><div class="info-title">Compression & relaxation</div>'
            '<div class="info-copy">This prototype illustrates alternating support phases. No pressure is produced '
            'and no therapy is delivered.</div></div>',
            unsafe_allow_html=True,
        )
    with monitor:
        _section_title("Simulated device monitoring", "Example sensor trend · sample data, not live readings.")
        st.line_chart(
            DEVICE_READINGS,
            x="Elapsed time (min)",
            y="Compression (demo)",
            color="#28a7bb",
            height=235,
        )
        st.caption("Illustrative values only · no sensor connection or pressure measurement.")


def render_history():
    page_heading(
        "PERSONAL RECORD",
        "Patient history",
        "Review sample screening activity and illustrative trends from this prototype.",
    )
    saved_scans = _session_scans()
    symptoms = _symptom_entries()
    scan_col, symptom_col = st.tabs(["Image history", "Symptom journal"])
    with scan_col:
        records = []
        for item in SCAN_HISTORY:
            records.append(
                {
                    "Date": item["date"],
                    "Area": item["area"],
                    "File": "Sample image",
                    "Capture check": "Illustrative sample",
                    "Source": "Fictional sample",
                }
            )
        for item in saved_scans:
            records.append(
                {
                    "Date": item["timestamp"],
                    "Area": item["area"],
                    "File": item["file"],
                    "Capture check": item["capture_check"],
                    "Source": item["source"],
                }
            )
        records.sort(key=lambda row: row["Date"], reverse=True)

        areas = ["All areas"] + sorted({row["Area"] for row in records})
        filter_area = st.selectbox("Filter by image area", areas)
        filtered_records = [
            row for row in records if filter_area == "All areas" or row["Area"] == filter_area
        ]
        total_col, session_col, area_col = st.columns(3)
        total_col.metric("Visible entries", len(filtered_records), "Sample + current session")
        session_col.metric("Saved this session", len(saved_scans), "Session-only, not stored on disk")
        area_col.metric("Areas", len({row["Area"] for row in filtered_records}), "In filtered view")

        st.dataframe(filtered_records, use_container_width=True, hide_index=True)
        if filtered_records:
            csv_buffer = StringIO()
            writer = csv.DictWriter(csv_buffer, fieldnames=filtered_records[0].keys())
            writer.writeheader()
            writer.writerows(filtered_records)
            st.download_button(
                "Download filtered history (CSV)",
                data=csv_buffer.getvalue(),
                file_name="veinx_image_history.csv",
                mime="text/csv",
            )
        st.caption("Sample records are fictional. Current-session entries store image metadata only.")
        st.markdown(
            '<div class="notice"><strong>Not a medical record</strong><br>'
            'VeinX does not save images or provide clinical assessments. For a diagnosis, speak with a qualified clinician.</div>',
            unsafe_allow_html=True,
        )

    with symptom_col:
        st.markdown(
            '<div class="section-caption">Track how you feel over time. Entries stay in this browser session only '
            'and are not a diagnosis or treatment recommendation.</div>',
            unsafe_allow_html=True,
        )
        with st.form("symptom_journal_form"):
            entry_date = st.date_input("Entry date", value=datetime.now().date())
            discomfort = st.slider("Discomfort", 0, 10, 0, help="0 = none, 10 = highest reported.")
            heaviness = st.slider("Leg heaviness", 0, 10, 0, help="0 = none, 10 = highest reported.")
            swelling = st.slider("Swelling noticed", 0, 10, 0, help="0 = none, 10 = highest reported.")
            submitted = st.form_submit_button("Save symptom check-in", type="primary")
        if submitted:
            symptoms.append(
                {
                    "date": entry_date.isoformat(),
                    "discomfort": discomfort,
                    "heaviness": heaviness,
                    "swelling": swelling,
                }
            )
            symptoms.sort(key=lambda item: item["date"])
            st.success("Check-in saved for this app session.")

        if symptoms:
            st.markdown("#### Your check-in trend")
            daily_totals = defaultdict(lambda: {"count": 0, "discomfort": 0, "heaviness": 0, "swelling": 0})
            for entry in symptoms:
                daily = daily_totals[entry["date"]]
                daily["count"] += 1
                for measure in ("discomfort", "heaviness", "swelling"):
                    daily[measure] += entry[measure]
            trend = [
                {
                    "date": date,
                    **{
                        measure: round(totals[measure] / totals["count"], 1)
                        for measure in ("discomfort", "heaviness", "swelling")
                    },
                }
                for date, totals in sorted(daily_totals.items())
            ]
            if len(trend) > 1:
                st.line_chart(trend, x="date", y=["discomfort", "heaviness", "swelling"], height=260)
            else:
                st.info("Add a check-in on another date to build a trend chart.")
            st.dataframe(
                list(reversed(symptoms)),
                use_container_width=True,
                hide_index=True,
                column_config={
                    "date": "Date",
                    "discomfort": "Discomfort / 10",
                    "heaviness": "Heaviness / 10",
                    "swelling": "Swelling noticed / 10",
                },
            )
            csv_buffer = StringIO()
            writer = csv.DictWriter(csv_buffer, fieldnames=symptoms[0].keys())
            writer.writeheader()
            writer.writerows(symptoms)
            st.download_button(
                "Download symptom check-ins (CSV)",
                data=csv_buffer.getvalue(),
                file_name="veinx_symptom_checkins.csv",
                mime="text/csv",
            )
        else:
            st.info("Your saved symptom check-ins will appear here.")
        st.markdown(
            '<div class="notice"><strong>When to seek care</strong><br>'
            'A symptom log cannot identify the cause of symptoms. Contact a healthcare professional for advice; '
            'seek urgent care for sudden severe pain, significant swelling, or other alarming symptoms.</div>',
            unsafe_allow_html=True,
        )


def render_about():
    page_heading(
        "THE PROJECT",
        "About VeinX",
        "A student project exploring accessible screening concepts and connected support.",
    )
    st.markdown(
        """
        <div class="hero">
          <div class="hero-eyebrow">OUR MISSION</div>
          <div class="hero-title">Make early awareness and ongoing support easier to explore.</div>
          <div class="hero-copy">VeinX brings together a preliminary image-screening concept and a simulated
          wearable compression experience in one approachable interface.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    cards = st.columns(2, gap="medium")
    with cards[0]:
        st.markdown(
            '<div class="info-card"><div class="info-icon">◉</div><div class="info-title">The challenge</div>'
            '<div class="info-copy">Varicose veins are enlarged, twisted veins that can develop when blood flow is '
            'impaired. Initial assessment may depend on visual observation and clinical evaluation, while consistent '
            'support can be difficult to manage. A lack of accessible preliminary screening may delay seeking care. '
            'Only a healthcare professional can diagnose the condition.</div></div>',
            unsafe_allow_html=True,
        )
    with cards[1]:
        st.markdown(
            '<div class="info-card"><div class="info-icon">✦</div><div class="info-title">The proposed concept</div>'
            '<div class="info-copy">VeinX presents an AI-assisted image-analysis workflow for preliminary visual '
            'screening alongside a smart wearable compression-band concept. The band controls shown in this project '
            'are simulated; there is no connected or therapeutic hardware.</div></div>',
            unsafe_allow_html=True,
        )
    st.write("")
    _section_title("Project objectives", "Designed to communicate the concept clearly and responsibly.")
    objectives = st.columns(3, gap="medium")
    objective_data = [
        ("01", "Accessible awareness", "Present a simple guided image upload and preliminary screening experience."),
        ("02", "Consistent support concept", "Demonstrate session controls and status monitoring for a future wearable."),
        ("03", "Responsible communication", "Keep sample data, simulation states, and clinical limitations visible."),
    ]
    for col, (number, title, copy) in zip(objectives, objective_data):
        with col:
            st.markdown(
                f'<div class="info-card"><div class="page-kicker">{number}</div>'
                f'<div class="info-title">{title}</div><div class="info-copy">{copy}</div></div>',
                unsafe_allow_html=True,
            )
    st.write("")
    _section_title("Technology used", "A lightweight, modular foundation for the presentation mockup.")
    st.markdown(
        """
        <div class="card">
          <div class="info-copy"><b style="color:#17334b">Streamlit</b> for the interactive dashboard ·
          <b style="color:#17334b">Python</b> for application logic · sample records and visualizations for demonstration.
          No trained AI model, clinical validation, real patient data, or connected wearable hardware is included.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
