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
        "github": "https://github.com/obaid-786/medical-recommendation",  
        "demo": "",
    },
    {
        "slug": "signature-forgery-detection",
        "title": "Signature Forgery Detection",
        "category": "ai",
        "description": "Signature authentication system achieving 97% accuracy, "
                       "enhancing fraud detection and document verification.",
        "tech": ["Python", "OpenCV", "Machine Learning"],
        "github": "https://github.com/obaid-786/Signature-detection",       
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
        "demo": "https://emotional-logical-chatbot.vercel.app/",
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
        "colabs": [
            {
                "title": "English Model — CEDAR55 Hybrid DNN + Ensemble",
                "desc": (
                    "Baseline hybrid pipeline on CEDAR55: enhanced preprocessing "
                    "(median/Gaussian denoise, CLAHE, gamma, contrast stretch, Otsu + "
                    "local thresholding, morphological cleanup, connected-component crop, "
                    "100x100 padding) feeding a 13-feature vector (ratio, centroid, "
                    "eccentricity, solidity, skew/kurtosis, GLCM, HOG, Zernike). A 3-layer "
                    "Dense NN (128-64-32 with BatchNorm/Dropout, Adam, EarlyStopping, "
                    "ReduceLROnPlateau) is trained per signer; below 92% test accuracy a "
                    "weighted soft-voting ensemble (DNN + XGBoost + RF + SVM, accuracy^2 "
                    "weights with 1.2x DNN bonus) is auto-built and kept only if it beats "
                    "the DNN. Evaluated via confusion matrices, ROC/AUC; ~97% average across "
                    "55 signers, with models, scalers and metadata saved to Drive."
                ),
                "url": "https://colab.research.google.com/drive/1H2DPZq4fLhm5guQexNhNzBItRStBkxE3?usp=sharing",
            },
            {
                "title": "English ViT Model — Vision Transformer + XGBoost (CEDAR55)",
                "desc": (
                    "Replaces handcrafted features with frozen ViT representations. Loads "
                    "google/vit-base-patch16-224-in21k via AutoImageProcessor + ViTModel on "
                    "CUDA when available; each signature is RGB-resized to 224x224 and its "
                    "768-d CLS token extracted under torch.no_grad() (batch size 32). Per "
                    "signer (first 55 CEDAR55 persons): 15G+15F train, 9G+9F test, XGBoost "
                    "(300 trees, depth 8, lr 0.05, subsample 0.8). Optimal decision threshold "
                    "via Youden's index on ROC; reports default and optimal-threshold "
                    "accuracy, per-person confusion matrix + ROC, and a pooled overall ROC/AUC. "
                    "Saves vit_xgb_<pid>.pkl and thresh_<pid>.txt, a timestamped summary CSV, "
                    "and includes an upload-and-verify demo classifying a new signature as "
                    "genuine or forged against a chosen signer."
                ),
                "url": "https://colab.research.google.com/drive/1iJs9xcji2fG3JcOQ5JhogLrHkdUTRa9Y?usp=sharing",
            },
            {
                "title": "Hindi Model — BHSig260-Hindi 160-Person 75-Feature Ensemble",
                "desc": (
                    "Scales to BHSig260-Hindi with 160 signers and 97%+ target. Tolerant "
                    "filename parsing for genuine/forged, cleanup of previous runs, dataset "
                    "summary. Upgraded preprocessing (median+Gaussian, CLAHE, gamma, "
                    "percentile stretch, combined Otsu+local Gaussian, remove small "
                    "objects/holes, closing/opening, aspect-preserving 120x120 padding) and a "
                    "75-feature vector: 7 shape, 18 intensity, 24 GLCM (3 distances x 4 "
                    "angles x 6 properties), 24 LBP (uniform/ROR/var), 12 Sobel gradient, "
                    "20 projection-profile, 8 contour, 10 Zernike, 7 Hu moments. 80/20 split, "
                    "StandardScaler, dual RF+XGBoost importance selection (98% cumulative) and "
                    "optional PCA (98% variance). Trains an Ultra Ensemble (13-base stacking: "
                    "3 RF, 3 SVM, 2 XGB, LightGBM, GB, HistGB, 2 KNN, passthrough, 5-fold, XGB "
                    "meta) and an Advanced GBDT soft-voting ensemble; keeps the better model, "
                    "saves it to best_models_97_160/person_<id>/ with scaler, feature indices "
                    "and performance file, and plots a 4-panel accuracy/AUC summary."
                ),
                "url": "https://colab.research.google.com/drive/1lKv7s1QSZAvN4WRYFFsMImXVpA-T2Dum?usp=sharing",
            },
            {
                "title": "Persian Model — UTSig 115-Person 150-Feature Super Ensemble + Deep Fallback",
                "desc": (
                    "Targets 97%+ on the UTSig dataset with 115 signers and three forgery "
                    "types (Opposite Hand, Simple, Skilled). Enhanced preprocessing: "
                    "median+Gaussian blur, CLAHE (clipLimit=3.0, 8x8 tiles), gamma 0.7, "
                    "combined global Otsu + adaptive Gaussian thresholding, morphological "
                    "close/open, remove_small_objects/holes, aspect-preserving 150x150 "
                    "padding. Extracts a 150-feature vector: geometric + spatial stats, "
                    "signed-log Hu moments, 16 intensity stats, 12 Sobel gradient features, "
                    "20 projection-profile features, contour descriptors (area, perimeter, "
                    "circularity, solidity, extent, hull), texture (LBP + GLCM), 5 Fourier "
                    "magnitude-spectrum stats and 3 chain-code features. Split per signer: "
                    "20 genuine + 2 opposite-hand + 4 skilled + 14 simple train; 7 genuine + "
                    "1 opposite-hand + 2 skilled + 22 simple test. RobustScaler, top-100 "
                    "feature selection by averaged RF + XGB + mutual-information importance. "
                    "Trains a Super Ensemble (12-base StackingClassifier: 2 RF, ExtraTrees, "
                    "2 XGB, 2 LightGBM, calibrated RBF SVM, GradientBoosting, "
                    "HistGradientBoosting, Bagging-RF, AdaBoost; 5-fold, passthrough, XGB "
                    "meta) and an Optimized Voting Ensemble (RF, XGB, LightGBM, calibrated "
                    "SVM with weights 3-3-2-2); if the best ensemble is below 85%, trains a "
                    "5-layer Dense NN (512-256-128-64-32 with BatchNorm/Dropout, Adam, "
                    "EarlyStopping patience 20, 100 epochs) and keeps it only if it wins. "
                    "Saves best model, scaler and selected features per person to "
                    "best_models_97_accuracy/person_<id>/, produces 4-panel confusion-matrix, "
                    "ROC and precision-recall visuals, and reports per-person accuracy/AUC "
                    "plus overall distribution and 97%/95%/90%/85% tier counts."
                ),
                "url": "https://colab.research.google.com/drive/1holbkczCmBJMuVmFAONYCUIR6SAgeSCM?usp=sharing",
            },
            {
                "title": "Bengali Model — BHSig260-Bengali 100-Person 75-Feature Ensemble",
                "desc": (
                    "Mirrors the Hindi pipeline on the BHSig260-Bengali dataset with 100 "
                    "signers and a 97%+ accuracy target. Parses Bengali naming "
                    "(B-S-<id>-G-xx / B-S-<id>-F-xx) to separate genuine and forged files, "
                    "cleans previous runs, and prints a dataset summary. Advanced "
                    "preprocessing (median+Gaussian denoise, CLAHE, gamma, percentile "
                    "contrast stretch, combined Otsu+local Gaussian thresholding, "
                    "remove_small_objects/holes, morphological closing/opening, "
                    "aspect-preserving 120x120 padding) feeds a 75-feature vector: 7 shape, "
                    "18 intensity, 24 GLCM (distances {1,3,5} x angles {0,pi/4,pi/2,3pi/4} x "
                    "6 properties), 24 LBP (uniform/ROR/var histograms), 12 Sobel gradient, "
                    "20 projection-profile, 8 contour, 10 Zernike (degree 8) and 7 "
                    "log-scaled Hu moments. Per-person 80/20 split with graceful handling of "
                    "low-sample signers, StandardScaler, dual RF+XGBoost importance selection "
                    "(98% cumulative) and optional PCA (98% variance) when >30 features "
                    "remain. Trains an Ultra Ensemble (13-base StackingClassifier: 3 RF, "
                    "3 SVM, 2 XGBoost, LightGBM, GradientBoosting, HistGradientBoosting, "
                    "2 KNN; passthrough features, 5-fold CV, XGBoost meta-learner) and an "
                    "Advanced GBDT soft-voting ensemble (GradientBoosting, "
                    "HistGradientBoosting, RF, XGBoost, LightGBM with weights 2-2-3-3-2); "
                    "keeps the higher-accuracy model, saves it to "
                    "best_models_97_Bengali/person_<id>/ with scaler, selected feature "
                    "indices and a performance text file, renders a 4-panel confusion-matrix, "
                    "ROC and precision-recall visual per person, and reports per-person "
                    "accuracy/AUC plus overall distribution and 97%/95%/90%/85% tier counts."
                ),
                "url": "https://colab.research.google.com/drive/1dqxR42k3gNWwlI4O0CQgLY8PC07KMjtT?usp=sharing",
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