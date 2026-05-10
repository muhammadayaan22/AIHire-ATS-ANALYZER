import gradio as gr
from resume_analyzer import extract_text_from_pdf, analyze_resume
 
 
# ══════════════════════════════════════════════════════════════════════════════
#  CSS
# ══════════════════════════════════════════════════════════════════════════════
CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;900&family=Rajdhani:wght@400;500;600;700&family=Share+Tech+Mono&display=swap');
 
/* ── Tokens ─────────────────────────────────────────────────────────────── */
:root {
  --bg:            #f0f5f4;
  --surface:       #ffffff;
  --surface-2:     #e8f0ee;
  --surface-3:     #f6faf9;
  --ink:           #0a1a16;
  --ink-2:         #2d4a42;
  --ink-3:         #5a7a70;
  --ink-4:         #94b0a8;
  --em:            #00b894;   /* emerald primary  */
  --em-dark:       #007a60;   /* emerald dark     */
  --em-xdark:      #004d3c;   /* emerald xdark    */
  --teal:          #0097a7;   /* teal accent      */
  --teal-lt:       #e0f4f7;
  --em-lt:         #d4f5ed;
  --em-glow:       rgba(0,184,148,0.18);
  --warn:          #f59e0b;
  --warn-lt:       #fef3c7;
  --danger:        #ef4444;
  --border:        #d0e0dc;
  --border-2:      #b0cdc6;
  --r:             12px;
  --r-lg:          20px;
  --r-xl:          28px;
  --sh:            0 2px 8px rgba(0,80,60,0.07);
  --sh-md:         0 6px 24px rgba(0,80,60,0.10);
  --sh-lg:         0 16px 48px rgba(0,80,60,0.14);
}
 
/* ── Reset ───────────────────────────────────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
 
body, .gradio-container {
  background: var(--bg) !important;
  font-family: 'Rajdhani', sans-serif !important;
  color: var(--ink) !important;
  min-height: 100vh;
}
 
.gradio-container {
  max-width: 1160px !important;
  margin: 0 auto !important;
  padding: 0 32px 100px !important;
}
 
/* subtle grid texture */
.gradio-container::after {
  content: '';
  position: fixed;
  inset: 0;
  background-image:
    linear-gradient(rgba(0,184,148,0.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(0,184,148,0.04) 1px, transparent 1px);
  background-size: 40px 40px;
  pointer-events: none;
  z-index: 0;
}
 
/* ── Header ──────────────────────────────────────────────────────────────── */
.aih-header {
  padding: 60px 0 40px;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 24px;
  border-bottom: 1.5px solid var(--border);
  margin-bottom: 48px;
  animation: rise 0.65s cubic-bezier(.22,1,.36,1) both;
}
 
.aih-logo {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
 
.aih-logo .wordmark {
  font-family: 'Orbitron', monospace;
  font-size: clamp(40px, 5.5vw, 72px);
  font-weight: 900;
  letter-spacing: -0.02em;
  line-height: 1;
  color: var(--ink);
}
 
.aih-logo .wordmark span {
  color: var(--em);
}
 
.aih-logo .eyebrow {
  font-family: 'Share Tech Mono', monospace;
  font-size: 11px;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--ink-3);
  display: flex;
  align-items: center;
  gap: 10px;
}
 
.aih-logo .eyebrow::before {
  content: '';
  width: 28px; height: 1.5px;
  background: var(--em);
  display: inline-block;
}
 
.aih-header-right {
  text-align: right;
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 10px;
}
 
.live-badge {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  background: var(--em-lt);
  border: 1px solid rgba(0,184,148,0.35);
  border-radius: 6px;
  padding: 5px 13px;
  font-family: 'Share Tech Mono', monospace;
  font-size: 10px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--em-dark);
}
 
.live-badge::before {
  content: '';
  width: 7px; height: 7px;
  border-radius: 50%;
  background: var(--em);
  box-shadow: 0 0 6px var(--em);
  animation: blink 2s ease-in-out infinite;
}
 
.aih-desc {
  font-family: 'Rajdhani', sans-serif;
  font-size: 14px;
  font-weight: 500;
  color: var(--ink-3);
  max-width: 240px;
  line-height: 1.55;
}
 
/* ── Stat strip ──────────────────────────────────────────────────────────── */
.stat-strip {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
  margin-bottom: 40px;
  animation: rise 0.65s cubic-bezier(.22,1,.36,1) 0.08s both;
}
 
.stat-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--r-lg);
  padding: 22px 20px 18px;
  position: relative;
  overflow: hidden;
  transition: box-shadow 0.25s, transform 0.25s, border-color 0.25s;
  cursor: default;
}
 
.stat-card::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 2.5px;
  background: linear-gradient(90deg, var(--em), var(--teal));
  transform: scaleX(0);
  transform-origin: left;
  transition: transform 0.35s cubic-bezier(.22,1,.36,1);
}
 
.stat-card:hover::before { transform: scaleX(1); }
.stat-card:hover { box-shadow: var(--sh-md); transform: translateY(-3px); border-color: var(--border-2); }
 
.stat-icon {
  font-size: 22px;
  margin-bottom: 10px;
}
 
.stat-title {
  font-family: 'Share Tech Mono', monospace;
  font-size: 10px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--em-dark);
  margin-bottom: 5px;
}
 
.stat-desc {
  font-family: 'Rajdhani', sans-serif;
  font-size: 14px;
  font-weight: 500;
  color: var(--ink-3);
  line-height: 1.45;
}
 
/* ── Section label ───────────────────────────────────────────────────────── */
.s-label {
  display: flex;
  align-items: center;
  gap: 10px;
  font-family: 'Share Tech Mono', monospace;
  font-size: 10px;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--ink-3);
  margin-bottom: 12px;
}
 
.s-label .num {
  width: 22px; height: 22px;
  border-radius: 6px;
  background: var(--em-lt);
  border: 1px solid rgba(0,184,148,0.3);
  color: var(--em-dark);
  font-size: 9px;
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
 
/* ── Panels ──────────────────────────────────────────────────────────────── */
.panel {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--r-xl);
  padding: 28px;
  box-shadow: var(--sh);
  transition: box-shadow 0.3s, border-color 0.3s;
  animation: rise 0.65s cubic-bezier(.22,1,.36,1) 0.15s both;
}
 
.panel:hover { box-shadow: var(--sh-md); }
 
.panel-divider {
  width: 100%;
  height: 1px;
  background: var(--border);
  margin: 22px 0;
}
 
/* ── Gradio inputs ───────────────────────────────────────────────────────── */
.gradio-container textarea,
.gradio-container .gr-textbox textarea {
  background: var(--surface-3) !important;
  border: 1.5px solid var(--border) !important;
  border-radius: var(--r) !important;
  color: var(--ink) !important;
  font-family: 'Rajdhani', sans-serif !important;
  font-size: 15px !important;
  font-weight: 500 !important;
  line-height: 1.7 !important;
  padding: 14px 16px !important;
  transition: border-color 0.2s, box-shadow 0.2s, background 0.2s !important;
}
 
.gradio-container textarea:focus,
.gradio-container .gr-textbox textarea:focus {
  border-color: var(--em) !important;
  box-shadow: 0 0 0 3px var(--em-glow) !important;
  outline: none !important;
  background: var(--surface) !important;
}
 
.gradio-container label,
.gradio-container .gr-block > label {
  font-family: 'Share Tech Mono', monospace !important;
  font-size: 10px !important;
  letter-spacing: 0.18em !important;
  text-transform: uppercase !important;
  color: var(--ink-3) !important;
  margin-bottom: 8px !important;
}
 
/* ── File drop ───────────────────────────────────────────────────────────── */
.gradio-container .gr-file,
.gradio-container [data-testid="upload-drop-area"],
.gradio-container .upload-container {
  background: var(--surface-3) !important;
  border: 2px dashed var(--border-2) !important;
  border-radius: var(--r-lg) !important;
  transition: border-color 0.25s, background 0.25s !important;
  min-height: 130px !important;
}
 
.gradio-container [data-testid="upload-drop-area"]:hover,
.gradio-container .gr-file:hover {
  border-color: var(--em) !important;
  background: var(--em-lt) !important;
}
 
/* ── Buttons ─────────────────────────────────────────────────────────────── */
.gradio-container button.primary,
.gradio-container .gr-button-primary {
  background: linear-gradient(135deg, var(--em) 0%, var(--teal) 100%) !important;
  border: none !important;
  border-radius: var(--r) !important;
  color: #fff !important;
  font-family: 'Orbitron', monospace !important;
  font-size: 13px !important;
  font-weight: 700 !important;
  letter-spacing: 0.06em !important;
  padding: 16px 28px !important;
  width: 100% !important;
  cursor: pointer !important;
  box-shadow: 0 4px 18px rgba(0,184,148,0.3) !important;
  transition: opacity 0.2s, transform 0.15s, box-shadow 0.2s !important;
}
 
.gradio-container button.primary:hover {
  opacity: 0.93 !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 28px rgba(0,184,148,0.4) !important;
}
 
.gradio-container button.primary:active { transform: translateY(0) !important; }
 
.gradio-container button.secondary,
.gradio-container .gr-button-secondary {
  background: transparent !important;
  border: 1.5px solid var(--border-2) !important;
  border-radius: var(--r) !important;
  color: var(--ink-3) !important;
  font-family: 'Share Tech Mono', monospace !important;
  font-size: 11px !important;
  letter-spacing: 0.1em !important;
  padding: 14px 20px !important;
  width: 100% !important;
  transition: border-color 0.2s, color 0.2s, background 0.2s !important;
}
 
.gradio-container button.secondary:hover {
  border-color: var(--em) !important;
  color: var(--em-dark) !important;
  background: var(--em-lt) !important;
}
 
/* ── Tabs ────────────────────────────────────────────────────────────────── */
.gradio-container .tab-nav button {
  font-family: 'Orbitron', monospace !important;
  font-size: 11px !important;
  font-weight: 700 !important;
  letter-spacing: 0.1em !important;
  text-transform: uppercase !important;
  color: var(--ink-3) !important;
  border: none !important;
  background: transparent !important;
  padding: 12px 20px !important;
  border-radius: var(--r) var(--r) 0 0 !important;
  transition: color 0.2s, background 0.2s !important;
}
 
.gradio-container .tab-nav button.selected {
  color: var(--em-dark) !important;
  background: var(--em-lt) !important;
  border-bottom: 2px solid var(--em) !important;
}
 
.gradio-container .tab-nav button:hover:not(.selected) {
  color: var(--ink) !important;
  background: var(--surface-2) !important;
}
 
/* ── Score badge ─────────────────────────────────────────────────────────── */
.score-excellent { color: #059669; }
.score-good      { color: #0891b2; }
.score-partial   { color: #d97706; }
.score-low       { color: #dc2626; }
 
/* ── Output textbox ──────────────────────────────────────────────────────── */
.gradio-container .gr-textbox.output textarea {
  background: var(--surface-3) !important;
  border: 1.5px solid var(--border) !important;
  border-radius: var(--r-lg) !important;
  color: var(--ink-2) !important;
  font-family: 'Share Tech Mono', monospace !important;
  font-size: 12.5px !important;
  line-height: 1.85 !important;
  min-height: 300px !important;
  padding: 20px !important;
}
 
/* ── Rewrite output ──────────────────────────────────────────────────────── */
.rewrite-out textarea {
  background: #f0fdf9 !important;
  border: 1.5px solid rgba(0,184,148,0.3) !important;
  border-radius: var(--r-lg) !important;
  color: var(--ink-2) !important;
  font-family: 'Rajdhani', sans-serif !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  line-height: 1.75 !important;
  min-height: 340px !important;
  padding: 20px !important;
}
 
/* ── Threshold notice ────────────────────────────────────────────────────── */
.threshold-note {
  display: flex;
  align-items: center;
  gap: 10px;
  background: var(--warn-lt);
  border: 1px solid rgba(245,158,11,0.35);
  border-radius: var(--r);
  padding: 12px 16px;
  font-family: 'Share Tech Mono', monospace;
  font-size: 11px;
  letter-spacing: 0.06em;
  color: #92400e;
  margin-top: 16px;
}
 
/* ── Footer ──────────────────────────────────────────────────────────────── */
.aih-footer {
  margin-top: 64px;
  padding-top: 28px;
  border-top: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
}
 
.footer-brand {
  font-family: 'Orbitron', monospace;
  font-size: 16px;
  font-weight: 900;
  color: var(--ink);
  letter-spacing: -0.01em;
}
 
.footer-brand span { color: var(--em); }
 
.footer-info {
  font-family: 'Share Tech Mono', monospace;
  font-size: 10px;
  letter-spacing: 0.12em;
  color: var(--ink-4);
  text-transform: uppercase;
}
 
/* ── Scrollbar ───────────────────────────────────────────────────────────── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: var(--surface-2); }
::-webkit-scrollbar-thumb { background: var(--border-2); border-radius: 100px; }
::-webkit-scrollbar-thumb:hover { background: var(--em-dark); }
 
/* ── Animations ──────────────────────────────────────────────────────────── */
@keyframes rise {
  from { opacity: 0; transform: translateY(20px); }
  to   { opacity: 1; transform: translateY(0); }
}
 
@keyframes blink {
  0%, 100% { opacity: 1; }
  50%       { opacity: 0.3; }
}
"""
 
# ══════════════════════════════════════════════════════════════════════════════
#  HTML
# ══════════════════════════════════════════════════════════════════════════════
HEADER_HTML = """
<div class="aih-header">
  <div class="aih-logo">
    <div class="wordmark">AI<span>HIRE</span></div>
    <div class="eyebrow">Resume Intelligence · ATS Engine</div>
  </div>
  <div class="aih-header-right">
    <div class="live-badge">System Online · v3.0 Elite</div>
    <p class="aih-desc">Precision ATS scoring &amp; AI-powered resume rewriting.</p>
  </div>
</div>
"""
 
STATS_HTML = """
<div class="stat-strip">
  <div class="stat-card">
    <div class="stat-icon">⚡</div>
    <div class="stat-title">Keyword Analysis</div>
    <div class="stat-desc">Deep scan against job description terms and required skills.</div>
  </div>
  <div class="stat-card">
    <div class="stat-icon">🎯</div>
    <div class="stat-title">ATS Score</div>
    <div class="stat-desc">Instant percentage match score with tier classification.</div>
  </div>
  <div class="stat-card">
    <div class="stat-icon">✦</div>
    <div class="stat-title">AI Rewrite</div>
    <div class="stat-desc">Auto-rewrites your resume to pass ATS when score is low.</div>
  </div>
</div>
"""
 
RESUME_LABEL   = '<div class="s-label"><span class="num">01</span>Upload Resume · PDF</div>'
JD_LABEL       = '<div class="s-label" style="margin-top:22px;"><span class="num">02</span>Job Description</div>'
SCORE_LABEL    = '<div class="s-label"><span class="num">03</span>ATS Score Report</div>'
REWRITE_LABEL  = '<div class="s-label"><span class="num">04</span>AI-Rewritten Resume</div>'
 
FOOTER_HTML = """
<div class="aih-footer">
  <div class="footer-brand">AI<span>HIRE</span></div>
  <div class="footer-info">Analysis is private · Powered by AI · All rights reserved</div>
</div>
"""
 
THRESHOLD_HTML = """
<div class="threshold-note">
  ⚠ &nbsp; Score below 70%? Hit <strong>Rewrite Resume</strong> — AI will rebuild it to pass ATS filters.
</div>
"""
 
 
# ══════════════════════════════════════════════════════════════════════════════
#  Logic
# ══════════════════════════════════════════════════════════════════════════════
def process_resume(pdf_file, job_description):
    if pdf_file is None:
        return "⚠  Please upload a resume PDF.", gr.update(visible=False)
    if not job_description or not job_description.strip():
        return "⚠  Please paste a job description.", gr.update(visible=False)
 
    resume_text = extract_text_from_pdf(pdf_file)
    ats_score   = analyze_resume(resume_text, job_description)
 
    if ats_score >= 80:
        tier, icon = "EXCELLENT MATCH", "◆"
        verdict = "Strong alignment — your resume should pass most ATS filters for this role."
    elif ats_score >= 70:
        tier, icon = "GOOD MATCH", "◇"
        verdict = "Good fit. Tighten keyword density in your summary to push above 80%."
    elif ats_score >= 50:
        tier, icon = "PARTIAL MATCH", "△"
        verdict = "Moderate gap. Consider using the AI Rewrite feature to optimise this resume."
    else:
        tier, icon = "LOW MATCH — REWRITE RECOMMENDED", "✕"
        verdict = "Significant gap detected. Use the AI Rewrite feature below to fix this automatically."
 
    filled = "█" * int(ats_score / 5)
    empty  = "░" * (20 - int(ats_score / 5))
 
    report = f"""  AIHIRE · ATS INTELLIGENCE REPORT
  ═══════════════════════════════════════════════════════
 
  {icon}  MATCH TIER     {tier}
  ◈  ATS SCORE       {ats_score} / 100
 
  SCORE METER
  [ {filled}{empty} ]  {ats_score}%
 
  ───────────────────────────────────────────────────────
 
  VERDICT
  {verdict}
 
  ───────────────────────────────────────────────────────
 
  RESUME PREVIEW  (first 1800 chars)
 
{resume_text[:1800]}{"…" if len(resume_text) > 1800 else ""}
 
  ───────────────────────────────────────────────────────
  AIHIRE ENGINE · SCAN COMPLETE · {ats_score}% MATCH
"""
    show_rewrite = ats_score < 70
    return report, gr.update(visible=show_rewrite)
 
 
def rewrite_resume(pdf_file, job_description):
    if pdf_file is None:
        return "⚠  Please upload your resume first."
    if not job_description or not job_description.strip():
        return "⚠  Please paste a job description first."
 
    resume_text    = extract_text_from_pdf(pdf_file)
    rewritten_text = (resume_text, job_description)
    return rewritten_text
 
 
# ══════════════════════════════════════════════════════════════════════════════
#  UI
# ══════════════════════════════════════════════════════════════════════════════
with gr.Blocks(css=CUSTOM_CSS, theme=gr.themes.Base()) as demo:
 
    gr.HTML(HEADER_HTML)
    gr.HTML(STATS_HTML)
 
    with gr.Row(equal_height=False):
 
        # ── LEFT: inputs ─────────────────────────────────────────────────
        with gr.Column(scale=5):
            gr.HTML('<div class="panel">')
            gr.HTML(RESUME_LABEL)
            resume_file = gr.File(label="", file_types=[".pdf"], height=130)
            gr.HTML('<div class="panel-divider"></div>')
            gr.HTML(JD_LABEL)
            job_desc = gr.Textbox(
                label="",
                lines=10,
                placeholder="Paste the full job description here…",
            )
            gr.HTML('</div>')
 
            gr.HTML(THRESHOLD_HTML)
 
            with gr.Row():
                clear_btn  = gr.ClearButton(
                    components=[resume_file, job_desc],
                    value="↺  CLEAR",
                    variant="secondary",
                )
                submit_btn = gr.Button("⚡ ANALYZE RESUME", variant="primary")
 
        # ── RIGHT: outputs ───────────────────────────────────────────────
        with gr.Column(scale=6):
 
            with gr.Tabs():
 
                # Tab 1 — ATS Report
                with gr.Tab("ATS REPORT"):
                    gr.HTML('<div style="height:14px"></div>')
                    gr.HTML(SCORE_LABEL)
                    score_out = gr.Textbox(
                        label="",
                        lines=22,
                        interactive=False,
                        placeholder="Your ATS report will appear here after analysis…",
                    )
 
                # Tab 2 — AI Rewrite
                with gr.Tab("AI REWRITE"):
                    gr.HTML('<div style="height:14px"></div>')
                    gr.HTML(REWRITE_LABEL)
 
                    rewrite_btn = gr.Button(
                        "✦ REWRITE RESUME FOR ATS",
                        variant="primary",
                        visible=True,
                    )
 
                    rewrite_out = gr.Textbox(
                        label="",
                        lines=22,
                        interactive=False,
                        placeholder="Your AI-optimised resume will appear here…",
                        elem_classes=["rewrite-out"],
                    )
 
    gr.HTML(FOOTER_HTML)
 
    # ── Wire ────────────────────────────────────────────────────────────
    submit_btn.click(
        fn=process_resume,
        inputs=[resume_file, job_desc],
        outputs=[score_out, rewrite_btn],
    )
 
    rewrite_btn.click(
        fn=rewrite_resume,
        inputs=[resume_file, job_desc],
        outputs=rewrite_out,
    )
 
if __name__ == "__main__":
    demo.launch()
 
