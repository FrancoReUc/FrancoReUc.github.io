"""Generate index.html. Every text is a (German, English) pair."""
from pathlib import Path

def t(de, en, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}><span lang="de">{de}</span><span lang="en">{en}</span></{tag}>'

def project(title, body, tags, imgs=(), repo=None, featured=False, demo=None, path=""):
    pics = "".join(f'<img src="img/{i}" alt="{title[1]}" loading="lazy">' for i in imgs)
    li = "".join(f"<li>{x}</li>" for x in tags)
    link = f'<p><a href="https://github.com/FrancoReUc/{repo}{path}">Code auf GitHub / on GitHub</a></p>' if repo else ""
    if demo:
        link = f'<p><a href="{demo}">{t("Interaktive Simulation im Browser", "Interactive simulation in the browser")}</a></p>' + link
    cls = ' class="featured"' if featured else ""
    return f'<article{cls}>{pics}{t(*title, tag="h3")}{t(*body, tag="p")}<ul class="tags">{li}</ul>{link}</article>'

projects = "".join([
    project(("Schwerpunkt: Humanoider Roboter holt eine Kiste aus dem Regal", "Featured project: a humanoid robot takes a crate from a shelf"),
            ("Ein Unitree G1 geht zum Regal, greift eine lose Kiste mit den Fingern, trägt sie rund 13 m im Zickzack zwischen Hindernissen und stellt sie auf einem Tisch ab. Eine Tiefenkamera im Kopf findet die Kiste, NVIDIA SONIC übernimmt das Gehen. In 85 von 96 zufälligen Situationen mit 1 bis 6 kg steht die Kiste am Ende auf dem Tisch. Nur in der Simulation; die Animation zeigt einen erfolgreichen Lauf mit 6 kg.",
             "A Unitree G1 walks to a shelf, grasps a loose crate with its fingers, carries it about 13 m in a zigzag between obstacles and puts it down on a table. A depth camera in the head finds the crate, NVIDIA SONIC does the walking. In 85 of 96 random situations with 1 to 6 kg the crate ends up standing on the table. Simulation only; the clip shows one successful run with 6 kg."),
            ["MuJoCo", "Isaac Lab", "PPO", "Inverse kinematics", "Depth camera", "Unitree G1"], ("shelf_chain.gif",), "humanoid-tote-carry-ros2", featured=True, path="/tree/main/shelf_chain"),
    project(("Humanoider Roboter trägt eine Kiste durch das Lager", "A humanoid robot carrying a tote through a warehouse"),
            ("Unitree G1 im simulierten Lager: NVIDIA SONIC übernimmt das Gehen, LiDAR und Kamera die Navigation. Ein mit PPO trainiertes Korrekturnetz hilft beim Tragen: Mit 7 kg erreicht der Roboter in 4 von 6 Läufen das Ziel, ohne Korrektur in keinem. Nur in der Simulation.",
             "Unitree G1 in a simulated warehouse: NVIDIA SONIC does the walking, LiDAR and camera the navigation. A correction network trained with PPO helps with the load: at 7 kg the robot reaches the goal in 4 of 6 runs, and in none without it. Simulation only."),
            ["Isaac Lab", "MuJoCo", "PPO", "ROS 2", "Unitree G1"], ("humanoid.gif", "humanoid_load.gif"), "humanoid-tote-carry-ros2"),
    project(("Flottenmanager für Lagerroboter (VDA 5050)", "Fleet manager for warehouse robots (VDA 5050)"),
            ("Ein Leitsystem für simulierte Transportroboter: Aufträge, Routen, Knotenreservierung und Ausfälle, mit Nachrichten nach VDA 5050 über MQTT. In der Simulation fährt auch ein Unitree G1 mit, der mit NVIDIA SONIC geht. Eine SPS-Zelle fordert über OPC UA Transporte an. In der Browser-Simulation lassen sich Sperrungen und Ausfälle auslösen.",
             "A master control for simulated transport robots: orders, routes, node reservation and failures, with VDA 5050 messages over MQTT. In simulation a Unitree G1, walking with NVIDIA SONIC, joins the same fleet. A PLC cell requests transports over OPC UA. The browser simulation lets you trigger closures and failures."),
            ["VDA 5050", "MQTT", "OPC UA", "Python", "MuJoCo"], ("fleet.gif", "cell.gif"), "warehouse-fleet-manager", demo="fleet/"),
    project(("Masterarbeit: Reinforcement Learning für die Robotik", "Master's thesis: reinforcement learning for robotics"),
            ("Robotisches Greifen in der Simulation mit Isaac Lab. Details sind vertraulich.",
             "Robotic grasping in simulation with Isaac Lab. Details are confidential."),
            ["Isaac Lab", "Reinforcement Learning", "Python"]),
    project(("Virtuelle Inbetriebnahme einer Roboterzelle", "Virtual commissioning of a robot cell"),
            ("Eine Software-SPS (OpenPLC) steuert über Modbus TCP ein simuliertes Förderband mit UR5e. Mit Fehlerdiagnose, OPC-UA-Web-HMI und PID-Drehzahlregelung.",
             "A software PLC (OpenPLC) controls a simulated conveyor with a UR5e over Modbus TCP. Includes fault diagnostics, an OPC UA web HMI and PID speed control."),
            ["PLC", "ROS 2", "MuJoCo", "OPC UA", "Modbus"], ("demo.gif", "faults.gif", "tuning.gif")),
    project(("Feature-Erkennung in CAD-Bauteilen", "Feature recognition in CAD parts"),
            ("Studienarbeit am IFW: regelbasierte Erkennung in Siemens NX (NX Open, C#) im Vergleich mit Entscheidungsbäumen in Python.",
             "Student research project at IFW: rule-based recognition in Siemens NX (NX Open, C#) compared with decision trees in Python."),
            ["Siemens NX", "C#", "scikit-learn"]),
    project(("UR5e: Pick-and-Place mit Kamera", "UR5e: camera-based pick-and-place"),
            ("PPO-Policy mit Domain Randomization, die aus RGB-D-Bildern greift. Export nach ONNX und Ausführung als ROS-2-Knoten, in der Simulation.",
             "PPO policy with domain randomization that picks from RGB-D images. Exported to ONNX and run as a ROS 2 node, in simulation."),
            ["MuJoCo", "PPO", "ONNX", "ROS 2"], ("ur5e.gif",), "ur5e-mujoco-dr-ros2"),
    project(("6D-Lageschätzung von Bauteilen", "6D pose estimation of industrial parts"),
            ("Von synthetischen Daten über 2D-Detektion bis zur Registrierung des CAD-Modells in der Punktwolke, mit ROS-2-Knoten.",
             "From synthetic data and 2D detection to registering the CAD model in the point cloud, with ROS 2 nodes."),
            ["RGB-D", "ONNX / TensorRT", "ICP", "ROS 2"], ("pose.gif",), "industrial-6d-pose-ros2"),
    project(("Ganzkörperregelung eines mobilen Manipulators", "Whole-body control of a mobile manipulator"),
            ("QP-Regler mit Hindernisvermeidung in C++20, in MuJoCo mit einem einfacheren Referenzregler verglichen.",
             "QP controller with obstacle avoidance in C++20, benchmarked in MuJoCo against a simpler baseline."),
            ["C++20", "Pinocchio", "MuJoCo", "ROS 2"], ("wbc.gif",), "mobile-manipulator-wbc-cpp"),
    project(("Vom STL zum Objektdetektor", "From STL to object detector"),
            ("Web-Werkzeug: STL hochladen, synthetische Bilder rendern und ein YOLO11-Segmentierungsmodell trainieren.",
             "Web tool: upload an STL, render synthetic images and train a YOLO11 segmentation model."),
            ["YOLO11", "MuJoCo", "Python"], ("studio.gif",), "stl-detector-studio"),
    project(("Scan-to-STL (in Arbeit)", "Scan-to-STL (work in progress)"),
            ("Ein verschlissenes Teil in Isaac Sim scannen, mit dem Ziel, daraus ein STL zu erzeugen.",
             "Scanning a worn part in Isaac Sim, with the goal of turning the scan into an STL."),
            ["Isaac Sim", "Point clouds", "STL"], ("scan.gif",), "scan-to-cad-stock-recovery"),
    project(("MFGEN: synthetische CAD-Datensätze", "MFGEN: synthetic CAD datasets"),
            ("Generator für 3D-Teile mit Fertigungsfeatures und einem Label auf jeder Fläche, zum Training von GNNs.",
             "Generator for 3D parts with machining features and a label on every face, for training GNNs."),
            ["Python", "B-rep / STEP", "GNN"], ("mfgen.gif",), "mfgen"),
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
article img{{display:block;width:calc(100% + 40px);height:auto;margin:-4px -20px 8px}}
article.featured{{border:2px solid var(--acc)}}
.featured h3{{font-size:1.35rem;color:var(--acc)}}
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
