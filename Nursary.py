
import streamlit as st

st.set_page_config(
    page_title="Siri Gardens | Plants & Flowers",
    page_icon="🌸",
    layout="wide"
)

# Custom CSS and flower animation
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Poppins:wght@400;500;600;700&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: #fff9f3;
    font-family: 'Poppins', sans-serif;
}

[data-testid="stHeader"] {background: transparent;}

#MainMenu, footer {visibility: hidden;}

.block-container {
    padding-top: 1rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

header {
    background: #ffffff;
}

.logo {
    font-family: 'Playfair Display', serif;
    font-size: 34px;
    font-weight: 800;
    color: #287746;
    text-align: center;
    padding: 12px;
}

.logo span {color: #ed7296;}

.navbar {
    text-align: center;
    padding: 12px;
    background: #f0f8e9;
    border-radius: 30px;
    margin-bottom: 20px;
}

.navbar a {
    text-decoration: none;
    color: #28633c;
    font-weight: 600;
    margin: 0 18px;
}

.hero {
    background: linear-gradient(90deg, #fff0dfed, #fff0df70),
    url('https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=1600');
    background-size: cover;
    background-position: center;
    min-height: 420px;
    border-radius: 25px;
    padding: 65px 45px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    color: #23643a;
    font-size: 54px;
    line-height: 1.15;
    max-width: 600px;
}

.hero p {
    color: #49644a;
    font-size: 17px;
    max-width: 480px;
    line-height: 1.8;
}

.hero a {
    display: inline-block;
    background: #e97999;
    color: white;
    text-decoration: none;
    padding: 13px 25px;
    border-radius: 30px;
    font-weight: bold;
    width: fit-content;
}

.section-title {
    text-align: center;
    color: #28643c;
    font-family: 'Playfair Display', serif;
    font-size: 34px;
    margin: 40px 0 8px;
}

.section-subtitle {
    text-align: center;
    color: #788777;
    margin-bottom: 25px;
}

.plant-card {
    background: white;
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 0 7px 22px #294b2515;
    margin-bottom: 25px;
    transition: transform .3s;
}

.plant-card:hover {transform: translateY(-7px);}

.plant-card img {
    width: 100%;
    height: 210px;
    object-fit: cover;
    display: block;
}

.plant-info {padding: 17px;}

.plant-info h3 {
    font-family: 'Playfair Display', serif;
    color: #28643c;
    margin: 0 0 8px;
}

.plant-info p {color: #718070; font-size: 14px;}

.price {
    color: #e66f91;
    font-size: 18px;
    font-weight: 700;
}

.order {
    display: inline-block;
    background: #2e804b;
    color: white !important;
    text-decoration: none;
    padding: 9px 17px;
    border-radius: 22px;
    font-weight: 600;
    margin-top: 8px;
}

.promo {
    text-align: center;
    background: linear-gradient(120deg,#e4f3dc,#fff0eb);
    padding: 45px 20px;
    border-radius: 25px;
    margin: 35px 0;
}

.promo h2 {
    font-family: 'Playfair Display', serif;
    color: #28643c;
    font-size: 34px;
}

.contact {
    text-align: center;
    background: #f0f7e9;
    padding: 30px;
    border-radius: 20px;
}

.footer {
    background: #214d32;
    color: white;
    text-align: center;
    padding: 25px;
    border-radius: 15px;
    margin-top: 30px;
}

/* Falling flower petals */
.petal {
    position: fixed;
    top: -40px;
    z-index: 999;
    pointer-events: none;
    animation: fall linear infinite;
    opacity: .85;
}

@keyframes fall {
    0% {transform: translateY(-30px) rotate(0deg);}
    100% {transform: translateY(110vh) rotate(650deg);}
}

@media(max-width:700px) {
    .hero {padding: 35px 20px; min-height: 350px;}
    .hero h1 {font-size: 38px;}
    .navbar a {margin: 0 6px; font-size: 12px;}
}
</style>

<div class="logo">🌸 SIRI <span>GARDENS</span></div>

<div class="navbar">
<a href="#home">Home</a>
<a href="#categories">Plants</a>
<a href="#collection">Shop</a>
<a href="#contact">Contact</a>
</div>

<div class="hero" id="home">
<div style="color:#df7895;font-weight:bold;letter-spacing:3px;">
WELCOME TO SIRI GARDENS
</div>
<h1>Make Your World Bloom! 🌷</h1>
<p>Discover colorful flowers, beautiful rose plants and refreshing indoor plants.
Bring nature, beauty and happiness into your home.</p>
<a href="#collection">Explore Our Plants 🌿</a>
</div>
""", unsafe_allow_html=True)


# Plant categories
st.markdown('<div class="section-title" id="categories">Explore Our Plant World 🌼</div>', unsafe_allow_html=True)
st.markdown('<div class="section-subtitle">Beautiful plants for every home and garden</div>', unsafe_allow_html=True)

categories = [
    ("🌹 Rose Plants", "https://images.unsplash.com/photo-1559563362-c667ba5f5480?w=600"),
    ("🪴 Indoor Plants", "https://images.unsplash.com/photo-1497250681960-ef046c08a56e?w=600"),
    ("🌺 Flower Plants", "https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=600"),
    ("🌿 Outdoor Plants", "https://images.unsplash.com/photo-1501004318641-b39e6451bec6?w=600")
]

cols = st.columns(4)
for col, (name, image) in zip(cols, categories):
    with col:
        st.image(image, use_container_width=True)
        st.markdown(
            f"<h4 style='text-align:center;color:#28643c'>{name}</h4>",
            unsafe_allow_html=True
        )


# Plant collection
st.markdown('<div class="section-title" id="collection">Our Beautiful Collection 🌸</div>', unsafe_allow_html=True)
st.markdown('<div class="section-subtitle">Find your favorite plants at Siri Gardens</div>', unsafe_allow_html=True)

plants = [
    {
        "name": "Red Rose Plant",
        "description": "Beautiful red roses for your garden.",
        "price": "₹99",
        "image": "https://images.unsplash.com/photo-1559563362-c667ba5f5480?w=700"
    },
    {
        "name": "Pink Rose Plant",
        "description": "Lovely pink roses for colorful gardens.",
        "price": "₹120",
        "image": "https://images.unsplash.com/photo-1494972308805-463bc619d34e?w=700"
    },
    {
        "name": "Indoor Money Plant",
        "description": "Fresh greenery for home and office.",
        "price": "₹149",
        "image": "https://images.unsplash.com/photo-1497250681960-ef046c08a56e?w=700"
    },
    {
        "name": "Peace Lily",
        "description": "Elegant indoor plant for your home.",
        "price": "₹199",
        "image": "https://images.unsplash.com/photo-1509423350716-97f9360b4e09?w=700"
    },
    {
        "name": "Hibiscus Plant",
        "description": "Bright and beautiful flowering plant.",
        "price": "₹99",
        "image": "https://images.unsplash.com/photo-1508610048659-a06b669e3321?w=700"
    },
    {
        "name": "Garden Green Plant",
        "description": "Fresh plants for outdoor spaces.",
        "price": "₹120",
        "image": "https://images.unsplash.com/photo-1501004318641-b39e6451bec6?w=700"
    }
]

phone = "91XXXXXXXXXX"  # Replace with your WhatsApp number

for start in range(0, len(plants), 3):
    cols = st.columns(3)
    for col, plant in zip(cols, plants[start:start+3]):
        with col:
            st.markdown(f"""
            <div class="plant-card">
                <img src="{plant['image']}" alt="{plant['name']}">
                <div class="plant-info">
                    <h3>{plant['name']}</h3>
                    <p>{plant['description']}</p>
                    <div class="price">Starting at {plant['price']}</div>
                    <a class="order" target="_blank"
                    href="https://wa.me/{phone}?text=Hello%20Siri%20Gardens%2C%20I%20want%20to%20order%20{plant['name'].replace(' ', '%20')}">
                    Order Now 🌱</a>
                </div>
            </div>
            """, unsafe_allow_html=True)


# Promotional section
st.markdown("""
<div class="promo">
<h2>🌺 Let Your Garden Bloom! 🌺</h2>
<p>Beautiful plants. Fresh flowers. Happy homes.</p>
<p>Bring home a little piece of nature today!</p>
</div>

<div class="contact" id="contact">
<h2 style="color:#28643c;font-family:'Playfair Display'">🌿 Visit Siri Gardens</h2>
<p>📞 Phone: Add Your Phone Number</p>
<p>📍 Address: Add Your Nursery Address</p>
<p>💚 Grow Happiness, One Plant at a Time!</p>
</div>

<div class="footer">
<h2>🌸 SIRI GARDENS 🌸</h2>
<p>Beautiful Plants | Colorful Flowers | Happy Gardens</p>
<p>© 2026 Siri Gardens. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)


# Falling petals overlay
st.markdown("""
<div style="position:fixed;inset:0;pointer-events:none;z-index:9999;">
  <div class="petal" style="left:5%;animation-duration:8s;">🌸</div>
  <div class="petal" style="left:15%;animation-duration:11s;">🌺</div>
  <div class="petal" style="left:27%;animation-duration:9s;">🌼</div>
  <div class="petal" style="left:39%;animation-duration:12s;">🌷</div>
  <div class="petal" style="left:52%;animation-duration:8s;">🌸</div>
  <div class="petal" style="left:64%;animation-duration:10s;">🌺</div>
  <div class="petal" style="left:76%;animation-duration:13s;">🌼</div>
  <div class="petal" style="left:89%;animation-duration:9s;">🌷</div>
</div>
""", unsafe_allow_html=True)
