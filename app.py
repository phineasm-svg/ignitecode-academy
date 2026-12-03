import streamlit as st
import streamlit.components.v1 as components
import io, contextlib, datetime, random, json, re

AUTHOR, ACADEMY = "Nathaniel M", "IgniteCode Academy"
st.markdown("<style>.stApp{background:linear-gradient(135deg,#050D1D,#1E1B4B,#3B0764);color:#F8FAFC;}.hero{background:linear-gradient(90deg,#0D9488,#2563EB,#EC4899);padding:14px 18px;border-radius:14px;margin-bottom:10px;}.card{background:rgba(15,23,42,0.88);border:1.5px solid #38BDF8;border-radius:12px;padding:10px;margin-bottom:8px;}textarea{background:#0B1120 !important;color:#34D399 !important;font-family:monospace !important;font-size:15px !important;border:1.5px solid #38BDF8 !important;}div[data-testid='stHorizontalBlock']{flex-wrap:nowrap !important;overflow-x:auto !important;}div[data-testid='stHorizontalBlock']>div[data-testid='column']{min-width:300px !important;width:50% !important;flex:1 1 50% !important;}</style>", unsafe_allow_html=True)

for k, v in (("entered", False), ("user", "Creator"), ("plan", "Free Preview — Ch 1 & 2 Free (R0)"), ("track", "Data Analyst & Data Scientist"), ("custom", ""), ("mod", 0), ("done", set()), ("shell", []), ("env", {}), ("ans", False), ("active_days", set()), ("tutor", "👩🏾 Lerato (Female • Deep Brown Skin • South African Accent)")):
    if k not in st.session_state:
        st.session_state[k] = v

CORE = (
    ("Ch 1: First Output (print)",
     "Python is the easiest programming language in the world to understand because it reads almost like plain English, making it the #1 starting point for curious kids, students, and adults building a new tech career.\n\nTo display words, numbers, or answers on the screen, Python uses the print() command. Always write print in lowercase letters, add round brackets (), and place your message inside quotation marks ' ' so Python knows it is text.\n\nEvery single day, millions of Software Developers, Data Analysts, and AI Engineers use Python at global companies like Netflix, Spotify, YouTube, Instagram, Google, and NASA to power the apps you already love.",
     "print('Hello World! Welcome to IgniteCode Academy!')",
     "Print the exact word: Hello",
     "print('Hello')",
     "Hello",
     "Command to show text on screen?",
     ("print()", "show()"),
     "print()"),
    ("Ch 2: Variables & Memory Storage",
     "Every app, game, and website needs a way to remember information like scores, product prices, and usernames so data does not vanish the moment it appears.\n\nVariables act like labeled storage boxes inside your computer's memory—for example, writing price = 45 stores the number 45 inside a box named price so you can reuse it in calculations later.\n\nData Scientists, Game Creators, and Financial Analysts rely on variables every second to track live user accounts, calculate shopping totals, and update game leaderboards on Spotify and Netflix.",
     "price = 45\nqty = 3\ntotal = price * qty\nprint(total)",
     "Create two variables (e.g. a = 10 and b = 15) and print their sum so 25 appears:",
     "a = 10\nb = 15\nprint(a + b)",
     "25",
     "What does price * qty print when price = 45 and qty = 3?",
     ("135", "453"),
     "135"),
    ("Ch 3: Strings & Formatted Text (f-strings)",
     "Real-world programs constantly combine plain text labels with live changing numbers, such as showing a player's live score, a bank receipt, or a personalized welcome banner.\n\nPutting the letter f right before your quotation marks—like f'Score: {points}'—tells Python to insert the value of any variable inside curly braces {} cleanly into your sentence.\n\nWeb Developers, AI Builders, and Business Analysts use f-strings every day to generate automated customer messages, clean dashboards, and executive reports.",
     "player = 'Alex'\npoints = 95\nprint(f'{player} scored {points} points!')",
     "Use an f-string to print a sentence containing the word: Python",
     "lang = 'Python'\nprint(f'I am learning {lang}')",
     "Python",
     "Which prefix lets you insert variables inside quotes?",
     ("f", "s"),
     "f"),
    ("Ch 4: Smart Math & Operators",
     "From calculating bank interest in South African Rands to measuring rocket speed in space, Python works as a lightning-fast calculator that handles thousands of equations per second.\n\nPython uses + to add numbers, - to subtract, * (the star symbol) to multiply, and / (forward slash) to divide cleanly without needing complicated setup.\n\nFinTech Engineers, Space Robotics programmers, and Data Analysts use these exact math operators to model budgets, forecast sales, and calculate physics trajectories.",
     "revenue = 500\ncosts = 180\nprofit = revenue - costs\nprint(f'Net Profit: R{profit}')",
     "Calculate 12 * 10 using Python and print the answer so 120 appears:",
     "print(12 * 10)",
     "120",
     "Which symbol multiplies numbers in Python?",
     ("*", "x"),
     "*"),
    ("Ch 5: Decision Logic (if / elif / else)",
     "Smart apps must react differently depending on what a user does—like unlocking a new game level, granting access to a paid pass, or blocking a wrong password.\n\nPython uses if, elif (short for else if), and else to test true-or-false rules and automatically pick the right branch of code to run.\n\nCybersecurity Specialists, AI Engineers, and Full-Stack Developers use conditional logic to protect accounts, route chatbots, and automate smart business decisions.",
     "score = 88\nif score >= 50:\n    print('PASS: Level Unlocked!')\nelse:\n    print('RETRY: Keep Practicing!')",
     "Write an if/else check that prints the exact word: GRANTED",
     "access = True\nif access:\n    print('GRANTED')\nelse:\n    print('DENIED')",
     "GRANTED",
     "What does 'elif' stand for in Python?",
     ("Else if", "End loop"),
     "Else if")
)

SKILLS = (
    ("Lists & Slicing ([])", "Store ordered items in lists, append items with .append(), and slice with [1:3].", "items = [10, 20, 30]\nitems.append(40)\nprint(items[-1])", "40"),
    ("Tuples & Immutability (())", "Protect fixed records inside tuples (10, 20, 30, 40) and count items with len().", "print(len((10, 20, 30, 40)))", "4"),
    ("Sets & Unique Data ({})", "Remove duplicate entries automatically using set([1, 2, 2, 3]).", "print(len(set([1, 2, 2, 3])))", "3"),
    ("Dictionaries (Key-Value)", "Store labeled fields using {'role': 'Pro', 'xp': 100} and retrieve safely with .get().", "rec = {'role': 'Pro'}\nprint(rec.get('role'))", "Pro"),
    ("For Loops & Iteration", "Use a for loop with range() to repeat actions across every item automatically.", "for n in (5, 10, 15):\n    print(n * 2)", "30"),
    ("While Loops & Break", "Run conditional loops with while and exit cleanly using break.", "x = 1\nwhile x < 4:\n    x += 1\nprint(x)", "4"),
    ("Reusable Functions (def)", "Package repeated logic into named functions with parameters and return values.", "def boost(x):\n    return x * 2\nprint(boost(75))", "150"),
    ("Flexible *args & **kwargs", "Accept any number of arguments in functions using *args.", "def total(*nums):\n    return sum(nums)\nprint(total(10, 20, 30))", "60"),
    ("Lambda & Map Functions", "Write compact one-line functions using lambda x: x * 3.", "triple = lambda x: x * 3\nprint(triple(15))", "45"),
    ("List Comprehensions", "Transform and filter lists in one clean line: [x*2 for x in nums if x > 10].", "print([x * 2 for x in (5, 15, 20) if x > 10])", "40"),
    ("Error Handling (try / except)", "Prevent app crashes gracefully using try and except ZeroDivisionError.", "try:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print('SAFE_HANDLED')", "SAFE_HANDLED"),
    ("String Methods & .split()", "Clean, search, and split text records using .strip(), .lower(), and .split(',').", "print(len('a,b,c'.split(',')))", "3"),
    ("JSON & Data Serialization", "Convert Python dictionaries to JSON text using json.dumps().", "print(json.dumps({'status': 'OK'}))", "OK"),
    ("Regular Expressions (re)", "Search patterns like digits or emails inside text using re.findall().", "print(re.findall(r'\\d+', 'Code 2026'))", "2026"),
    ("Classes & Objects (OOP)", "Model real-world entities using class Student and __init__(self, name).", "class Coder:\n    def __init__(self, n):\n        self.n = n\nprint(Coder('Pro').n)", "Pro"),
    ("OOP Methods & Inheritance", "Extend classes and add custom behaviors with methods inside classes.", "class Bot:\n    def hi(self):\n        return 'BOT_ACTIVE'\nprint(Bot().hi())", "BOT_ACTIVE"),
    ("Decorators (@wrap)", "Wrap functions to add logging or timing without changing their core code.", "def tag(fn):\n    return lambda: 'VIP_' + fn()\n@tag\ndef role():\n    return 'DEV'\nprint(role())", "VIP_DEV"),
    ("Generators & yield", "Stream large datasets memory-efficiently using yield instead of loading everything at once.", "def gen():\n    yield 100\n    yield 200\nprint(sum(gen()))", "300"),
    ("Date, Time & Randomness", "Work with dates and simulations using datetime.date.today() and random.randint().", "print('ROLL:', random.randint(1, 10))", "ROLL:"),
    ("25-Chapter Python Capstone", "Congratulations! You mastered all 25 Python topics from basics to OOP & decorators!", "print('PYTHON_MASTER_25')", "PYTHON_MASTER_25")
)

TRACKS = ("Data Analyst & Data Scientist", "Cybersecurity & Ethical Hacking", "Web & Full-Stack Developer", "AI & Machine Learning Engineer", "Game Creator & Simulation", "FinTech & Quantitative Finance", "Cloud, DevOps & Automation", "Robotics, IoT & Space Systems", "Bioinformatics & Healthcare Data")

def get_ch():
    tr = st.session_state.custom.strip() or st.session_state.track
    extra = []
    for i, item in enumerate(SKILLS):
        t, desc, ex, exp = item
        story = f"In **{tr}** and across professional Python engineering, **{t}** is an essential building block.\n\n{desc}\n\nStudy the worked example below, then run or customize it on your Blank Python Page to earn +50 XP!"
        extra.append((f"{tr} Ch {i + 6}: {t}", story, ex, f"Run or adapt this {t} code so '{exp}' appears:", ex, exp, f"Why master {t}?", ("To write clean, real-world Python", "To shut down PC"), "To write clean, real-world Python"))
    return CORE + tuple(extra)

SAFE_BUILTINS = {"print": print, "len": len, "sum": sum, "max": max, "min": min, "sorted": sorted, "range": range, "int": int, "float": float, "str": str, "bool": bool, "tuple": tuple, "list": list, "dict": dict, "set": set, "round": round, "abs": abs, "enumerate": enumerate, "zip": zip, "type": type, "isinstance": isinstance, "object": object, "__build_class__": __build_class__, "ZeroDivisionError": ZeroDivisionError, "ValueError": ValueError, "TypeError": TypeError, "Exception": Exception, "True": True, "False": False, "None": None, "random": random, "json": json, "re": re}

def run_code(txt):
    clean = txt.strip()
    if not clean:
        return ""
    for bad in ("__import__", "os.", "sys.", "subprocess", "import ", "open(", "eval(", "exec(", "compile(", "input("):
        if bad in clean:
            msg = f"Safety Guard: '{bad.strip()}' is blocked in the learning sandbox."
            st.session_state.shell.append(msg)
            return msg
    st.session_state.active_days.add(datetime.date.today().isoformat())
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(clean, {"__builtins__": SAFE_BUILTINS}, st.session_state.env)
        st.session_state.shell.append(">>> " + clean)
        out = buf.getvalue().rstrip("\n")
        if out:
            st.session_state.shell.append(out)
        return out
    except Exception as err:
        err_msg = f"Python Hint: {type(err).__name__}: {err}"
        st.session_state.shell.append(">>> " + clean)
        st.session_state.shell.append(err_msg)
        return err_msg

def tutor_say(msg, gen, pat, pitch, rate):
    safe_m = msg.replace("'", "").replace('"', "").replace("\n", " ")
    bad_g = "david|mark|daniel|george|ryan|ravi|prabhat|james|guy|male" if gen == "Female" else "zira|aria|jenny|samantha|victoria|sonia|libby|hazel|female"
    components.html(f"<script>if('speechSynthesis' in window){{speechSynthesis.cancel();var u=new SpeechSynthesisUtterance('{safe_m}');var vs=speechSynthesis.getVoices();var gvs=vs.filter(function(x){{return !/{bad_g}/i.test(x.name);}});var v=gvs.find(function(x){{return /{pat}/i.test(x.name);}})||gvs[0]||vs[0];if(v)u.voice=v;u.pitch={pitch};u.rate={rate};speechSynthesis.speak(u);}}</script>", height=0)
TUTORS = {
    "👩🏾 Lerato (Female • Deep Brown Skin • South African Accent)": ("👩🏾", "Lerato", "Female", "South African English", "leah|zira|aria|jenny|hazel|female", 1.28, 1.03, "Hi! I am Lerato, your South African AI tutor! I will guide your lessons, track your points, and cheer you on!"),
    "👨🏿 Kofi (Male • Rich Dark Skin • Afro-British Accent)": ("👨🏿", "Kofi", "Male", "Afro-British English", "daniel|george|ryan|david|mark|male", 0.88, 1.00, "Hello there! I am Kofi, your Afro-British AI coach! Ready to master Python step by step and earn top XP?"),
    "👩🏻 Maya (Female • Fair Olive Skin • American Accent)": ("👩🏻", "Maya", "Female", "American English", "aria|jenny|samantha|zira|female", 1.30, 1.05, "Hey! I am Maya, your American AI study partner! Let us write real Python code and unlock your VIP badges!"),
    "👨🏽 Arjun (Male • Warm Tan Skin • Indian Accent)": ("👨🏽", "Arjun", "Male", "Indian English", "ravi|prabhat|david|mark|male", 0.92, 1.01, "Namaste and welcome! I am Arjun, your Indian English AI mentor! Together we will make coding simple and fun!"),
    "👩🏼 Chloe (Female • Light Fair Skin • British Accent)": ("👩🏼", "Chloe", "Female", "British English", "sonia|libby|hazel|victoria|zira|female", 1.25, 1.02, "Hello! I am Chloe, your British AI tutor! Pick your career track and let us start building today!")
}

VOICE = """<div style='background:#1E1B4B;border:2px solid #EC4899;border-radius:12px;padding:10px 14px;display:flex;justify-content:space-between;align-items:center;font-family:sans-serif;'><div><b style='color:#F472B6;font-size:13px;'>🎙️ STUDIO AI VOICE HOST</b><div id='vst' style='color:#E2E8F0;font-size:11px;'>Smooth, warm welcome • Play, Pause, or Stop</div></div><div><button onclick='playH()' style='background:#EC4899;color:white;border:none;padding:8px 14px;border-radius:999px;font-weight:800;cursor:pointer;'>🔊 Play / Resume</button> <button onclick='pauseH()' style='background:#2563EB;color:white;border:none;padding:8px 12px;border-radius:999px;font-weight:800;cursor:pointer;'>⏸ Pause</button> <button onclick='stopH()' style='background:#334155;color:white;border:none;padding:8px 12px;border-radius:999px;font-weight:800;cursor:pointer;'>⏹ Stop</button></div></div><script>var q=[],idx=0,paused=false,timer=null,chosen=null;function loadV(){var vs=speechSynthesis.getVoices();var fvs=vs.filter(function(x){return !/david|mark|daniel|george|ryan|ravi|prabhat|james|guy|male/i.test(x.name);});chosen=fvs.find(function(x){return /aria|jenny|samantha|victoria|zira|hazel|female/i.test(x.name);})||fvs[0]||vs[0];}if('speechSynthesis' in window){loadV();speechSynthesis.onvoiceschanged=loadV;}function nextLine(){if(paused||idx>=q.length){if(idx>=q.length){clearInterval(timer);document.getElementById('vst').innerText='✅ Done! Tap Play to replay';}return;}var u=new SpeechSynthesisUtterance(q[idx]);if(chosen)u.voice=chosen;u.pitch=1.26;u.rate=1.03;u.onend=function(){if(!paused){idx++;nextLine();}};speechSynthesis.speak(u);}function playH(){if(paused){paused=false;speechSynthesis.resume();document.getElementById('vst').innerText='🔊 Speaking...';return;}stopH();q=['Hey there! Welcome to IgniteCode Academy, created by Nathaniel M!','Pause for a second and think about this: every time you stream a movie on Netflix, play music on Spotify, watch YouTube, or check Instagram, you are using Python!','Today, you stop being a user of technology, and become a creator of it!','Python is the easiest programming language in the world to understand because it reads just like plain English.','Chapters 1 and 2 are 100 percent free to test right now!','Below this intro, choose your own personal AI tutor from 5 amazing coaches—Lerato, Kofi, Maya, Arjun, or Chloe—and click Hear Voice Sample to preview how they sound!','Master every Python topic across 25 full chapters and 9 career tracks for 60 rand for 12 active days, 120 rand for 15 active days, or 180 rand for 30 active days—and we ONLY count the days you use the app!','Tap Enter Studio below and let us start building together!'];idx=0;paused=false;document.getElementById('vst').innerText='🔊 Speaking smoothly...';timer=setInterval(function(){if(speechSynthesis.speaking&&!paused){speechSynthesis.pause();speechSynthesis.resume();}},10000);nextLine();}function pauseH(){paused=true;speechSynthesis.pause();document.getElementById('vst').innerText='⏸ Paused';}function stopH(){paused=false;q=[];idx=0;clearInterval(timer);speechSynthesis.cancel();document.getElementById('vst').innerText='⏹ Stopped';}</script>"""

if not st.session_state.entered:
    st.markdown(f"<div class='hero'><h2 style='margin:0;color:white;'>WELCOME TO {ACADEMY.upper()}!</h2><p style='margin:4px 0 0 0;color:#E0F2FE;'>Stop Just Using Apps — Start Building Them! • 25 Full Python Mastery Chapters • <b>Only Counts Days You Use It</b> • By <b>{AUTHOR}</b></p></div>", unsafe_allow_html=True)
    components.html(VOICE, height=68)
    st.markdown("<div class='card'><b style='color:#FBBF24;'>🤖 Meet Your 5 Personal AI Study Coaches (Help You Learn, Track Points &amp; Read Lessons):</b><br><span style='font-size:12px;'>👩🏾 <b>Lerato</b> (Female • Deep Brown Skin • South African Accent) &nbsp;|&nbsp; 👨🏿 <b>Kofi</b> (Male • Rich Dark Skin • Afro-British Accent) &nbsp;|&nbsp; 👩🏻 <b>Maya</b> (Female • Fair Olive Skin • American Accent) &nbsp;|&nbsp; 👨🏽 <b>Arjun</b> (Male • Warm Tan Skin • Indian Accent) &nbsp;|&nbsp; 👩🏼 <b>Chloe</b> (Female • Light Fair Skin • British Accent)</span></div>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.markdown("<div class='card'><b style='color:#38BDF8;'>💡 Every Python Topic</b><br><span style='font-size:12px;'>25 Full Chapters: Basics, Loops, OOP, Decorators, JSON &amp; Regex.</span></div>", unsafe_allow_html=True)
    c2.markdown("<div class='card'><b style='color:#F472B6;'>💳 Zero-Waste Active Days</b><br><span style='font-size:12px;'>Ch 1–2 Free • 60 rand (12d) • 120 rand (15d) • 180 rand (30d Used Only)</span></div>", unsafe_allow_html=True)
    c3.markdown("<div class='card'><b style='color:#34D399;'>🎁 Daily XP &amp; Career Ready</b><br><span style='font-size:12px;'>9 Global Jobs (25 Ch Each), +50 XP/task &amp; VIP Surprises</span></div>", unsafe_allow_html=True)
    t_keys = tuple(TUTORS.keys())
    pick_t = st.selectbox("Choose Your Personal AI Tutor (Guides Lessons, Points & Voice):", t_keys, index=t_keys.index(st.session_state.tutor))
    p_icon, p_name, p_gen, p_acc, p_pat, p_pitch, p_rate, p_greet = TUTORS[pick_t]
    bad_g = "david|mark|daniel|george|ryan|ravi|prabhat|james|guy|male" if p_gen == "Female" else "zira|aria|jenny|samantha|victoria|sonia|libby|hazel|female"
    components.html(f"<div style='background:#0F172A;border:1.5px solid #38BDF8;border-radius:12px;padding:8px 14px;display:flex;justify-content:space-between;align-items:center;font-family:sans-serif;'><div><b style='color:#38BDF8;font-size:13px;'>{p_icon} {p_name} ({p_gen} • {p_acc})</b><div style='color:#CBD5E1;font-size:11px;'>Tap to hear {p_name}'s voice sample!</div></div><div><button onclick=\"speechSynthesis.cancel();var u=new SpeechSynthesisUtterance('{p_greet}');var vs=speechSynthesis.getVoices();var gvs=vs.filter(x=>!/{bad_g}/i.test(x.name));var v=gvs.find(x=>/{p_pat}/i.test(x.name))||gvs[0]||vs[0];if(v)u.voice=v;u.pitch={p_pitch};u.rate={p_rate};speechSynthesis.speak(u);\" style='background:#0D9488;color:white;border:none;padding:7px 14px;border-radius:999px;font-weight:800;font-size:12px;cursor:pointer;'>🔊 Hear {p_name}'s Voice</button></div></div>", height=56)
    nin = st.text_input("Full Name:", placeholder="e.g., Alex Builder")
    pin = st.selectbox("Access Pass (Ch 1 & 2 Free):", ("Free Preview — Ch 1 & 2 Free (R0)", "Starter Pass — All 9 Tracks (25 Ch) + 12 Active Days (R60 — 60 rand)", "Pro Pass — All 9 Tracks + Multi-Feature Script + 15 Active Days (R120 — 120 rand)", "Master Pass — All 9 Tracks + Custom App + 30 Active Days (R180 — 180 rand)"))
    if "R0" not in pin:
        st.info("Payment: Parent-Managed SA EFT / PayShap (100% Self-Paced — Only counts days you actually use the app!), then click ENTER STUDIO below.")
    if st.button("🚀 ENTER STUDIO WITH MY AI TUTOR"):
        st.session_state.tutor = pick_t
        st.session_state.user = nin.strip() or "Creator"
        st.session_state.plan = pin
        st.session_state.active_days.add(datetime.date.today().isoformat())
        st.session_state.entered = True
else:
    alist = get_ch()
    alabel = st.session_state.custom.strip() or st.session_state.track
    t_icon, t_name, t_gen, t_acc, t_pat, t_pitch, t_rate, t_greet = TUTORS[st.session_state.tutor]
    xp = len(st.session_state.done) * 50 + len(st.session_state.shell) * 5
    used_days = len(st.session_state.active_days)
    total_days = 12 if "R60" in st.session_state.plan else (15 if "R120" in st.session_state.plan else (30 if "R180" in st.session_state.plan else 0))
    st.sidebar.title("IGNITECODE PRO")
    st.sidebar.info(f"{t_icon} **AI Tutor:** {t_name} ({t_gen} • {t_acc})")
    page = st.sidebar.radio("Menu:", ("25-Chapter Python Course", "Build Any Python Project", "Python Jobs & Companies", "Live Number Charts", "My Certificate"))
    st.sidebar.metric("Creator XP", f"{xp} XP")
    if total_days > 0:
        st.sidebar.metric("Active Days Used", f"{used_days} / {total_days} Days", f"{max(0, total_days - used_days)} Days Left")
    else:
        st.sidebar.metric("Active Study Days", f"{used_days} Day(s) Used")
    if xp >= 150:
        st.sidebar.success(f"🎁 {t_icon} {t_name} Unlocked Your VIP Pro Badge!")
    if st.sidebar.button("⬅ Change AI Tutor / Front Page"):
        st.session_state.entered = False
    st.markdown(f"<div class='hero'><h3 style='margin:0;color:white;'>{ACADEMY} — {st.session_state.user}'s Studio ({alabel})</h3></div>", unsafe_allow_html=True)
    def reset_page():
        st.session_state.shell = []
        st.session_state.env = {}
        st.session_state.ans = False

    if page == "25-Chapter Python Course":
        titles = tuple(item[0] for item in alist)
        pm = st.selectbox("Choose Chapter (Ch 1–2 Free • Ch 6–25 Full Python Mastery):", titles, index=min(st.session_state.mod, len(titles) - 1), on_change=reset_page)
        st.session_state.mod = titles.index(pm)
        if "R0" in st.session_state.plan and st.session_state.mod > 1:
            st.warning(f"🔒 {t_icon} **{t_name} says:** Chapters 1 & 2 are Free! Unlock Chapters 3–25 (every Python topic + all 9 Career Tracks) with a Starter (60 rand / 12 Active Days), Pro (120 rand / 15 Active Days), or Master (180 rand / 30 Active Days) Pass on the Front Page.")
        else:
            if st.session_state.mod >= 4:
                with st.expander("🎯 Career Track Selector (Ch 6–25)", expanded=True):
                    ch = st.selectbox("Select Career:", TRACKS, index=TRACKS.index(st.session_state.track))
                    ty = st.text_input("Or Type Custom Job:", value=st.session_state.custom)
                    if st.button("✅ Load 25-Chapter Track"):
                        st.session_state.track, st.session_state.custom, st.session_state.mod = ch, ty, 5
                        reset_page()
            for idx, item in enumerate(alist):
                if idx == st.session_state.mod:
                    ct, cs, ce, cc, cans, cx, cq, co, ca = item
            left, right = st.columns(2)
            left.subheader(f"📖 {ct}")
            clean_read = cs.replace("*", "").replace("'", "").replace("\n", " ")
            bad_tg = "david|mark|daniel|george|ryan|ravi|prabhat|james|guy|male" if t_gen == "Female" else "zira|aria|jenny|samantha|victoria|sonia|libby|hazel|female"
            with left:
                components.html(f"<div style='background:#0F172A;border:1px solid #38BDF8;border-radius:10px;padding:6px 10px;display:flex;justify-content:space-between;align-items:center;font-family:sans-serif;'><span style='color:#38BDF8;font-size:11px;font-weight:700;'>{t_icon} {t_name} ({t_acc}) — Lesson &amp; Task Voice</span><div><button onclick=\"if(speechSynthesis.paused){{speechSynthesis.resume();}}else{{speechSynthesis.cancel();var u=new SpeechSynthesisUtterance('{clean_read}');var vs=speechSynthesis.getVoices();var gvs=vs.filter(x=>!/{bad_tg}/i.test(x.name));var v=gvs.find(x=>/{t_pat}/i.test(x.name))||gvs[0]||vs[0];if(v)u.voice=v;u.pitch={t_pitch};u.rate={t_rate};speechSynthesis.speak(u);}}\" style='background:#0D9488;color:white;border:none;padding:4px 10px;border-radius:999px;font-size:11px;font-weight:700;cursor:pointer;'>🔊 Listen</button> <button onclick='speechSynthesis.pause()' style='background:#2563EB;color:white;border:none;padding:4px 8px;border-radius:999px;font-size:11px;cursor:pointer;'>⏸</button> <button onclick='speechSynthesis.cancel()' style='background:#334155;color:white;border:none;padding:4px 8px;border-radius:999px;font-size:11px;cursor:pointer;'>⏹</button></div></div>", height=44)
            left.write(cs)
            left.markdown("**Worked Example:**")
            left.code(ce, language="python")
            if left.button("▶ Run Worked Example on Blank Page"):
                run_code(ce)
                tutor_say(f"Nice! I ran the worked example for you, {st.session_state.user}. Look at the output on the right!", t_gen, t_pat, t_pitch, t_rate)
            left.info(f"{t_icon} **{t_name}'s Coding Task:** {cc}")
            if left.button("🔊 Hear Task Instructions & Hint"):
                tutor_say(f"Here is your coding task, {st.session_state.user}: {cc}. Hint: make sure your output shows {cx}!", t_gen, t_pat, t_pitch, t_rate)
            if left.button("💡 Show / Hide Solution Answer"):
                st.session_state.ans = not st.session_state.ans
                if st.session_state.ans:
                    tutor_say(f"Here is the solution answer, {st.session_state.user}! Type it on the Blank Python Page and press Enter to earn 50 XP!", t_gen, t_pat, t_pitch, t_rate)
            if st.session_state.ans:
                left.code(cans, language="python")
            ap = left.radio(f"📝 {t_name}'s Quick Quiz: {cq}", co, key=f"quiz_{alabel}_{st.session_state.mod}")
            if left.button("✅ Verify Quiz (+50 XP)"):
                if ap == ca:
                    st.session_state.done.add(f"{alabel}_{st.session_state.mod}")
                    new_xp = len(st.session_state.done) * 50 + len(st.session_state.shell) * 5
                    st.balloons()
                    left.success(f"{t_icon} **{t_name}:** Congratulations {st.session_state.user}! You earned 50 XP! Your total is now {new_xp} XP!")
                    tutor_say(f"Congratulations {st.session_state.user}! You just earned 50 XP! Your total score is now {new_xp} XP! Keep going!", t_gen, t_pat, t_pitch, t_rate)
                else:
                    left.error(f"{t_icon} **{t_name}:** Almost! The right answer is {ca}")
                    tutor_say(f"Good try {st.session_state.user}! Here is a quick hint: the right answer is {ca}. Try selecting it!", t_gen, t_pat, t_pitch, t_rate)
            right.subheader(f"🖥️ {st.session_state.user}'s Blank Python Page")
            right.code("\n".join(st.session_state.shell) if st.session_state.shell else f"# {t_name} says: Type your Python code for {ct} below and click ENTER / RUN CODE!", language="python")
            cmd = right.text_area("Type Python Code Here:", placeholder="e.g., print(\"Hello World!\")", height=115, key=f"code_{alabel}_{st.session_state.mod}")
            if cmd.strip():
                right.caption("🎨 Live Python Syntax Color Preview:")
                right.code(cmd, language="python")
            if right.button("⏎ ENTER / RUN CODE") and cmd.strip():
                res = run_code(cmd)
                if cx.strip() == "" or cx in res:
                    st.session_state.done.add(f"{alabel}_{st.session_state.mod}")
                    new_xp = len(st.session_state.done) * 50 + len(st.session_state.shell) * 5
                    st.balloons()
                    right.success(f"{t_icon} **{t_name}:** Congratulations {st.session_state.user}! You earned 50 XP! Total: {new_xp} XP • Output: {res}")
                    tutor_say(f"Woohoo! Congratulations {st.session_state.user}! You crushed that task and earned 50 XP! Your total is now {new_xp} XP!", t_gen, t_pat, t_pitch, t_rate)
                else:
                    right.warning(f"{t_icon} **{t_name}:** Expected '{cx}' in output—check the hint on the left!")
                    tutor_say(f"Almost there {st.session_state.user}! Your code ran, and here is a hint: make sure your output prints {cx}. You can also tap Hear Task Instructions or Show Solution Answer on the left!", t_gen, t_pat, t_pitch, t_rate)
            if right.button("🧹 Clear Blank Page"):
                reset_page()
    elif page == "Build Any Python Project":
        cat = st.selectbox("Domain:", TRACKS)
        at = st.text_input("Project Name:", "My Python App")
        pcode = f"import streamlit as st\nst.title('{at}')\nst.caption('{cat} • {ACADEMY}')\nvals = (140, 290, 410, 520, 680)\nst.metric('Peak', max(vals))\nst.bar_chart(vals)"
        st.code(pcode, language="python")
        st.download_button("💾 Download .PY", data=pcode, file_name=f"{at.replace(' ', '_')}.py")
    elif page == "Python Jobs & Companies":
        st.info("9 Career Tracks (25 Full Python Chapters Each): Data Analyst, Cybersecurity, Web Developer, AI Engineer, Game Creator, FinTech, Cloud/DevOps, Space Robotics, and Bioinformatics • Used at Google, Netflix, Spotify, YouTube, Instagram, PayPal, and NASA.")
    elif page == "Live Number Charts":
        st.bar_chart((140, 290, 410, 360, 500, 480, 620))
    elif page == "My Certificate":
        st.header(ACADEMY)
        st.write(f"Awarded to **{st.session_state.user}** ({alabel}) • Coached by **{t_icon} {t_name}** • {len(st.session_state.done)} Modules Completed • {used_days} Active Day(s) • By **{AUTHOR}**")
            st.markdown("---")
    st.markdown(
        "<div class='card' style='border-color:#34D399;'>"
        "<b style='color:#34D399;'>🏦 OFFICIAL SA BANKING &amp; PAYSHAP DETAILS (PARENT-MANAGED)</b><br>"
        "<span style='font-size:13px;'>"
        "• <b>Account Holder:</b> [Dad's Full Name / Account Name]<br>"
        "• <b>Bank Name:</b> [Capitec / FNB / Standard Bank / Nedbank / Absa]<br>"
        "• <b>Account Number:</b> [Your Account Number]<br>"
        "• <b>Branch Code:</b> [e.g., 470010 for Capitec / 250655 for FNB]<br>"
        "• <b>PayShap ID:</b> [Your Cellphone@bank]<br>"
        "• <b>Reference:</b> Student Name + Pass (R60 / R120 / R180)"
        "</span></div>",
        unsafe_allow_html=True
    )

