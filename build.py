"""Generate index.html. Every text is a (German, English) pair."""
from pathlib import Path

def t(de, en, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}><span lang="de">{de}</span><span lang="en">{en}</span></{tag}>'

def project(title, body, tags, img=None, alt=""):
    pic = f'<img src="img/{img}" alt="{alt}" loading="lazy">' if img else ""
    li = "".join(f"<li>{x}</li>" for x in tags)
    return f'<article>{pic}{t(*title, tag="h3")}{t(*body, tag="p")}<ul class="tags">{li}</ul></article>'

projects = "".join([
    project(("Masterarbeit: Reinforcement Learning für die Robotik", "Master's thesis: reinforcement learning for robotics"),
            ("Robotisches Greifen in der Simulation mit Isaac Lab. Details sind vertraulich.",
             "Robotic grasping in simulation with Isaac Lab. Details are confidential."),
            ["Isaac Lab", "Reinforcement Learning", "Python"]),
    project(("Virtuelle Inbetriebnahme einer Roboterzelle", "Virtual commissioning of a robot cell"),
            ("Eine Software-SPS (OpenPLC) steuert über Modbus TCP ein simuliertes Förderband mit UR5e. Mit Fehlerdiagnose, OPC-UA-Web-HMI und PID-Drehzahlregelung.",
             "A software PLC (OpenPLC) controls a simulated conveyor with a UR5e over Modbus TCP. Includes fault diagnostics, an OPC UA web HMI and PID speed control."),
            ["PLC", "ROS 2", "MuJoCo", "OPC UA", "Modbus"], "demo.gif", "Robot cell simulation"),
    project(("Feature-Erkennung in CAD-Bauteilen", "Feature recognition in CAD parts"),
            ("Studienarbeit am IFW: regelbasierte Erkennung in Siemens NX (NX Open, C#) im Vergleich mit Entscheidungsbäumen in Python.",
             "Student research project at IFW: rule-based recognition in Siemens NX (NX Open, C#) compared with decision trees in Python."),
            ["Siemens NX", "C#", "scikit-learn"]),
])

jobs = [
    ("2026", ("Studentische Hilfskraft, IFW, Leibniz Universität Hannover: Graph Neural Networks für CAD-Feature-Erkennung",
              "Student assistant, IFW, Leibniz University Hannover: graph neural networks for CAD feature recognition")),
    ("2025–2026", ("Praktikum, Continental: ROS-2-Steuerung einer Drohne und synthetische Daten zur Objekterkennung",
                   "Internship, Continental: ROS 2 drone control and synthetic data for object detection")),
    ("2024–2025", ("Studentische Hilfskraft, ITA: CNN- und CNN-LSTM-Bildverarbeitung",
                   "Student assistant, ITA: CNN and CNN-LSTM image processing")),
]
timeline = "".join(f"<li><b>{y}</b>{t(*d)}</li>" for y, d in jobs)

page = f"""<!doctype html>
<html data-lang="de" lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Franco Reque Ucancial – Robotics &amp; Simulation</title>
<style>
:root{{--bg:#f7f7f5;--fg:#1d2126;--mut:#5d656e;--card:#fff;--line:#dcdcd7;--acc:#2f5d7c}}
@media(prefers-color-scheme:dark){{:root{{--bg:#15171a;--fg:#e8e8e6;--mut:#a0a7ae;--card:#1d2024;--line:#30353b;--acc:#8ab6d4}}}}
html[data-lang=de] [lang=en],html[data-lang=en] [lang=de]{{display:none}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,sans-serif}}
main{{max-width:760px;margin:auto;padding:24px 20px 60px}}
h1{{font-size:2rem;line-height:1.2;margin:32px 0 4px}}
h2{{margin-top:48px;border-bottom:1px solid var(--line);padding-bottom:6px;font-size:1.2rem}}
a{{color:var(--acc)}} .mut{{color:var(--mut)}}
button{{float:right;background:none;border:1px solid var(--line);color:var(--fg);border-radius:6px;padding:4px 12px;cursor:pointer}}
article{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:4px 20px 12px;margin:16px 0;overflow:hidden}}
article img{{display:block;width:calc(100% + 40px);margin:-4px -20px 0}}
.tags,.time{{list-style:none;padding:0}}
.tags{{display:flex;flex-wrap:wrap;gap:6px}}
.tags li{{border:1px solid var(--line);border-radius:20px;padding:0 10px;font-size:.85rem;color:var(--mut)}}
.time li{{display:grid;grid-template-columns:100px 1fr;gap:12px;margin:10px 0}}
</style>
</head>
<body>
<main>
<button onclick="const h=document.documentElement;h.lang=h.dataset.lang=h.dataset.lang=='de'?'en':'de'">DE / EN</button>
<h1>Franco Reque Ucancial</h1>
{t("Robotik, Simulation und Reinforcement Learning · Hannover", "Robotics, simulation and reinforcement learning · Hannover", "p", "mut")}
{t("Ich studiere Maschinenbau (M.Sc.) an der Leibniz Universität Hannover und arbeite an Robotern, die in der Simulation lernen. Ich suche eine Stelle in Robotik oder Simulation.", "I am an M.Sc. mechanical engineering student at Leibniz University Hannover, working on robots that learn in simulation. I am looking for a position in robotics or simulation.", "p")}
{t("Projekte", "Projects", "h2")}
{projects}
{t("Erfahrung", "Experience", "h2")}
<ul class="time">{timeline}</ul>
{t("Interessen", "Interests", "h2")}
{t("3D-Druck und kleine Robotik-Bausätze: drucken, montieren, in Betrieb nehmen.", "3D printing and small robotics kits: printing, assembling, getting them running.", "p")}
{t("Sprachen: Spanisch (Muttersprache), Deutsch (C1), Englisch (C1).", "Languages: Spanish (native), German (C1), English (C1).", "p")}
{t("Kontakt", "Contact", "h2")}
<p><a href="mailto:francoreuc@gmail.com">francoreuc@gmail.com</a> · <a href="https://github.com/FrancoReUc">GitHub</a> · <a href="https://linkedin.com/in/franco-reque-ucancial-85332816b">LinkedIn</a></p>
</main>
</body>
</html>
"""
Path(__file__).with_name("index.html").write_text(page, encoding="utf-8")
