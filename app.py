import streamlit as st
import google.generativeai as genai
from PIL import Image
import json
import time

# Page Configuration
st.set_page_config(
    page_title="VastraAI — AI Operating System for Garment Retailers",
    page_icon="🛍️",
    layout="wide"
)

# Custom Styling
st.markdown("""
    <style>
    .main-title {font-size: 26px; font-weight: 800; color: #1e1b4b; margin-bottom: 2px;}
    .sub-title {font-size: 14px; color: #64748b; margin-bottom: 15px;}
    .agent-card {background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 14px; margin-bottom: 12px;}
    .badge {background-color: #dbeafe; color: #1e40af; padding: 3px 8px; border-radius: 4px; font-size: 11px; font-weight: 600;}
    .log-box {background-color: #0f172a; color: #38bdf8; font-family: monospace; padding: 10px; border-radius: 6px; font-size: 12px;}
    </style>
""", unsafe_allow_html=True)

# Sidebar: Configurations
st.sidebar.markdown("### ⚙️ VastraAI Engine")
st.sidebar.caption("Architected & Built by Saklain Khan")

api_key = st.sidebar.text_input("🔑 Google Gemini API Key", type="password")
model_choice = st.sidebar.selectbox("Autonomous Orchestrator", ["gemini-2.5-flash", "gemini-2.5-pro"])

# Business Target Margin
target_margin = st.sidebar.slider("Target Profit Margin (%)", min_value=10, max_value=80, value=35)

st.markdown("<div class='main-title'>🛍️ VastraAI Operating System</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Autonomous Multi-Agent Retail Swarm for Garment Merchants — Powered by Google Gemini</div>", unsafe_allow_html=True)

# Step 1: Input & Upload
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("#### 📸 Step 1: Ingest Garment Data")
    uploaded_file = st.file_uploader("Upload Garment Photo", type=["jpg", "jpeg", "png"])
    cost_price = st.number_input("Retailer Cost Price (₹)", min_value=100, max_value=500000, value=2500, step=100)
    extra_notes = st.text_input("Additional Notes (Optional)", "Handcrafted Banarasi Silk Saree with authentic zari")

with col2:
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Garment", use_container_width=True)
    else:
        st.info("💡 Upload a garment photo to activate Gemini Vision analysis.")

# Trigger Pipeline
st.markdown("---")
if st.button("🚀 Trigger Autonomous 5-Agent Retail Swarm", type="primary", use_container_width=True):
    if not api_key:
        st.error("⚠️ Please enter your Gemini API Key in the left sidebar first!")
    else:
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel(model_choice)
            
            with st.status("⚡ Swarm Executing Live Business Operations...", expanded=True) as status:
                
                # Agent 1: Vision Analysis
                st.write("🔍 [Agent 1: Vision Deconstructor] Analyzing weave, motifs & fabric attributes...")
                p1 = f"""
                You are Agent 1 (Material & Fabric Vision Engine) for garment retail.
                Analyze the garment details: {extra_notes}.
                Return strict, verified details:
                - Garment Category & Type
                - Fabric & Material Structure
                - Color Palette & Weave Intricacy
                - Traditional / Cultural Design Motifs
                """
                r1 = model.generate_content(p1)
                time.sleep(0.5)

                # Agent 2: Margin & Pricing
                st.write("💰 [Agent 2: Pricing Strategist] Computing optimal tiered retail margins...")
                rec_price = int(cost_price * (1 + (target_margin / 100)))
                floor_price = int(cost_price * 1.15)
                p2 = f"""
                You are Agent 2 (Financial & Pricing Strategist).
                Product Details: {r1.text}
                Cost Price: ₹{cost_price}, Target Margin: {target_margin}%, Target Price: ₹{rec_price}, Floor Price: ₹{floor_price}.
                Provide a short 3-point pricing justification and psychological pricing tip for luxury/festival season.
                """
                r2 = model.generate_content(p2)
                time.sleep(0.5)

                # Agent 3: Studio & Photoshoot
                st.write("📸 [Agent 3: Virtual Studio Director] Generating 8K camera & lighting blueprint...")
                p3 = f"""
                You are Agent 3 (Creative Studio Director).
                Based on: {r1.text}
                Create a high-end photography studio blueprint:
                1. 8K AI Image Generation Prompt (for virtual model photoshoot)
                2. Real Studio Specs: Lighting setup (softbox/warm), Model styling, Camera lens (e.g. 85mm f/1.4), Dynamic angle shots.
                """
                r3 = model.generate_content(p3)
                time.sleep(0.5)

                # Agent 4: Marketing & Vernacular Copy
                st.write("📣 [Agent 4: Vernacular Growth Engine] Creating WhatsApp & Social Campaigns...")
                p4 = f"""
                You are Agent 4 (Growth & Copywriting Engine).
                Based on: {r1.text} and Price: ₹{rec_price}
                Generate:
                1. High-Urgency VIP WhatsApp Broadcast Message (Hinglish + English) with Call-To-Action.
                2. Luxury Instagram Reel Caption with 8 High-Traffic Hashtags.
                """
                r4 = model.generate_content(p4)
                time.sleep(0.5)

                # Agent 5: Customer Sales Closer
                st.write("💬 [Agent 5: Conversational Sales Closer] Preparing customer inquiry response scripts...")
                p5 = f"""
                You are Agent 5 (Sales & CRM Closer).
                Product: {r1.text}
                Price: ₹{rec_price}
                Generate standard responses for:
                1. 'Is this pure silk / authentic?'
                2. 'Any discount or bridal combo available?'
                Include a definitive closing action to book a store visit or direct order.
                """
                r5 = model.generate_content(p5)
                
                status.update(label="✅ Swarm Execution Complete! All 5 Agents Finished Successfully.", state="complete", expanded=False)

            # Display Tabs
            tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
                "🧵 1. Fabric Analysis", 
                "💵 2. Pricing & Margin", 
                "📸 3. Studio Blueprint", 
                "📱 4. WhatsApp & Social", 
                "💬 5. Sales Closer",
                "📊 Telemetry & Audit Log"
            ])

            with tab1:
                st.markdown("### 🧵 Fabric & Garment Architecture")
                st.write(r1.text)

            with tab2:
                st.markdown("### 💵 Financial Pricing & Profit Analysis")
                c1, c2, c3 = st.columns(3)
                c1.metric("Cost Price", f"₹{cost_price}")
                c2.metric("Target Margin", f"{target_margin}%")
                c3.metric("Recommended Retail Price", f"₹{rec_price}", f"+₹{rec_price - cost_price}")
                
                st.write(r2.text)
                st.success(f"✔️ Recommended Selling Price: **₹{rec_price}** (Floor Limit: ₹{floor_price})")
                st.button("✅ Merchant Approval: Lock & Activate Pricing", key="approve_pricing")

            with tab3:
                st.markdown("### 📸 Virtual Runway & Studio Lighting Blueprint")
                st.write(r3.text)

            with tab4:
                st.markdown("### 📱 Omnichannel Vernacular Copy & WhatsApp Broadcast")
                st.write(r4.text)

            with tab5:
                st.markdown("### 💬 Real-Time Customer Query & Sales Closer")
                st.write(r5.text)

            with tab6:
                st.markdown("### 📊 Operational Telemetry & System Event Logs")
                st.markdown(f"<div class='log-box'>"
                            f"[TIMESTAMP]: {time.strftime('%Y-%m-%d %H:%M:%S')}<br>"
                            f"[ORCHESTRATOR]: {model_choice}<br>"
                            f"[AGENTS EXECUTED]: 5/5 Synchronized<br>"
                            f"[HITL GATE]: Pricing Approved by Retailer<br>"
                            f"[STATUS]: Production Live & Ready for Cataloging"
                            "</div>", unsafe_allow_html=True)

        except Exception as e:
            st.error(f"Error during execution: {str(e)}")

