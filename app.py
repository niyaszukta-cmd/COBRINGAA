import streamlit as st
import requests
import base64
import time
import io
import json
from PIL import Image

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="COCO BRINGA Studio",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────────────────
# GLOBAL CSS  — Kerala forest luxury aesthetic
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=DM+Sans:wght@300;400;500&display=swap');

:root {
    --forest:   #0F2D1A;
    --gold:     #C8A84B;
    --gold-lt:  #E8D08A;
    --green:    #1A3D2B;
    --mid:      #2E6645;
    --leaf:     #4A9E6B;
    --cream:    #F5F0E8;
    --warm:     #FDF8F0;
    --text:     #1C1C1C;
    --muted:    #6B6B6B;
    --border:   rgba(200,168,75,0.25);
}

html, body, [data-testid="stApp"] {
    background: var(--warm) !important;
    font-family: 'DM Sans', sans-serif !important;
    color: var(--text) !important;
}

/* Hide default streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }
section[data-testid="stSidebar"] { display: none !important; }

/* Remove default padding */
.block-container { padding: 0 !important; max-width: 100% !important; }
.stApp > header { display: none; }

/* Tabs */
[data-testid="stTabs"] > div:first-child {
    background: var(--forest);
    padding: 0 2rem;
    gap: 0;
    border-bottom: 1px solid var(--border);
}
[data-testid="stTab"] {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    color: rgba(245,240,232,0.55) !important;
    padding: 1rem 1.5rem !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    transition: all 0.2s !important;
}
[data-testid="stTab"]:hover { color: var(--gold-lt) !important; }
[data-testid="stTab"][aria-selected="true"] {
    color: var(--gold) !important;
    border-bottom: 2px solid var(--gold) !important;
    background: transparent !important;
}
[data-testid="stTabsContent"] {
    padding: 0 !important;
    background: transparent !important;
}

/* Buttons */
.stButton > button {
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
    font-size: 12px !important;
    border-radius: 2px !important;
    transition: all 0.2s !important;
}
.stButton > button[kind="primary"],
.stButton > button:first-child {
    background: var(--forest) !important;
    color: var(--gold) !important;
    border: 1px solid var(--gold) !important;
    padding: 0.75rem 2rem !important;
}
.stButton > button:hover {
    background: var(--gold) !important;
    color: var(--forest) !important;
    transform: translateY(-1px);
}

/* Selectbox / inputs */
[data-testid="stSelectbox"] > div > div,
[data-testid="stRadio"] label {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    border: 1px dashed var(--border) !important;
    border-radius: 4px !important;
    background: rgba(15,45,26,0.03) !important;
}

/* Success / info boxes */
[data-testid="stAlert"] {
    border-radius: 2px !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* Spinner */
[data-testid="stSpinner"] { color: var(--gold) !important; }

/* Images */
[data-testid="stImage"] img {
    border-radius: 2px;
    box-shadow: 0 4px 24px rgba(15,45,26,0.12);
}

/* Horizontal rule */
hr { border-color: var(--border) !important; }

/* Download button */
[data-testid="stDownloadButton"] button {
    background: transparent !important;
    border: 1px solid var(--border) !important;
    color: var(--muted) !important;
    font-size: 11px !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
}

/* Metric cards */
.metric-card {
    background: var(--forest);
    padding: 1.5rem;
    border: 1px solid var(--border);
    text-align: center;
}
.metric-val { font-family: 'Cormorant Garamond', serif; font-size: 2rem; color: var(--gold); }
.metric-lbl { font-size: 11px; letter-spacing: 2px; text-transform: uppercase; color: rgba(245,240,232,0.6); margin-top: 4px; }

/* Product cards */
.product-card {
    border: 1px solid var(--border);
    padding: 1.5rem;
    background: white;
    transition: all 0.2s;
    cursor: pointer;
}
.product-card:hover {
    border-color: var(--gold);
    box-shadow: 0 8px 32px rgba(200,168,75,0.12);
    transform: translateY(-2px);
}
.product-name { font-family: 'Cormorant Garamond', serif; font-size: 1.4rem; color: var(--forest); margin-bottom: 4px; }
.product-sub { font-size: 11px; letter-spacing: 2px; text-transform: uppercase; color: var(--leaf); margin-bottom: 12px; }
.product-price { font-family: 'DM Sans', sans-serif; font-size: 1.1rem; font-weight: 500; color: var(--forest); }
.product-desc { font-size: 13px; color: var(--muted); line-height: 1.7; margin: 8px 0; }

/* Herb badge */
.herb-badge {
    display: inline-block;
    font-size: 10px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    padding: 3px 10px;
    background: rgba(74,158,107,0.1);
    border: 1px solid rgba(74,158,107,0.3);
    color: var(--mid);
    margin: 2px;
}

/* Section headers */
.section-eyebrow {
    font-size: 10px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 0.5rem;
}
.section-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.8rem;
    font-weight: 300;
    color: var(--forest);
    line-height: 1.2;
    margin-bottom: 1rem;
}
.section-title-light {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.8rem;
    font-weight: 300;
    color: var(--cream);
    line-height: 1.2;
    margin-bottom: 1rem;
}

/* Steps */
.step-num {
    font-family: 'Cormorant Garamond', serif;
    font-size: 3rem;
    color: var(--gold);
    line-height: 1;
    opacity: 0.5;
}
.step-title { font-size: 14px; font-weight: 500; letter-spacing: 1px; text-transform: uppercase; color: var(--forest); margin: 0.5rem 0 0.25rem; }
.step-desc { font-size: 13px; color: var(--muted); line-height: 1.6; }

/* Footer */
.footer {
    background: var(--forest);
    color: rgba(245,240,232,0.5);
    padding: 3rem 4rem;
    font-size: 12px;
    letter-spacing: 1px;
    text-align: center;
    margin-top: 4rem;
}

/* Divider with text */
.divider-text {
    display: flex;
    align-items: center;
    gap: 1rem;
    color: var(--gold);
    font-size: 10px;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin: 2rem 0;
}
.divider-text::before, .divider-text::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
}

/* Try-on result area */
.tryon-result {
    border: 1px solid var(--border);
    padding: 1rem;
    background: white;
    position: relative;
}
.tryon-badge {
    position: absolute;
    top: 1rem;
    left: 1rem;
    background: var(--forest);
    color: var(--gold);
    font-size: 9px;
    letter-spacing: 2px;
    text-transform: uppercase;
    padding: 4px 10px;
}

/* Notice box */
.notice-box {
    background: rgba(200,168,75,0.08);
    border: 1px solid var(--border);
    border-left: 3px solid var(--gold);
    padding: 1rem 1.25rem;
    font-size: 13px;
    color: var(--muted);
    line-height: 1.6;
    margin: 1rem 0;
}
.notice-label {
    font-size: 10px;
    font-weight: 500;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 4px;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# DATA
# ─────────────────────────────────────────────────────────────────────────────
OILS = {
    "Regrowth": {
        "sub": "Hair Regrowth Oil",
        "price": "₹549",
        "claim": "Reactivate. Restore. Regrow.",
        "desc": "Targets dormant follicles with Bhringraj, Ashwagandha, and Rosemary. RCT-proven ingredients.",
        "herbs": ["Bhringraj", "Ashwagandha", "Rosemary", "Pearl Onion", "Neem"],
        "ml": "100ml",
        "colour": "#0F2D1A",
        "dosha": ["Vata", "Kapha"],
    },
    "Growth+": {
        "sub": "Hair Growth Oil",
        "price": "₹449",
        "claim": "Rooted in Kerala. Crowned in length.",
        "desc": "Accelerates growth rate and adds visible thickness. 16 Ayurvedic herbs, Kachiyanna method.",
        "herbs": ["Bhringraj", "Amla", "Curry Leaves", "Hibiscus", "Brahmi"],
        "ml": "100ml",
        "colour": "#0A2616",
        "dosha": ["Vata", "Pitta", "Kapha"],
    },
    "Nidra": {
        "sub": "Sleep-Enhancing Hair Oil",
        "price": "₹499",
        "claim": "Calm the mind. Feed the roots.",
        "desc": "Bedtime scalp ritual with Jatamansi, Brahmi, and Vetiver. Sleep deeper, grow more.",
        "herbs": ["Brahmi", "Ashwagandha", "Jatamansi", "Vetiver", "Shankhapushpi"],
        "ml": "100ml",
        "colour": "#0A0A2D",
        "dosha": ["Pitta"],
    },
    "Kalara": {
        "sub": "Grey Reduction Oil",
        "price": "₹549",
        "claim": "Restore your natural colour, naturally.",
        "desc": "Slows greying over 12 weeks. Neelibhringadi formula with Indigo, Triphala, Black Sesame.",
        "herbs": ["Bhringraj", "Indigo (Neeli)", "Amla", "Black Sesame", "Triphala"],
        "ml": "100ml",
        "colour": "#231003",
        "dosha": ["Pitta"],
    },
    "Tejas": {
        "sub": "Shine & Lustre Oil",
        "price": "₹499",
        "claim": "Every strand, a story of light.",
        "desc": "Seals the cuticle for mirror-like shine and frizz-free smoothness. Argan-infused sesame base.",
        "herbs": ["Bhringraj", "Amla", "Hibiscus", "Rose Petals", "Aloe Vera"],
        "ml": "100ml",
        "colour": "#281902",
        "dosha": ["Vata", "Pitta"],
    },
}

KURTAS = {
    "Vanam Kottam": {
        "sub": "Classic Kerala Kurta",
        "price": "₹1,299",
        "fabric": "Handloom cotton",
        "desc": "The everyday Kerala kurta. Straight cut, mandarin collar, kasavu border. Breathes in the monsoon.",
        "occasions": ["Daily", "Puja", "Office"],
        "garment_prompt": "traditional Kerala kasavu cotton kurta, mandarin collar, off-white handloom fabric, gold border at hem, flat lay product photo, clean white background, high quality",
    },
    "Vanam Manal": {
        "sub": "Linen Kurta",
        "price": "₹1,599",
        "fabric": "Kerala linen",
        "desc": "Premium linen in earth tones. Subtle collar embroidery. For the man who dresses with intention.",
        "occasions": ["Office", "Semi-formal", "Weekend"],
        "garment_prompt": "Kerala linen kurta, natural beige color, minimal thread embroidery at collar, slim fit, flat lay product photo, white background, fashion photography",
    },
    "Vanam Mela": {
        "sub": "Festival Kurta Set",
        "price": "₹2,799",
        "fabric": "Cotton-silk blend",
        "desc": "The Onam kurta. Cotton-silk with a Nehru jacket. Wear it on Thiruvonam morning.",
        "occasions": ["Onam", "Weddings", "Festivals"],
        "garment_prompt": "Kerala festival kurta set, ivory cotton silk kurta with Nehru jacket, gold zari embroidery, traditional Indian ethnic wear, flat lay product photo, white background",
    },
    "Vanam Thira": {
        "sub": "Indo-Western Kurta",
        "price": "₹1,999",
        "fabric": "Linen-cotton blend",
        "desc": "Asymmetric hem, side slits. For the Kerala man who moves between tradition and the world.",
        "occasions": ["Events", "Travel", "Urban"],
        "garment_prompt": "Indo-Western asymmetric kurta, linen cotton blend, deep teal color, side slits, modern ethnic fashion, flat lay product photo, white background, minimal style",
    },
}

DOSHA_OIL_MAP = {
    "Vata": ("Tejas", "Your dry Vata nature needs sealing moisture and grounding warmth."),
    "Pitta": ("Nidra", "Your fiery Pitta needs cooling before sleep — Nidra calms and feeds roots."),
    "Kapha": ("Regrowth", "Your thick Kapha benefits from stimulating, activating Regrowth oil."),
}

DOSHA_COLOURS = {
    "Vata":  ["Off-white", "Deep indigo", "Slate blue", "Charcoal"],
    "Pitta": ["Ivory", "Sage green", "Pale gold", "Sky blue"],
    "Kapha": ["Saffron", "Terracotta", "Warm yellow", "Bright white"],
}


# ─────────────────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def img_to_b64(image_file) -> str:
    """Convert uploaded file or PIL Image to base64 string."""
    if isinstance(image_file, Image.Image):
        buf = io.BytesIO()
        image_file.save(buf, format="JPEG")
        return base64.b64encode(buf.getvalue()).decode()
    if hasattr(image_file, "read"):
        return base64.b64encode(image_file.read()).decode()
    return base64.b64encode(image_file).decode()


def url_to_b64(url: str) -> str:
    resp = requests.get(url, timeout=15)
    return base64.b64encode(resp.content).decode()


def fashn_tryon(model_b64: str, garment_b64: str, category: str = "tops") -> str | None:
    """
    Call FASHN.ai virtual try-on API.
    Returns output image URL or None on failure.
    Requires st.secrets['FASHN_API_KEY']
    """
    api_key = st.secrets.get("FASHN_API_KEY", "DEMO_MODE")

    if api_key == "DEMO_MODE":
        # In demo mode return a placeholder message
        return "DEMO_MODE"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model_image": f"data:image/jpeg;base64,{model_b64}",
        "garment_image": f"data:image/jpeg;base64,{garment_b64}",
        "category": category,
        "flat_lay": False,
        "adjust_hands": True,
        "restore_background": True,
        "restore_clothes": True,
        "cover_feet": False,
        "long_top": True,
    }

    # Submit job
    resp = requests.post("https://api.fashn.ai/v1/run", headers=headers, json=payload, timeout=30)
    if resp.status_code != 200:
        st.error(f"FASHN API error: {resp.status_code} — {resp.text}")
        return None

    pred_id = resp.json().get("id")
    if not pred_id:
        st.error("No prediction ID returned.")
        return None

    # Poll for completion (max 60s)
    for attempt in range(30):
        time.sleep(2)
        status_resp = requests.get(
            f"https://api.fashn.ai/v1/status/{pred_id}",
            headers=headers,
            timeout=15,
        )
        data = status_resp.json()
        status = data.get("status", "")

        if status == "completed":
            outputs = data.get("output", [])
            return outputs[0] if outputs else None
        elif status in ("failed", "error"):
            st.error(f"Try-on failed: {data.get('error', 'Unknown error')}")
            return None

    st.warning("Try-on timed out. Please try again.")
    return None


def build_sd_prompt(fabric, colour, neckline, embroidery, fit, sleeve, occasion=""):
    """Build optimised SD prompt for kurta design generation."""
    fabric_map = {
        "Handloom cotton": "traditional handloom cotton fabric, woven texture",
        "Kerala linen": "premium Kerala linen, natural fiber texture",
        "Cotton-silk blend": "cotton silk blend, subtle sheen",
        "Raw unbleached cotton": "raw unbleached cotton, organic earthy texture",
    }
    colour_map = {
        "Kasavu — off-white with gold border": "off-white kurta with gold kasavu border",
        "Kerala ivory — pure white": "pure ivory white, minimalist",
        "Monsoon teal": "deep teal green, Kerala monsoon color",
        "Earth — warm vetiver brown": "warm earthy brown, vetiver tone",
        "Temple saffron": "deep saffron amber, temple gold",
        "Indigo": "deep indigo blue, traditional dye",
        "Natural undyed": "natural undyed cotton, raw cream color",
    }
    fit_map = {
        "Slim": "slim fit tailoring",
        "Regular": "regular fit, traditional silhouette",
        "Relaxed": "relaxed fit, loose and comfortable",
    }
    sleeve_map = {
        "Full sleeve": "full length sleeves",
        "3/4 sleeve": "three quarter sleeves",
        "Half sleeve": "short half sleeves",
    }

    f = fabric_map.get(fabric, fabric)
    c = colour_map.get(colour, colour)
    fi = fit_map.get(fit, fit)
    sl = sleeve_map.get(sleeve, sleeve)

    prompt = (
        f"traditional Kerala kurta, {c}, {f}, "
        f"{neckline} collar, {embroidery}, {fi}, {sl}, "
        f"flat lay product photography, clean pure white background, "
        f"soft natural lighting, high quality fashion photo, "
        f"no model, no person, just the garment"
    )
    negative = "wrinkled, dirty, worn out, person, model, body, hands, low quality, blurry, watermark"
    return prompt, negative


def generate_design_sd(prompt: str, negative: str) -> str | None:
    """Generate kurta design image via Stable Diffusion API."""
    api_key = st.secrets.get("SD_API_KEY", "DEMO_MODE")

    if api_key == "DEMO_MODE":
        return "DEMO_MODE"

    resp = requests.post(
        "https://stablediffusionapi.com/api/v3/text2img",
        json={
            "key": api_key,
            "prompt": prompt,
            "negative_prompt": negative,
            "width": "512",
            "height": "768",
            "samples": "1",
            "num_inference_steps": "25",
            "guidance_scale": 8.5,
            "safety_checker": "yes",
            "enhance_prompt": "yes",
        },
        timeout=60,
    )
    data = resp.json()
    if data.get("status") == "success":
        return data["output"][0]
    elif data.get("status") == "processing":
        # Poll fetch_url
        fetch_url = data.get("fetch_result")
        if fetch_url:
            for _ in range(20):
                time.sleep(3)
                fr = requests.post(fetch_url, json={"key": api_key}, timeout=15).json()
                if fr.get("status") == "success":
                    return fr["output"][0]
    return None


# ─────────────────────────────────────────────────────────────────────────────
# SHARED HEADER (shown on all tabs)
# ─────────────────────────────────────────────────────────────────────────────
def render_topbar():
    st.markdown("""
    <div style="background:#0F2D1A; padding:1.2rem 3rem; display:flex;
                justify-content:space-between; align-items:center;
                border-bottom:1px solid rgba(200,168,75,0.2);">
        <div>
            <span style="font-family:'Cormorant Garamond',serif; font-size:1.8rem;
                         font-weight:300; color:#C8A84B; letter-spacing:6px;">
                COCO BRINGA
            </span>
            <span style="font-size:9px; letter-spacing:3px; text-transform:uppercase;
                         color:rgba(245,240,232,0.4); margin-left:1rem; vertical-align:middle;">
                KERALA · AYURVEDIC · HANDCRAFTED
            </span>
        </div>
        <div style="font-size:11px; letter-spacing:2px; text-transform:uppercase;
                    color:rgba(245,240,232,0.5);">
            Est. NYZTrade · God's Own Country
        </div>
    </div>
    """, unsafe_allow_html=True)


render_topbar()


# ─────────────────────────────────────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────────────────────────────────────
tab_home, tab_oils, tab_kurtas, tab_studio, tab_tryon, tab_quiz, tab_order = st.tabs([
    "Home",
    "Hair Oils",
    "Kurtas",
    "Design Studio",
    "Virtual Try-On",
    "Hair Quiz",
    "Order",
])


# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 — HOME / LANDING PAGE
# ══════════════════════════════════════════════════════════════════════════════
with tab_home:

    # Hero section
    st.markdown("""
    <div style="background:#0F2D1A; padding:6rem 4rem 5rem; text-align:center;
                border-bottom:1px solid rgba(200,168,75,0.15);">
        <div style="font-size:10px; letter-spacing:4px; text-transform:uppercase;
                    color:rgba(200,168,75,0.7); margin-bottom:1.5rem;">
            Ayurvedic · Kerala · Small Batch
        </div>
        <div style="font-family:'Cormorant Garamond',serif; font-size:4rem;
                    font-weight:300; color:#F5F0E8; line-height:1.15;
                    margin-bottom:1.5rem; max-width:700px; margin-left:auto; margin-right:auto;">
            Rooted in Kerala.<br>
            <em style="color:#C8A84B;">Crafted for living.</em>
        </div>
        <div style="font-size:14px; color:rgba(245,240,232,0.6); line-height:1.8;
                    max-width:480px; margin:0 auto 2.5rem;">
            Handcrafted Ayurvedic hair oils & Kerala kurtas.
            No chemicals. No factories. No shortcuts.
            Made the old way, in God's Own Country.
        </div>
        <div style="display:flex; gap:1rem; justify-content:center; flex-wrap:wrap;">
            <span style="background:transparent; border:1px solid #C8A84B; color:#C8A84B;
                         font-size:11px; letter-spacing:2px; text-transform:uppercase;
                         padding:0.75rem 2rem; cursor:pointer;">
                Explore Oils
            </span>
            <span style="background:#C8A84B; border:1px solid #C8A84B; color:#0F2D1A;
                         font-size:11px; letter-spacing:2px; text-transform:uppercase;
                         padding:0.75rem 2rem; cursor:pointer; font-weight:500;">
                Try On a Kurta →
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Metrics bar
    st.markdown("<div style='height:2rem'></div>", unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    for col, val, lbl in zip(
        [m1, m2, m3, m4],
        ["16", "5", "0", "100%"],
        ["Ayurvedic herbs", "Product variants", "Synthetic chemicals", "Kerala origin"],
    ):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-val">{val}</div>
                <div class="metric-lbl">{lbl}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:3rem'></div>", unsafe_allow_html=True)

    # Brand story
    col_l, col_r = st.columns([3, 2], gap="large")
    with col_l:
        st.markdown("""
        <div style="padding:2rem 2rem 2rem 3rem;">
            <div class="section-eyebrow">Our story</div>
            <div class="section-title">From Kerala's forests to your finest moments</div>
            <p style="font-size:14px; color:#6B6B6B; line-height:1.9; margin-bottom:1rem;">
                COCO BRINGA began in a Kerala kitchen — an iron kadai, vetiver roots soaking
                overnight, the scent of bhringraj warming in cold-pressed coconut oil.
                The Kachiyanna method: cook on low flame until the sizzling stops completely.
                Silence means the herbs have fully given themselves to the oil.
            </p>
            <p style="font-size:14px; color:#6B6B6B; line-height:1.9; margin-bottom:1.5rem;">
                We added kurtas because the man who cares about what goes on his scalp
                also cares about what goes on his body. Both made slowly. Both from Kerala's earth.
            </p>
            <div style="font-family:'Cormorant Garamond',serif; font-size:1.3rem;
                        font-style:italic; color:#C8A84B; padding-left:1rem;
                        border-left:2px solid rgba(200,168,75,0.4);">
                "Small batch because we refuse to add the chemicals that would let us make more."
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col_r:
        st.markdown("""
        <div style="background:#0F2D1A; padding:2.5rem; height:100%;
                    border:1px solid rgba(200,168,75,0.2);">
            <div style="font-size:10px; letter-spacing:3px; text-transform:uppercase;
                        color:rgba(200,168,75,0.7); margin-bottom:1.5rem;">
                The Kachiyanna method
            </div>
            <div style="display:flex; flex-direction:column; gap:1.25rem;">
        """, unsafe_allow_html=True)

        for step, title, desc in [
            ("01", "Soak overnight", "Vetiver and nannari roots release cooling compounds"),
            ("02", "Blend wet herbs", "Onion, hibiscus, curry leaves, aloe — fine paste"),
            ("03", "Low flame infusion", "All herbs in cold-pressed oils, never above 100°C"),
            ("04", "The silent moment", "When sizzling stops — herbs have fully infused"),
            ("05", "Cool & bottle", "Vitamin E + rosemary extract added cold. Amber glass only"),
        ]:
            st.markdown(f"""
            <div style="display:flex; gap:1rem; align-items:flex-start;">
                <div style="font-family:'Cormorant Garamond',serif; font-size:1.5rem;
                            color:rgba(200,168,75,0.4); min-width:2rem; line-height:1;">{step}</div>
                <div>
                    <div style="font-size:12px; font-weight:500; letter-spacing:1px;
                                text-transform:uppercase; color:#C8A84B; margin-bottom:2px;">{title}</div>
                    <div style="font-size:12px; color:rgba(245,240,232,0.5); line-height:1.6;">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div></div>", unsafe_allow_html=True)

    st.markdown("<div style='height:3rem'></div>", unsafe_allow_html=True)

    # How the studio works
    st.markdown("""
    <div style="text-align:center; margin-bottom:2rem;">
        <div class="section-eyebrow">Virtual try-on studio</div>
        <div class="section-title">Design it. See it on you. Order it.</div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    for col, num, title, desc in zip(
        [c1, c2, c3, c4],
        ["01", "02", "03", "04"],
        ["Pick your style", "Customise the design", "Upload your photo", "See yourself in it"],
        [
            "Choose fabric, colour, neckline, and embroidery from Kerala tradition.",
            "Refine with natural language. 'More traditional.' 'Darker border.'",
            "Any clear full-body photo. We do not store your images.",
            "FASHN.ai dresses you in your design in ~15 seconds.",
        ],
    ):
        with col:
            st.markdown(f"""
            <div style="padding:1.5rem; border:1px solid rgba(200,168,75,0.15); text-align:center;">
                <div class="step-num">{num}</div>
                <div class="step-title">{title}</div>
                <div class="step-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:3rem'></div>", unsafe_allow_html=True)

    # Preservation callout
    st.markdown("""
    <div style="background:#0F2D1A; padding:3rem 4rem; text-align:center;
                border-top:1px solid rgba(200,168,75,0.15);
                border-bottom:1px solid rgba(200,168,75,0.15);">
        <div style="font-size:10px; letter-spacing:3px; text-transform:uppercase;
                    color:rgba(200,168,75,0.7); margin-bottom:1rem;">
            Why our shelf life is only 5 months
        </div>
        <div style="font-family:'Cormorant Garamond',serif; font-size:2rem;
                    font-weight:300; color:#F5F0E8; margin-bottom:1rem; max-width:600px; margin:0 auto 1rem;">
            "Short shelf life = real ingredients"
        </div>
        <div style="font-size:13px; color:rgba(245,240,232,0.55); max-width:520px; margin:0 auto;
                    line-height:1.8;">
            Big brands achieve 24-month shelf life with BHT, BHA, and parabens.
            COCO BRINGA uses Vitamin E, Rosemary extract, and Neem.
            We ship in small batches. Every bottle has a made-on date.
            <br><strong style="color:#C8A84B;">No chemicals. Just an honest expiry.</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <div class="footer">
        <div style="font-family:'Cormorant Garamond',serif; font-size:1.5rem;
                    color:rgba(245,240,232,0.4); letter-spacing:4px; margin-bottom:1rem;">
            COCO BRINGA
        </div>
        <div>NYZTrade Financial Solutions · Kerala, India · @nyztrade · @cocobringa</div>
        <div style="margin-top:0.5rem; color:rgba(245,240,232,0.3);">
            No parabens · No BHT/BHA · No SLS · No synthetic fragrance · 100% natural
        </div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 — HAIR OILS
# ══════════════════════════════════════════════════════════════════════════════
with tab_oils:
    st.markdown("""
    <div style="padding:3rem 3rem 2rem;">
        <div class="section-eyebrow">The collection</div>
        <div class="section-title">Five oils. Five intentions.</div>
        <p style="font-size:14px; color:#6B6B6B; max-width:520px; line-height:1.8;">
            Each variant targets a specific hair concern using a distinct combination
            of Bhringraj with 7–8 supporting herbs. All made in 100ml amber glass.
            All naturally preserved. All made fresh in small batches in Kerala.
        </p>
    </div>
    """, unsafe_allow_html=True)

    for i, (name, oil) in enumerate(OILS.items()):
        if i % 2 == 0:
            cols = st.columns([1, 1])

        with cols[i % 2]:
            st.markdown(f"""
            <div class="product-card" style="border-top:3px solid {oil['colour']}; margin:0.5rem;">
                <div style="font-size:9px; letter-spacing:3px; text-transform:uppercase;
                            color:rgba(200,168,75,0.8); margin-bottom:4px;">
                    COCO BRINGA
                </div>
                <div class="product-name">{name}</div>
                <div class="product-sub">{oil['sub']}</div>
                <div style="font-family:'Cormorant Garamond',serif; font-size:1.1rem;
                            font-style:italic; color:#6B6B6B; margin-bottom:12px;">
                    {oil['claim']}
                </div>
                <div class="product-desc">{oil['desc']}</div>
                <div style="margin:12px 0;">
                    {''.join(f'<span class="herb-badge">{h}</span>' for h in oil['herbs'])}
                </div>
                <div style="display:flex; justify-content:space-between; align-items:center;
                            margin-top:1rem; padding-top:1rem;
                            border-top:1px solid rgba(200,168,75,0.15);">
                    <div>
                        <div class="product-price">{oil['price']}</div>
                        <div style="font-size:11px; color:#9B9B9B;">{oil['ml']} · Amber glass</div>
                    </div>
                    <div style="font-size:10px; letter-spacing:2px; text-transform:uppercase;
                                color:#C8A84B;">
                        Small batch ✦
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:2rem'></div>", unsafe_allow_html=True)

    # Natural preservation callout
    st.markdown("""
    <div style="background:#0F2D1A; margin:1rem 3rem; padding:2rem;
                border:1px solid rgba(200,168,75,0.2);">
        <div style="font-size:10px; letter-spacing:3px; text-transform:uppercase;
                    color:rgba(200,168,75,0.7); margin-bottom:0.75rem;">
            Natural preservation system
        </div>
        <div style="display:flex; gap:3rem; flex-wrap:wrap;">
            <div>
                <div style="color:#C8A84B; font-size:13px; font-weight:500;">Vitamin E (Tocopherol)</div>
                <div style="color:rgba(245,240,232,0.5); font-size:12px;">0.5% · antioxidant chain-breaker</div>
            </div>
            <div>
                <div style="color:#C8A84B; font-size:13px; font-weight:500;">Rosemary Extract (ROE)</div>
                <div style="color:rgba(245,240,232,0.5); font-size:12px;">0.8% · carnosic + rosmarinic acid</div>
            </div>
            <div>
                <div style="color:#C8A84B; font-size:13px; font-weight:500;">Cold-pressed Neem Oil</div>
                <div style="color:rgba(245,240,232,0.5); font-size:12px;">2% · antimicrobial · nimbin</div>
            </div>
            <div>
                <div style="color:#C8A84B; font-size:13px; font-weight:500;">Shelf life</div>
                <div style="color:rgba(245,240,232,0.5); font-size:12px;">5–6 months room temp · 12 months fridge</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 — KURTAS
# ══════════════════════════════════════════════════════════════════════════════
with tab_kurtas:
    st.markdown("""
    <div style="padding:3rem 3rem 2rem;">
        <div class="section-eyebrow">Kerala weaves</div>
        <div class="section-title">Woven from the same earth<br>as your oil.</div>
        <p style="font-size:14px; color:#6B6B6B; max-width:540px; line-height:1.8;">
            Small-batch kurtas sourced from Kerala's master handloom weavers in Balaramapuram
            and Chendamangalam. The same philosophy as COCO BRINGA: made slowly, without shortcuts,
            in God's Own Country.
        </p>
    </div>
    """, unsafe_allow_html=True)

    for i, (name, kurta) in enumerate(KURTAS.items()):
        if i % 2 == 0:
            cols = st.columns(2, gap="medium")
        with cols[i % 2]:
            st.markdown(f"""
            <div class="product-card" style="margin:0.5rem 1rem;">
                <div style="background:#0F2D1A; margin:-1.5rem -1.5rem 1.5rem; padding:2rem 1.5rem;">
                    <div style="font-size:9px; letter-spacing:3px; text-transform:uppercase;
                                color:rgba(200,168,75,0.6); margin-bottom:4px;">
                        VANAM WEAVES
                    </div>
                    <div class="product-name" style="color:#F5F0E8;">{name}</div>
                    <div class="product-sub" style="color:#4A9E6B;">{kurta['sub']}</div>
                </div>
                <div class="product-desc">{kurta['desc']}</div>
                <div style="font-size:12px; color:#9B9B9B; margin:8px 0;">
                    <strong style="color:#6B6B6B;">Fabric:</strong> {kurta['fabric']}
                </div>
                <div style="margin:8px 0;">
                    {''.join(f'<span class="herb-badge" style="background:rgba(15,45,26,0.06); border-color:rgba(15,45,26,0.2); color:#1A3D2B;">{o}</span>' for o in kurta['occasions'])}
                </div>
                <div style="display:flex; justify-content:space-between; align-items:center;
                            margin-top:1rem; padding-top:1rem;
                            border-top:1px solid rgba(200,168,75,0.15);">
                    <div class="product-price">{kurta['price']}</div>
                    <div style="font-size:10px; letter-spacing:2px; text-transform:uppercase;
                                color:#C8A84B;">Handloom ✦</div>
                </div>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 4 — DESIGN STUDIO
# ══════════════════════════════════════════════════════════════════════════════
with tab_studio:
    st.markdown("""
    <div style="padding:2rem 3rem 1rem;">
        <div class="section-eyebrow">AI Design Studio</div>
        <div class="section-title">Design your own<br>COCO BRINGA kurta.</div>
        <p style="font-size:14px; color:#6B6B6B; max-width:480px; line-height:1.8;">
            Choose your preferences below. Our AI generates a product-style kurta image
            from your selections. Refine it with natural language. Then try it on yourself
            in the next tab.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_controls, col_preview = st.columns([1, 1], gap="large")

    with col_controls:
        st.markdown("<div style='padding:0 1rem;'>", unsafe_allow_html=True)

        fabric = st.selectbox("Fabric", [
            "Handloom cotton",
            "Kerala linen",
            "Cotton-silk blend",
            "Raw unbleached cotton",
        ])
        colour = st.selectbox("Colour", [
            "Kasavu — off-white with gold border",
            "Kerala ivory — pure white",
            "Monsoon teal",
            "Earth — warm vetiver brown",
            "Temple saffron",
            "Indigo",
            "Natural undyed",
        ])
        neckline = st.selectbox("Neckline", [
            "Mandarin / Chinese collar",
            "Bandhgala (closed)",
            "V-neck",
            "Round neck",
        ])
        embroidery = st.selectbox("Border / Embroidery", [
            "None — minimalist",
            "Kasavu gold border at hem",
            "Kasavu gold border, collar and hem",
            "Traditional Kerala motif yoke",
            "Subtle thread work at collar",
        ])

        fit_col, sleeve_col = st.columns(2)
        with fit_col:
            fit = st.radio("Fit", ["Slim", "Regular", "Relaxed"])
        with sleeve_col:
            sleeve = st.radio("Sleeve", ["Full sleeve", "3/4 sleeve", "Half sleeve"])

        st.markdown("</div>", unsafe_allow_html=True)

        generate_btn = st.button("Generate My Kurta 🌿", use_container_width=True)

    with col_preview:
        st.markdown("""
        <div style="padding:0 1rem;">
            <div style="font-size:10px; letter-spacing:3px; text-transform:uppercase;
                        color:#C8A84B; margin-bottom:1rem;">
                Your design
            </div>
        """, unsafe_allow_html=True)

        if generate_btn:
            prompt, negative = build_sd_prompt(fabric, colour, neckline, embroidery, fit, sleeve)
            st.session_state["studio_prompt"] = prompt
            st.session_state["studio_fabric"] = fabric
            st.session_state["studio_colour"] = colour

            with st.spinner("Generating your kurta design... (~5 seconds)"):
                result = generate_design_sd(prompt, negative)

            if result == "DEMO_MODE":
                st.markdown("""
                <div class="notice-box">
                    <div class="notice-label">Demo mode — API key not configured</div>
                    In live mode, the SD API generates a product photo of your exact design.
                    Add SD_API_KEY to st.secrets to activate.
                    <br><br>
                    <strong>Your prompt would be:</strong><br>
                    <em style="font-size:12px;">
                """, unsafe_allow_html=True)
                st.code(prompt, language=None)
                st.markdown("</em></div>", unsafe_allow_html=True)
                st.session_state["studio_design_url"] = "DEMO"
            elif result:
                st.session_state["studio_design_url"] = result
                st.image(result, caption=f"{fabric} · {colour}", use_container_width=True)
            else:
                st.error("Generation failed. Please try again.")

        elif "studio_design_url" in st.session_state:
            if st.session_state["studio_design_url"] != "DEMO":
                st.image(st.session_state["studio_design_url"],
                         caption="Your COCO BRINGA design", use_container_width=True)

        # Refinement
        if "studio_design_url" in st.session_state:
            st.markdown("<div style='margin-top:1rem;'>", unsafe_allow_html=True)
            nudge = st.text_input(
                "Refine with natural language",
                placeholder="e.g. more traditional, add flower motif, darker border",
            )
            if nudge and st.button("Refine design →"):
                old_prompt = st.session_state.get("studio_prompt", "")
                refined_prompt = f"{old_prompt}, {nudge}, refined traditional Kerala kurta"
                with st.spinner("Refining..."):
                    refined = generate_design_sd(refined_prompt, "low quality, blurry, person")
                if refined and refined != "DEMO_MODE":
                    st.session_state["studio_design_url"] = refined
                    st.rerun()

            if st.session_state.get("studio_design_url") != "DEMO":
                st.info("Happy with this design? Head to **Virtual Try-On** to see it on you →")
            st.markdown("</div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 5 — VIRTUAL TRY-ON
# ══════════════════════════════════════════════════════════════════════════════
with tab_tryon:
    st.markdown("""
    <div style="padding:2rem 3rem 1rem;">
        <div class="section-eyebrow">Virtual Try-On — powered by FASHN.ai</div>
        <div class="section-title">See yourself in your<br>COCO BRINGA kurta.</div>
    </div>
    """, unsafe_allow_html=True)

    col_inputs, col_result = st.columns([1, 1], gap="large")

    with col_inputs:
        st.markdown("<div style='padding:0 1rem;'>", unsafe_allow_html=True)

        # Photo tips
        st.markdown("""
        <div class="notice-box">
            <div class="notice-label">For best results</div>
            Full body photo · Standing · Neutral background
            · Arms slightly away from body · Good lighting
        </div>
        """, unsafe_allow_html=True)

        person_photo = st.file_uploader(
            "Upload your photo",
            type=["jpg", "jpeg", "png"],
            key="tryon_person",
        )

        st.markdown("<div style='margin-top:1.5rem;'>", unsafe_allow_html=True)
        st.markdown("""
        <div style="font-size:10px; letter-spacing:3px; text-transform:uppercase;
                    color:#C8A84B; margin-bottom:0.75rem;">
            Choose kurta to try on
        </div>
        """, unsafe_allow_html=True)

        use_studio = False
        if "studio_design_url" in st.session_state and st.session_state.get("studio_design_url") != "DEMO":
            use_studio = st.toggle("Use my Design Studio creation", value=True)

        if not use_studio:
            kurta_choice = st.selectbox("Or choose from our collection", list(KURTAS.keys()))
        else:
            kurta_choice = None
            st.markdown("""
            <div style="font-size:12px; color:#4A9E6B;">
                ✓ Using your custom Design Studio kurta
            </div>
            """, unsafe_allow_html=True)

        # Free tier notice
        st.markdown("""
        <div class="notice-box" style="margin-top:1rem;">
            <div class="notice-label">Free tier</div>
            3 free try-ons per session. After that, WhatsApp us and we'll run more for you personally.
        </div>
        """, unsafe_allow_html=True)

        tryon_count = st.session_state.get("tryon_count", 0)

        if tryon_count >= 3:
            st.warning("You've used your 3 free try-ons for this session.")
            st.markdown("""
            <a href="https://wa.me/919XXXXXXXXX?text=Hi! I want more try-ons on COCO BRINGA Studio"
               target="_blank">
                <div style="background:#25D366; color:white; padding:0.75rem 1.5rem;
                            text-align:center; font-size:13px; font-weight:500;
                            letter-spacing:1px; cursor:pointer; margin-top:1rem;">
                    📲 WhatsApp for more try-ons
                </div>
            </a>
            """, unsafe_allow_html=True)
        else:
            remaining = 3 - tryon_count
            st.caption(f"{remaining} free try-on{'s' if remaining != 1 else ''} remaining this session")
            tryon_btn = st.button("Try It On 👕", use_container_width=True)
        st.markdown("</div></div>", unsafe_allow_html=True)

    with col_result:
        st.markdown("<div style='padding:0 1rem;'>", unsafe_allow_html=True)

        if tryon_count < 3 and person_photo and "tryon_btn" in dir() and tryon_btn:
            st.session_state["tryon_count"] = tryon_count + 1

            # Prepare person image
            person_img = Image.open(person_photo).convert("RGB")
            person_b64 = img_to_b64(person_img)

            # Prepare garment image
            if use_studio and st.session_state.get("studio_design_url") not in [None, "DEMO"]:
                garment_b64 = url_to_b64(st.session_state["studio_design_url"])
            else:
                kname = kurta_choice or list(KURTAS.keys())[0]
                kdata = KURTAS[kname]
                garment_b64 = "PLACEHOLDER"  # In live: fetch from storage by kurta name

            with st.spinner("FASHN.ai is dressing you... (~15 seconds)"):
                result_url = fashn_tryon(person_b64, garment_b64)

            if result_url == "DEMO_MODE":
                # Show person photo as placeholder with explanation
                st.image(person_img, caption="Your photo (try-on requires FASHN_API_KEY)", use_container_width=True)
                st.markdown("""
                <div class="notice-box">
                    <div class="notice-label">Demo mode</div>
                    In live mode with FASHN_API_KEY configured, you would see yourself
                    wearing the selected kurta here. The FASHN.ai API takes your photo
                    + the garment image and generates a photorealistic try-on in ~11 seconds.
                </div>
                """, unsafe_allow_html=True)
                st.session_state["tryon_result"] = "DEMO"

            elif result_url:
                st.session_state["tryon_result"] = result_url
                st.markdown("""
                <div class="tryon-result">
                    <div class="tryon-badge">COCO BRINGA</div>
                """, unsafe_allow_html=True)
                st.image(result_url, caption="You in COCO BRINGA", use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)

                st.download_button(
                    "Download your look 📸",
                    data=requests.get(result_url).content,
                    file_name="my_coco_bringa_look.jpg",
                    mime="image/jpeg",
                )

        # Show previous result if exists
        elif "tryon_result" in st.session_state and st.session_state["tryon_result"] != "DEMO":
            st.image(st.session_state["tryon_result"],
                     caption="Your COCO BRINGA look", use_container_width=True)
        else:
            st.markdown("""
            <div style="border:1px dashed rgba(200,168,75,0.3); padding:4rem 2rem;
                        text-align:center;">
                <div style="font-size:3rem; margin-bottom:1rem; opacity:0.3;">👕</div>
                <div style="font-size:13px; color:#9B9B9B; line-height:1.7;">
                    Upload your photo and select a kurta<br>
                    to see yourself wearing it.
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Hair oil cross-sell
        st.markdown("<div style='margin-top:2rem;'>", unsafe_allow_html=True)
        st.markdown("""
        <div style="background:#0F2D1A; padding:1.5rem;
                    border:1px solid rgba(200,168,75,0.2);">
            <div style="font-size:9px; letter-spacing:3px; text-transform:uppercase;
                        color:rgba(200,168,75,0.7); margin-bottom:0.5rem;">
                Complete your look
            </div>
            <div style="font-family:'Cormorant Garamond',serif; font-size:1.2rem;
                        color:#F5F0E8; margin-bottom:0.5rem;">
                Your kurta is ready.<br>Your hair should match.
            </div>
            <div style="font-size:12px; color:rgba(245,240,232,0.5); line-height:1.7;">
                Take our 2-minute Hair Quiz to find your COCO BRINGA oil.
                Oil the night before your event. Arrive with hair that speaks.
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 6 — HAIR QUIZ
# ══════════════════════════════════════════════════════════════════════════════
with tab_quiz:
    st.markdown("""
    <div style="padding:2rem 3rem 1rem;">
        <div class="section-eyebrow">The hair dosha quiz</div>
        <div class="section-title">Find your COCO BRINGA oil.</div>
        <p style="font-size:14px; color:#6B6B6B; max-width:480px; line-height:1.8;">
            5 questions. Ayurvedic insight. A personalised oil recommendation
            and a Kerala colour palette matched to your dosha.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_q, col_r = st.columns([3, 2], gap="large")

    with col_q:
        st.markdown("<div style='padding:0 1rem;'>", unsafe_allow_html=True)

        q1 = st.radio("How does your scalp feel most days?", [
            "Dry, flaky, tight — especially in winter",
            "Oily by midday, sometimes itchy",
            "Normal to oily, thick and heavy",
        ])
        q2 = st.radio("Your hair texture is:", [
            "Fine, dry, frizzy — breaks easily",
            "Medium, straight, slight oiliness at roots",
            "Thick, wavy, dense — takes long to dry",
        ])
        q3 = st.radio("When do you lose the most hair?", [
            "During stress, travel, seasonal changes",
            "When diet is poor or I'm overheated",
            "Not much — but growth is very slow",
        ])
        q4 = st.radio("Describe your general energy:", [
            "Variable — active bursts, then tired",
            "Intense, driven, sometimes overheated",
            "Steady, calm, but sometimes sluggish",
        ])
        q5 = st.radio("My biggest hair concern is:", [
            "Dryness, breakage, slow growth",
            "Premature greying, heat sensitivity",
            "Slow growth, heaviness, buildup",
        ])

        quiz_submit = st.button("Reveal my dosha →", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_r:
        if quiz_submit:
            # Score dosha
            scores = {"Vata": 0, "Pitta": 0, "Kapha": 0}
            vata_answers = [0, 0, 0, 0, 0]
            pitta_answers = [1, 1, 1, 1, 1]
            kapha_answers = [2, 2, 2, 2, 2]

            for i, (q, va, pa, ka) in enumerate(zip(
                [q1, q2, q3, q4, q5],
                ["Dry, flaky, tight — especially in winter",
                 "Fine, dry, frizzy — breaks easily",
                 "During stress, travel, seasonal changes",
                 "Variable — active bursts, then tired",
                 "Dryness, breakage, slow growth"],
                ["Oily by midday, sometimes itchy",
                 "Medium, straight, slight oiliness at roots",
                 "When diet is poor or I'm overheated",
                 "Intense, driven, sometimes overheated",
                 "Premature greying, heat sensitivity"],
                ["Normal to oily, thick and heavy",
                 "Thick, wavy, dense — takes long to dry",
                 "Not much — but growth is very slow",
                 "Steady, calm, but sometimes sluggish",
                 "Slow growth, heaviness, buildup"],
            )):
                if q == va:
                    scores["Vata"] += 1
                elif q == pa:
                    scores["Pitta"] += 1
                else:
                    scores["Kapha"] += 1

            dosha = max(scores, key=scores.get)
            st.session_state["user_dosha"] = dosha
            oil_name, oil_reason = DOSHA_OIL_MAP[dosha]
            oil_data = OILS[oil_name]
            palette = DOSHA_COLOURS[dosha]
            kurta_recs = [
                k for k, v in KURTAS.items()
                if dosha in ["Vata", "Pitta", "Kapha"]
            ][:2]

            st.markdown(f"""
            <div style="background:#0F2D1A; padding:2rem; border:1px solid rgba(200,168,75,0.3);">
                <div style="font-size:9px; letter-spacing:3px; text-transform:uppercase;
                            color:rgba(200,168,75,0.6); margin-bottom:4px;">
                    Your dosha
                </div>
                <div style="font-family:'Cormorant Garamond',serif; font-size:3rem;
                            color:#C8A84B; line-height:1; margin-bottom:0.5rem;">
                    {dosha}
                </div>
                <div style="font-size:13px; color:rgba(245,240,232,0.6); line-height:1.7;
                            margin-bottom:1.5rem;">
                    {oil_reason}
                </div>

                <div style="border-top:1px solid rgba(200,168,75,0.2); padding-top:1.5rem;">
                    <div style="font-size:9px; letter-spacing:3px; text-transform:uppercase;
                                color:rgba(200,168,75,0.6); margin-bottom:8px;">
                        Your oil
                    </div>
                    <div style="font-family:'Cormorant Garamond',serif; font-size:1.5rem;
                                color:#F5F0E8; margin-bottom:4px;">
                        COCO BRINGA {oil_name}
                    </div>
                    <div style="font-size:12px; color:rgba(245,240,232,0.5); margin-bottom:8px;">
                        {oil_data['sub']} · {oil_data['price']}
                    </div>
                    <div style="font-size:13px; color:rgba(245,240,232,0.6); line-height:1.7;">
                        {oil_data['desc']}
                    </div>
                </div>

                <div style="border-top:1px solid rgba(200,168,75,0.2); padding-top:1.5rem; margin-top:1.5rem;">
                    <div style="font-size:9px; letter-spacing:3px; text-transform:uppercase;
                                color:rgba(200,168,75,0.6); margin-bottom:8px;">
                        Your Kerala colour palette
                    </div>
                    <div style="display:flex; gap:8px;">
                        {''.join(f'<div style="flex:1; background:rgba(245,240,232,0.1); padding:8px 4px; text-align:center; font-size:10px; color:rgba(245,240,232,0.6); letter-spacing:1px; border:1px solid rgba(200,168,75,0.15);">{c}</div>' for c in palette)}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            wa_msg = f"Hi! I took the COCO BRINGA hair quiz. My dosha is {dosha}. I want COCO BRINGA {oil_name} ({oil_data['price']})"
            st.markdown(f"""
            <a href="https://wa.me/919XXXXXXXXX?text={wa_msg.replace(' ', '%20')}" target="_blank">
                <div style="background:#25D366; color:white; padding:0.75rem;
                            text-align:center; font-size:12px; font-weight:500;
                            letter-spacing:1.5px; text-transform:uppercase;
                            margin-top:1rem; cursor:pointer;">
                    📲 Order {oil_name} on WhatsApp
                </div>
            </a>
            """, unsafe_allow_html=True)

        else:
            st.markdown("""
            <div style="border:1px dashed rgba(200,168,75,0.3); padding:3rem;
                        text-align:center; margin:0 1rem;">
                <div style="font-size:2rem; margin-bottom:1rem; opacity:0.3;">🌿</div>
                <div style="font-size:13px; color:#9B9B9B;">
                    Answer the questions to reveal your<br>Ayurvedic hair dosha.
                </div>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 7 — ORDER
# ══════════════════════════════════════════════════════════════════════════════
with tab_order:
    st.markdown("""
    <div style="padding:2rem 3rem 1rem;">
        <div class="section-eyebrow">Place your order</div>
        <div class="section-title">Pre-paid only.<br>Small batch. Fresh made.</div>
        <p style="font-size:14px; color:#6B6B6B; max-width:500px; line-height:1.8;">
            We dispatch every Tuesday and Friday. Order by Monday 6pm for Tuesday dispatch.
            Pre-paid via GPay/UPI only — no COD. Every bottle is batch-dated.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_form, col_summary = st.columns([3, 2], gap="large")

    with col_form:
        st.markdown("<div style='padding:0 1rem;'>", unsafe_allow_html=True)

        st.markdown("""
        <div style="font-size:10px; letter-spacing:3px; text-transform:uppercase;
                    color:#C8A84B; margin-bottom:1rem;">
            Your details
        </div>
        """, unsafe_allow_html=True)

        name = st.text_input("Name", placeholder="Your name")
        phone = st.text_input("WhatsApp number", placeholder="+91 XXXXX XXXXX")
        city = st.text_input("City / Town", placeholder="Tirur, Kerala")
        pincode = st.text_input("Pincode", placeholder="676101")

        st.markdown("""
        <div style="font-size:10px; letter-spacing:3px; text-transform:uppercase;
                    color:#C8A84B; margin:1.5rem 0 1rem;">
            Your order
        </div>
        """, unsafe_allow_html=True)

        oil_order = st.multiselect(
            "Hair oils",
            [f"{k} ({v['price']})" for k, v in OILS.items()],
            default=[f"Growth+ (₹449)"] if "user_dosha" not in st.session_state else [
                f"{DOSHA_OIL_MAP[st.session_state.get('user_dosha', 'Vata')][0]} ({OILS[DOSHA_OIL_MAP[st.session_state.get('user_dosha', 'Vata')][0]]['price']})"
            ]
        )

        kurta_order = st.multiselect(
            "Kurtas",
            [f"{k} ({v['price']})" for k, v in KURTAS.items()],
        )

        if kurta_order:
            size = st.select_slider(
                "Kurta size",
                options=["S", "M", "L", "XL", "XXL"],
                value="L",
            )

        gift = st.checkbox("This is a gift — include handwritten card (+₹0)")
        if gift:
            gift_msg = st.text_area("Gift message (we'll handwrite it)", max_chars=120)

        notes = st.text_area("Any notes", placeholder="e.g. Leave at gate · Call before delivery")

        # Calculate total
        total = 0
        for item in oil_order:
            price_str = item.split("(")[1].replace(")", "").replace("₹", "")
            total += int(price_str)
        for item in kurta_order:
            price_str = item.split("(")[1].replace(")", "").replace("₹", "")
            total += int(price_str)

        if total >= 599:
            st.success(f"Total: ₹{total} — Free shipping ✓")
        elif total > 0:
            st.info(f"Total: ₹{total} + ₹60 shipping. Add ₹{599 - total} more for free shipping.")

        st.markdown("</div>", unsafe_allow_html=True)

        # Build WhatsApp message
        if st.button("Send Order on WhatsApp 📲", use_container_width=True):
            if not name or not phone:
                st.error("Please enter your name and WhatsApp number.")
            elif not oil_order and not kurta_order:
                st.error("Please select at least one product.")
            else:
                order_items = "\n".join([f"  - {i}" for i in oil_order + kurta_order])
                size_line = f"\nSize: {size}" if kurta_order and "size" in dir() else ""
                gift_line = f"\nGift message: {gift_msg}" if gift and "gift_msg" in dir() else ""
                notes_line = f"\nNotes: {notes}" if notes else ""

                wa_msg = (
                    f"Hi COCO BRINGA! I'd like to place an order.\n\n"
                    f"Name: {name}\n"
                    f"City: {city or 'Not specified'}, {pincode or ''}\n\n"
                    f"ORDER:\n{order_items}"
                    f"{size_line}"
                    f"{gift_line}"
                    f"{notes_line}\n\n"
                    f"Total: ₹{total}\n"
                    f"I'll pay via GPay/UPI."
                ).replace("\n", "%0A").replace(" ", "%20")

                st.markdown(f"""
                <a href="https://wa.me/919XXXXXXXXX?text={wa_msg}" target="_blank">
                    <div style="background:#25D366; color:white; padding:1rem;
                                text-align:center; font-size:13px; font-weight:500;
                                letter-spacing:1.5px; text-transform:uppercase;
                                margin-top:1rem; cursor:pointer;">
                        ✓ Tap to open in WhatsApp →
                    </div>
                </a>
                """, unsafe_allow_html=True)

                st.balloons()

    with col_summary:
        st.markdown("""
        <div style="padding:0 1rem;">
            <div style="background:#0F2D1A; padding:2rem; border:1px solid rgba(200,168,75,0.2);">
                <div style="font-size:9px; letter-spacing:3px; text-transform:uppercase;
                            color:rgba(200,168,75,0.6); margin-bottom:1rem;">
                    Dispatch schedule
                </div>
        """, unsafe_allow_html=True)

        for day, cutoff, note in [
            ("Tuesday dispatch", "Order by Mon 6pm", "Most common"),
            ("Friday dispatch", "Order by Thu 6pm", ""),
        ]:
            st.markdown(f"""
            <div style="display:flex; justify-content:space-between; align-items:center;
                        padding:0.75rem 0; border-bottom:1px solid rgba(200,168,75,0.1);">
                <div>
                    <div style="color:#C8A84B; font-size:13px; font-weight:500;">{day}</div>
                    <div style="color:rgba(245,240,232,0.4); font-size:11px;">{cutoff}</div>
                </div>
                <div style="font-size:10px; color:rgba(245,240,232,0.3); letter-spacing:1px;">
                    {note}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("""
            </div>

            <div style="background:white; padding:2rem;
                        border:1px solid rgba(200,168,75,0.15); margin-top:1rem;">
                <div style="font-size:9px; letter-spacing:3px; text-transform:uppercase;
                            color:#C8A84B; margin-bottom:1rem;">
                    Shipping rates
                </div>
        """, unsafe_allow_html=True)

        for label, rate in [
            ("Kerala (standard)", "₹40–55"),
            ("South India", "₹60–80"),
            ("All-India", "₹85"),
            ("Free shipping on", "Orders ₹599+"),
            ("Payment", "GPay / UPI only"),
            ("COD", "Not available"),
        ]:
            st.markdown(f"""
            <div style="display:flex; justify-content:space-between;
                        padding:6px 0; border-bottom:1px solid #F5F0E8;
                        font-size:13px;">
                <span style="color:#6B6B6B;">{label}</span>
                <span style="color:#1C1C1C; font-weight:500;">{rate}</span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div></div>", unsafe_allow_html=True)
