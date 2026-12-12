
import streamlit as st
import pandas as pd
import joblib
import os

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Chennai Homes | Property Valuation",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# CUSTOM DESIGN
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --bg: #08110f;
    --panel: #101d19;
    --panel2: #14241e;
    --green: #b6e2a1;
    --accent: #78bd83;
    --white: #f4f5ef;
    --muted: #a1b1a7;
    --border: rgba(255,255,255,0.09);
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 85% 5%, rgba(58,112,75,.17), transparent 35%),
        radial-gradient(ellipse at 5% 40%, rgba(34,85,66,.12), transparent 35%),
        var(--bg);
    color: var(--white);
}

.block-container {
    max-width: 1200px;
    padding-top: 1.3rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(16,29,25,.92);
    border: 1px solid var(--border);
    border-radius: 17px;
}

.stMarkdown, .stText, p {
    color: var(--muted);
}

h1, h2, h3 {
    color: var(--white) !important;
}

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #13291f 0%, #1c3d2d 55%, #10251d 100%);
    border: 1px solid rgba(182,226,161,.18);
    border-radius: 25px;
    padding: 52px 45px;
    margin: 22px 0 25px;
}

.hero:after {
    content: "⌂";
    position: absolute;
    right: 45px;
    top: -75px;
    font-size: 290px;
    line-height: 1;
    color: rgba(255,255,255,.035);
    font-family: serif;
}

.hero-tag {
    color: var(--green);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero-title {
    color: #fff;
    font-family: 'Playfair Display', serif;
    font-size: clamp(34px, 5vw, 57px);
    line-height: 1.15;
    margin: 18px 0;
    max-width: 680px;
}

.hero-title span {
    color: var(--green);
}

.hero-description {
    color: #c4d5c8;
    font-size: 15px;
    max-width: 600px;
    line-height: 1.8;
}

.hero-bottom {
    margin-top: 25px;
    color: #d2e4d5;
    font-size: 12px;
    letter-spacing: .5px;
}

.eyebrow {
    color: var(--green);
    font-size: 11px;
    letter-spacing: 2.5px;
    font-weight: 800;
}

.section-heading {
    color: var(--white);
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    margin: 8px 0 5px;
}

.section-description {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 22px;
}

.info-card {
    background: linear-gradient(145deg, #14251e, #0e1a16);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 19px;
    min-height: 100px;
}

.info-label {
    color: #93a99a;
    font-size: 11px;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.info-value {
    color: var(--green);
    font-size: 20px;
    font-weight: 800;
    margin-top: 7px;
}

.card-heading {
    font-family: 'Playfair Display', serif;
    color: #f3f6ef;
    font-size: 21px;
    margin-bottom: 5px;
}

.card-subtitle {
    color: #96a99d;
    font-size: 12px;
    margin-bottom: 20px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    padding: 18px;
}

.stSelectbox label, .stNumberInput label {
    color: #dce9df !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

.stSelectbox div[data-baseweb="select"] > div,
.stNumberInput input {
    background: #182820 !important;
    color: white !important;
    border-color: #314a3a !important;
    border-radius: 9px !important;
}

.stSelectbox svg {
    fill: #b6e2a1 !important;
}

div[data-testid="stForm"] {
    border: none;
    padding: 0;
}

div[data-testid="stFormSubmitButton"] button,
div[data-testid="stButton"] button {
    background: linear-gradient(100deg, #8dbd80, #b6e2a1);
    color: #102016;
    border: none;
    border-radius: 10px;
    min-height: 51px;
    font-weight: 800;
    font-size: 15px;
    width: 100%;
    transition: .2s;
}

div[data-testid="stFormSubmitButton"] button:hover,
div[data-testid="stButton"] button:hover {
    background: #d1edc4;
    color: #102016;
    transform: translateY(-2px);
}

.result-card {
    background: linear-gradient(125deg, #1d422d, #11271c);
    border: 1px solid rgba(182,226,161,.35);
    border-radius: 20px;
    padding: 35px 25px;
    margin: 25px 0 20px;
    text-align: center;
}

.result-label {
    color: #b6d6b8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.result-price {
    color: #d0f0b8;
    font-family: 'Playfair Display', serif;
    font-size: clamp(36px, 5vw, 54px);
    font-weight: 700;
    margin: 12px 0;
}

.result-note {
    color: #c0d6c2;
    font-size: 12px;
}

.result-metric {
    background: #14251e;
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 17px;
}

.result-metric-label {
    color: #9eb1a3;
    font-size: 11px;
}

.result-metric-value {
    color: #c4e8ac;
    font-size: 19px;
    font-weight: 800;
    margin-top: 7px;
}

.overview {
    background: #101d19;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 22px;
}

.overview-row {
    display: flex;
    justify-content: space-between;
    gap: 15px;
    padding: 10px 0;
    border-bottom: 1px solid var(--border);
    color: #aabbb0;
    font-size: 13px;
}

.overview-row strong {
    color: #eff6ef;
    text-align: right;
}

.footer {
    text-align: center;
    color: #82958a;
    font-size: 11px;
    margin-top: 55px;
    padding: 20px;
    border-top: 1px solid var(--border);
}

div[data-testid="stMetric"] {
    background: #14251e;
    border: 1px solid var(--border);
    padding: 15px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #9eb1a3 !important;
}

div[data-testid="stMetricValue"] {
    color: #c4e8ac !important;
}

hr {
    border-color: var(--border);
}

@media(max-width:700px) {
    .hero {
        padding: 35px 23px;
    }
    .hero:after {
        right: -35px;
        font-size: 180px;
    }
    .hero-title {
        font-size: 37px;
    }
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD EXISTING MODEL
# =====================================================

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "chennai_house_price_model.pkl"
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    model = load_model()
except Exception as e:
    st.error("Unable to load the trained prediction model.")
    st.exception(e)
    st.stop()


# =====================================================
# BRAND HEADER
# =====================================================

brand1, brand2 = st.columns([2, 1])

with brand1:
    st.markdown("""
    <div style="font-size:22px;font-weight:800;color:#f3f6ef;">
        CHENNAI<span style="color:#b6e2a1;"> HOMES</span>
        <span style="font-size:10px;color:#91a99a;font-weight:500;">
        &nbsp; PROPERTY INTELLIGENCE
        </span>
    </div>
    """, unsafe_allow_html=True)

with brand2:
    st.markdown("""
    <div style="text-align:right;color:#a8b9ac;font-size:12px;padding-top:8px;">
        CHENNAI, TAMIL NADU &nbsp; | &nbsp; 2026
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# HERO
# =====================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">A SMARTER WAY TO VALUE YOUR PROPERTY</div>
    <div class="hero-title">
        Discover the value<br>
        of your <span>dream home.</span>
    </div>
    <div class="hero-description">
        Explore property valuation powered by machine learning.
        Enter your property details and get an estimated value
        based on your selected property characteristics.
    </div>
    <div class="hero-bottom">
        ✦ &nbsp; INTELLIGENT VALUATION
        &nbsp;&nbsp;&nbsp; ✦ &nbsp; CHENNAI PROPERTY MARKET
        &nbsp;&nbsp;&nbsp; ✦ &nbsp; INSTANT ESTIMATE
    </div>
</div>
""", unsafe_allow_html=True)


# =====================================================
# PLATFORM HIGHLIGHTS
# =====================================================

st.markdown("""
<div class="eyebrow">THE PLATFORM</div>
<div class="section-heading">Property insights, made simple.</div>
<div class="section-description">
A machine-learning application designed for Chennai residential properties.
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="info-card">
        <div class="info-label">Coverage</div>
        <div class="info-value">Chennai</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="info-card">
        <div class="info-label">Prediction Engine</div>
        <div class="info-value">Random Forest</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="info-card">
        <div class="info-label">Property Records</div>
        <div class="info-value">8,150</div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# PROPERTY FORM
# =====================================================

st.markdown("---")

st.markdown("""
<div class="eyebrow">PROPERTY VALUATION</div>
<div class="section-heading">Tell us about your property.</div>
<div class="section-description">
Fill in the details below to generate your estimated property value.
</div>
""", unsafe_allow_html=True)


with st.form("property_form"):

    # BASIC DETAILS
    with st.container(border=True):
        st.markdown(
            '<div class="card-heading">01 &nbsp; Location & property type</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="card-subtitle">Choose the property category and configuration.</div>',
            unsafe_allow_html=True
        )

        c1, c2 = st.columns(2)

        with c1:
            locality_type = st.selectbox(
                "Locality Category",
                ["Affordable", "Mid-Range", "Premium"]
            )

            property_type = st.selectbox(
                "Property Type",
                ["Apartment", "Independent House", "Villa", "Builder Floor"]
            )

        with c2:
            bhk = st.number_input(
                "Bedrooms (BHK)",
                min_value=1,
                max_value=10,
                value=2
            )

            bathrooms = st.number_input(
                "Bathrooms",
                min_value=1,
                max_value=10,
                value=2
            )


    # AREA DETAILS
    with st.container(border=True):
        st.markdown(
            '<div class="card-heading">02 &nbsp; Property dimensions</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="card-subtitle">Enter the built-up and usable area.</div>',
            unsafe_allow_html=True
        )

        c1, c2 = st.columns(2)

        with c1:
            super_area = st.number_input(
                "Super Area (sq. ft.)",
                min_value=100.0,
                max_value=50000.0,
                value=1000.0,
                step=50.0
            )

        with c2:
            carpet_area = st.number_input(
                "Carpet Area (sq. ft.)",
                min_value=50.0,
                max_value=50000.0,
                value=800.0,
                step=50.0
            )


    # BUILDING DETAILS
    with st.container(border=True):
        st.markdown(
            '<div class="card-heading">03 &nbsp; Building specifications</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="card-subtitle">Tell us about the building and furnishing.</div>',
            unsafe_allow_html=True
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            floor_number = st.number_input(
                "Current Floor",
                min_value=0,
                max_value=100,
                value=1
            )

        with c2:
            total_floors = st.number_input(
                "Total Floors",
                min_value=1,
                max_value=100,
                value=5
            )

        with c3:
            age = st.number_input(
                "Property Age (years)",
                min_value=0,
                max_value=150,
                value=5
            )

        furnishing = st.selectbox(
            "Furnishing Status",
            ["Furnished", "Semi-Furnished", "Unfurnished"]
        )


    # AMENITIES
    with st.container(border=True):
        st.markdown(
            '<div class="card-heading">04 &nbsp; Amenities & facilities</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="card-subtitle">Select the facilities available in your property.</div>',
            unsafe_allow_html=True
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            parking = st.selectbox(
                "Parking",
                [0, 1],
                format_func=lambda x: "Available" if x == 1 else "Not Available"
            )

        with c2:
            lift = st.selectbox(
                "Lift",
                [0, 1],
                format_func=lambda x: "Available" if x == 1 else "Not Available"
            )

        with c3:
            gated = st.selectbox(
                "Gated Community",
                [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )


    # CONNECTIVITY
    with st.container(border=True):
        st.markdown(
            '<div class="card-heading">05 &nbsp; Location connectivity</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="card-subtitle">Provide approximate distances in kilometres.</div>',
            unsafe_allow_html=True
        )

        c1, c2 = st.columns(2)

        with c1:
            metro_distance = st.number_input(
                "Distance to Metro (km)",
                min_value=0.0,
                max_value=100.0,
                value=2.0,
                step=0.5
            )

        with c2:
            center_distance = st.number_input(
                "Distance to City Centre (km)",
                min_value=0.0,
                max_value=100.0,
                value=5.0,
                step=0.5
            )


    st.markdown("<br>", unsafe_allow_html=True)

    predict_button = st.form_submit_button(
        "✦  ESTIMATE PROPERTY VALUE",
        use_container_width=True
    )


# =====================================================
# PREDICTION ENGINE
# =====================================================

if predict_button:

    if carpet_area > super_area:
        st.error("Carpet area cannot be greater than super area.")

    elif floor_number > total_floors:
        st.error("Current floor cannot exceed total floors.")

    else:

        input_data = pd.DataFrame([{
            "City": "Chennai",
            "Locality_Type": locality_type,
            "Property_Type": property_type,
            "BHK": bhk,
            "Bathrooms": bathrooms,
            "Super_Area_SqFt": super_area,
            "Carpet_Area_SqFt": carpet_area,
            "Floor_Number": floor_number,
            "Total_Floors": total_floors,
            "Age_of_Property": age,
            "Furnishing_Status": furnishing,
            "Parking": parking,
            "Lift_Available": lift,
            "Gated_Community": gated,
            "Distance_to_Metro_km": metro_distance,
            "Distance_to_City_Center_km": center_distance
        }])

        try:
            prediction = float(model.predict(input_data)[0])

            if not pd.notna(prediction) or prediction < 0:
                st.error("The model returned an invalid price.")

            else:
                price_per_sqft = prediction * 100000 / super_area

                st.markdown("---")

                st.markdown("""
                <div class="eyebrow">VALUATION REPORT</div>
                <div class="section-heading">Your property estimate.</div>
                """, unsafe_allow_html=True)

                st.markdown(f"""
                <div class="result-card">
                    <div class="result-label">
                        ESTIMATED PROPERTY VALUE
                    </div>
                    <div class="result-price">
                        ₹ {prediction:,.2f} Lakhs
                    </div>
                    <div class="result-note">
                        Estimated using your property details and trained
                        Random Forest regression model.
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # RESULT METRICS
                r1, r2, r3 = st.columns(3)

                with r1:
                    st.markdown(f"""
                    <div class="result-metric">
                        <div class="result-metric-label">Estimated Price</div>
                        <div class="result-metric-value">₹ {prediction:.2f} L</div>
                    </div>
                    """, unsafe_allow_html=True)

                with r2:
                    st.markdown(f"""
                    <div class="result-metric">
                        <div class="result-metric-label">Price per Sq. Ft.</div>
                        <div class="result-metric-value">₹ {price_per_sqft:,.0f}</div>
                    </div>
                    """, unsafe_allow_html=True)

                with r3:
                    st.markdown(f"""
                    <div class="result-metric">
                        <div class="result-metric-label">Property Area</div>
                        <div class="result-metric-value">{super_area:,.0f} sq.ft.</div>
                    </div>
                    """, unsafe_allow_html=True)


                st.markdown("<br>", unsafe_allow_html=True)

                st.markdown("""
                <div class="card-heading">Property overview</div>
                <div class="card-subtitle">
                    Summary of the property details used for this estimate.
                </div>
                """, unsafe_allow_html=True)

                st.markdown(f"""
                <div class="overview">
                    <div class="overview-row">
                        <span>City</span><strong>Chennai</strong>
                    </div>
                    <div class="overview-row">
                        <span>Property Type</span><strong>{property_type}</strong>
                    </div>
                    <div class="overview-row">
                        <span>Locality Category</span><strong>{locality_type}</strong>
                    </div>
                    <div class="overview-row">
                        <span>Configuration</span><strong>{bhk} BHK · {bathrooms} Bathrooms</strong>
                    </div>
                    <div class="overview-row">
                        <span>Super Area</span><strong>{super_area:,.0f} sq. ft.</strong>
                    </div>
                    <div class="overview-row">
                        <span>Carpet Area</span><strong>{carpet_area:,.0f} sq. ft.</strong>
                    </div>
                    <div class="overview-row">
                        <span>Floor</span><strong>{floor_number} of {total_floors}</strong>
                    </div>
                    <div class="overview-row">
                        <span>Property Age</span><strong>{age} years</strong>
                    </div>
                    <div class="overview-row">
                        <span>Furnishing</span><strong>{furnishing}</strong>
                    </div>
                    <div class="overview-row">
                        <span>Parking / Lift / Gated</span>
                        <strong>
                            {"Yes" if parking else "No"} /
                            {"Yes" if lift else "No"} /
                            {"Yes" if gated else "No"}
                        </strong>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.success("Your property valuation has been generated.")

                st.caption(
                    "Disclaimer: This is a machine-learning estimate based on "
                    "the model's training data. It is not an official market "
                    "valuation or guaranteed selling price."
                )

        except Exception as e:
            st.error(f"Prediction failed: {e}")


# =====================================================
# ABOUT THE MODEL
# =====================================================

st.markdown("---")

with st.expander("About this prediction model"):
    st.write(
        "This application uses a trained Random Forest Regression model "
        "to estimate Chennai residential property prices from 16 property "
        "and location-related input features."
    )

    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric("MAE", "₹29.17 L")

    with m2:
        st.metric("RMSE", "₹44.80 L")

    with m3:
        st.metric("R² Score", "0.776")

    st.caption(
        "Reported held-out test-set metrics. R² represents explained "
        "variance, not prediction accuracy. These metrics do not guarantee "
        "the accuracy of an individual estimate."
    )


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    <div style="font-size:17px;font-weight:800;color:#d8e8d8;">
        CHENNAI<span style="color:#b6e2a1;"> HOMES</span>
    </div>
    <p>SMART PROPERTY VALUATION · POWERED BY MACHINE LEARNING</p>
    <p>Built with Python · Streamlit · Scikit-learn · Joblib</p>
    <p>© 2026 Chennai Homes. For informational purposes only.</p>
</div>
""", unsafe_allow_html=True)
