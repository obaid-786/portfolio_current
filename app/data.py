"""
Portfolio content data.

Centralises all the site's textual content so templates remain clean and
content edits live in one place. This is rendered server-side by Jinja2.
"""

# ─────────────────────────────────────────────────────────────
# Google Drive folder that holds the project images / PDFs.
# Kept here as a reference only – embedding needs *file* IDs, not the folder ID.
# Folder: https://drive.google.com/drive/folders/1Kj4G1ohg7N7yB5gCNPkoPTHwPOw-2MdB
# ─────────────────────────────────────────────────────────────
DRIVE_FOLDER_ID = "1Kj4G1ohg7N7yB5gCNPkoPTHwPOw-2MdB"

# --- Hero ---
HERO = {
    "name": "Obaidullah Siddiqui",
    "title": "Software Developer | Backend Developer | AI & IoT Enthusiast",
    "intro": (
        "Passionate Software Developer with hands-on experience in Backend "
        "Development, IoT Systems, Artificial Intelligence, and modern web "
        "technologies. Proven ability to design, develop, and deploy scalable "
        "solutions in both team and independent environments. Dedicated to "
        "building innovative software solutions that solve real-world problems."
    ),
    "typing_roles": [
        "Software Developer",
        "FastAPI Developer",
        "AI Engineer",
        "IoT Developer",
        "ML Enthusiast",
    ],
}

# --- About ---
ABOUT = {
    "text": (
        "Passionate and results-driven Software Developer with expertise in "
        "Python, FastAPI, Machine Learning, IoT, and Full Stack Development. "
        "Experienced in building scalable applications, AI-powered systems, and "
        "real-time IoT solutions. Adept at problem-solving, software "
        "architecture, and delivering high-quality products."
    ),
    "stats": [
        {"value": 4, "suffix": "+", "label": "Major Projects"},
        {"value": 2, "suffix": "", "label": "High-Profile IoT Systems"},
        {"value": 97, "suffix": "%", "label": "ML Accuracy"},
        {"value": 0, "suffix": "", "label": "B.Tech IT (2022–2026)", "is_text": True,
         "text": "B.Tech IT"},
    ],
}

# --- Skills ---
SKILLS = [
    {"category": "Languages", "icon": "code-2",
     "items": ["Python", "JavaScript", "Java"]},
    {"category": "Frontend Development", "icon": "layout",
     "items": ["React", "HTML", "CSS"]},
    {"category": "Backend Development", "icon": "server",
     "items": ["FastAPI", "Node.js (Basic)"]},
    {"category": "Databases & Tools", "icon": "database",
     "items": ["SQL", "Git"]},
    {"category": "Concepts & Methodologies", "icon": "git-branch",
     "items": ["OOP", "REST APIs", "IoT Systems"]},
    {"category": "ML & Data Tools", "icon": "brain-circuit",
     "items": ["TensorFlow", "OpenCV", "Scikit-learn"]},
    {"category": "Data Analysis", "icon": "bar-chart-3",
     "items": ["Pandas", "NumPy", "Matplotlib"]},
    {"category": "Embedded Systems", "icon": "cpu",
     "items": ["ESP32", "Arduino", "Real-time Sensor Processing"]},
]

# --- Experience ---
EXPERIENCE = [
    {
        "role": "Internship — Software Development",
        "company": "Croma Campus",
        "period": "Jun 2025 – Aug 2025",
        "points": [
            "Built an autonomous AI coding agent using Python and Gemini API.",
            "Implemented tool-calling loops for file analysis, code execution, "
            "and automated task completion.",
        ],
    },
    {
        "role": "IIoT Experience",
        "company": "Industrial IoT",
        "period": "Oct 2022 – Aug 2023",
        "points": [
            "Deployed Industrial IoT solutions using ThingWorx.",
            "Troubleshot hardware-software integration issues.",
            "Ensured reliable sensor network functionality.",
        ],
    },
]

# --- Education ---
EDUCATION = [
    {
        "institution": "IIMT College of Engineering, Greater Noida",
        "degree": "B.Tech in Information Technology",
        "period": "2022 – 2026",
    },
]

# ─────────────────────────────────────────────────────────────
# Projects
#   • `slug`      → used in the URL  /project/<slug>
#   • `github`    → "" hides a real link but keeps the top GitHub icon
#                   (replace "" with the real repo URL later — e.g. water
#                   management & generator)
#   • `demo`      → Live‑Demo button (bottom of card), "" = no button
# ─────────────────────────────────────────────────────────────
PROJECTS = [
    {
        "slug": "medical-recommendation",
        "title": "Medical Recommendation System",
        "category": "ai",
        "description": "Machine Learning-based medical recommendation platform "
                       "providing personalized medical treatments and recommendations.",
        "tech": ["Python", "Flask", "Scikit-learn", "Pandas", "HTML", "CSS", "JavaScript"],
        "github": "",       # ← add repo link later
        "demo": "",
    },
    {
        "slug": "signature-forgery-detection",
        "title": "Signature Forgery Detection",
        "category": "ai",
        "description": "Signature authentication system achieving 97% accuracy, "
                       "enhancing fraud detection and document verification.",
        "tech": ["Python", "OpenCV", "Machine Learning"],
        "github": "",       # ← add repo link later
        "demo": "https://signature-verification-system-9e7u.onrender.com",
    },
    {
        "slug": "emotional-logical-chatbot",
        "title": "Emotional-Logical Chatbot",
        "category": "ai",
        "description": "Flask + LangChain chatbot integrated with Groq LLM API, "
                       "supporting session-based memory.",
        "tech": ["Flask", "LangChain", "Groq API", "Python"],
        "github": "https://github.com/obaid-786/Emotional_Logical_Chatbot",
        # ✅ Replaced the old "Code" button with a Live Demo link
        "demo": "https://emotinal-chat-frontend.vercel.app/",
    },
    {
        "slug": "movie-management",
        "title": "Movie Management System",
        "category": "web",
        "description": "Full-stack CRUD web application with cloud-based movie "
                       "storage and search.",
        "tech": ["Python", "Flask", "SQL", "JavaScript"],
        "github": "",       # ← add repo link later
        "demo": "https://movie-platform-14f8.onrender.com/",
    },
    {
        "slug": "water-management",
        "title": "Water Management System (IoT)",
        "category": "iot",
        "description": "Reduced water wastage by 25% with real-time monitoring "
                       "using ESP32.",
        "tech": ["ESP32", "Arduino", "IoT", "Sensors"],
        "github": "",       # ← add repo link later
        "demo": "",
    },
    {
        "slug": "smart-generator",
        "title": "Smart Generator System (IoT)",
        "category": "iot",
        "description": "Reduced downtime by 30% by implementing predictive "
                       "analytics and remote monitoring.",
        "tech": ["ESP32", "IoT", "Predictive Analytics"],
        "github": "",       # ← add repo link later
        "demo": "",
    },
]

PROJECT_CATEGORIES = [
    {"id": "all", "label": "All"},
    {"id": "ai",  "label": "AI / ML"},
    {"id": "web", "label": "Web"},
    {"id": "iot", "label": "IoT"},
]

# ─────────────────────────────────────────────────────────────
# Per-project media shown on the detail page (/project/<slug>).
#
# HOW TO FILL THE GOOGLE DRIVE LINKS
#   1. Open your Drive folder → open ONE file (image or PDF)
#   2. Click Share → "Anyone with the link" → copy link
#   3. The link looks like:
#        https://drive.google.com/file/d/<FILE_ID>/view?usp=sharing
#      → copy <FILE_ID>
#   4. Paste it below as shown in the placeholders.
#
#   Images   : https://drive.google.com/thumbnail?id=<FILE_ID>&sz=w1600
#   PDFs     : https://drive.google.com/file/d/<FILE_ID>/preview
#              (works inside an <iframe>, no download button needed)
# ─────────────────────────────────────────────────────────────
PROJECT_DETAILS = {
    # The project you shared the Drive folder for
    "signature-forgery-detection": {
        "images": [
            {
                #  REPLACE the placeholder with your IMAGE file ID
                "src":"https://drive.google.com/thumbnail?id=15FeYYSbLRPa4igWXfUEK9VcvQ4cIqYlB&sz=w1600",
                "alt": "Signature Forgery Detection — system overview",
            },
        ],
        "pdfs": [
            {
                "title": "Vison Transformer model",
                # REPLACE with the 1st PDF file ID
                "embed": "https://drive.google.com/file/d/13D-esloX6ScF9HezxyaX6C_Qg66nQL2x/preview",
            },
            {
                "title": "Ensemble Model",
                #  REPLACE with the 2nd PDF file ID
                "embed": "https://drive.google.com/file/d/1W2k32xuEdETkB4XqLSAGhD4JNHKdlZ1_/preview",
            },
        ],
    },
    # Empty dicts for the rest → detail page gracefully shows "media coming soon"
    "medical-recommendation":     {"images": [], "pdfs": []},
    "emotional-logical-chatbot":  {"images": [], "pdfs": []},
    "movie-management":           {"images": [], "pdfs": []},
    "water-management":           {"images": [], "pdfs": []},
    "smart-generator":            {"images": [], "pdfs": []},
}

# ─────────────────────────────────────────────────────────────
# Certifications
#   • `thumb` → small preview image on the card (drive thumbnail works great)
#   • `full`  → medium-size image shown in the modal on click
#               (leave "" to fall back to `thumb`)
# ─────────────────────────────────────────────────────────────
CERTIFICATIONS = [
    {"title": "Java Full Stack Development Workshop",
     "issuer": "Croma Campus", "date": "Apr 2025",
     "thumb": "", "full": ""},

    {"title": "Data Science & Machine Learning",
     "issuer": "UnCodemy", "date": "",
     "thumb": "", "full": ""},

    {"title": "IIOT Basic Introduction using ThingWorx",
     "issuer": "DCS", "date": "",
     "thumb": "", "full": ""},

    {"title": "Barrier Buster Bot (Centrado Kit)",
     "issuer": "Infosys Springboard", "date": "",
     "thumb": "", "full": ""},

    {"title": "Expert English Programme",
     "issuer": "SKAE India Ltd", "date": "",
     "thumb": "", "full": ""},
]

# --- Achievements ---
ACHIEVEMENTS = [
    "Delivered 2 high-profile IoT prototypes with complete functionality.",
    "Led end-to-end development for 4+ innovative software projects.",
    "Built AI and IoT systems solving real-world problems.",
]

# --- Contact ---
CONTACT = {
    "email": "obaidsid0@gmail.com",
    "phone": "80881681821",
    "linkedin": "https://www.linkedin.com/in/obaidullah-siddiqui-5b7718299",
    "github": "https://github.com/obaid-786",
}