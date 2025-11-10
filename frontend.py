import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import base64

st.set_page_config(page_title="Government Tender Scraper", page_icon="📋", layout="wide")

BACKEND_URL = "http://localhost:8000"

st.title("🏛️ Government Tender Scraper")
st.markdown("Scrape latest tenders from GEM and eTenders portals")

st.sidebar.header("⚙️ Scraping Options")
source = st.sidebar.selectbox("Select Source", ["GEM Only", "eTenders Only", "Both Sources"])
max_pages = st.sidebar.slider("Pages to Scrape", 1, 100, 10, help="Each page contains ~10 tenders")
st.sidebar.info(f"Will scrape approximately {max_pages * 10} tenders")

if source == "eTenders Only" or source == "Both Sources":
    st.sidebar.markdown("---")
    st.sidebar.subheader("🔒 eTenders CAPTCHA")
    
    if st.sidebar.button("🔄 Load CAPTCHA"):
        with st.spinner("Loading CAPTCHA..."):
            try:
                response = requests.get(f"{BACKEND_URL}/get-captcha", timeout=30)
                if response.status_code == 200:
                    data = response.json()
                    st.session_state.captcha_image = data.get("captcha_image")
                    st.sidebar.success("✅ CAPTCHA loaded!")
            except Exception as e:
                st.sidebar.error(f"❌ Error: {e}")
    
    if 'captcha_image' in st.session_state:
        st.sidebar.image(st.session_state.captcha_image, caption="Enter this CAPTCHA", width=200)
        st.session_state.captcha_text = st.sidebar.text_input("CAPTCHA Text", max_chars=6, key="captcha_input")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🚀 Start Scraping", type="primary", use_container_width=True):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        proceed = True
        
        if source == "GEM Only":
            status_text.text(f"Scraping {max_pages} pages from GEM portal...")
            endpoint = f"{BACKEND_URL}/scrape-gem?max_pages={max_pages}"
            method = "GET"
            payload = None
            
        elif source == "eTenders Only":
            if 'captcha_text' not in st.session_state or not st.session_state.captcha_text:
                status_text.empty()
                progress_bar.empty()
                st.error("❌ Please load and enter CAPTCHA first!")
                proceed = False
            else:
                status_text.text(f"Scraping {max_pages} pages from eTenders...")
                endpoint = f"{BACKEND_URL}/scrape-etenders-with-captcha"
                method = "POST"
                payload = {"captcha": st.session_state.captcha_text, "max_pages": max_pages}
                
        else:
            if 'captcha_text' not in st.session_state or not st.session_state.captcha_text:
                status_text.empty()
                progress_bar.empty()
                st.error("❌ Please load and enter CAPTCHA for eTenders!")
                proceed = False
            else:
                status_text.text(f"Scraping {max_pages} pages from both portals...")
                endpoint = f"{BACKEND_URL}/scrape-all?max_pages={max_pages}"
                method = "GET"
                payload = None
        
        if proceed:
            try:
                if method == "POST":
                    response = requests.post(endpoint, json=payload, timeout=600)
                else:
                    response = requests.get(endpoint, timeout=600)
                
                progress_bar.progress(100)
                
                if response.status_code == 200:
                    data = response.json()
                    st.session_state.tenders = data.get("tenders", [])
                    st.session_state.scrape_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    
                    status_text.empty()
                    progress_bar.empty()
                    st.success(f"✅ Successfully scraped {data.get('count', 0)} tenders!")
                    
                    if 'captcha_image' in st.session_state:
                        del st.session_state.captcha_image
                    if 'captcha_text' in st.session_state:
                        del st.session_state.captcha_text
                else:
                    status_text.empty()
                    progress_bar.empty()
                    st.error(f"❌ Failed: {response.status_code}")
                    
            except requests.exceptions.Timeout:
                status_text.empty()
                progress_bar.empty()
                st.error("❌ Request timeout. Try reducing pages.")
            except Exception as e:
                status_text.empty()
                progress_bar.empty()
                st.error(f"❌ Error: {str(e)}")

with col2:
    if st.button("🔄 Clear Results", use_container_width=True):
        if 'tenders' in st.session_state:
            del st.session_state.tenders
            del st.session_state.scrape_time
        st.success("✅ Results cleared!")
        st.rerun()

with col3:
    if 'tenders' in st.session_state and st.session_state.tenders:
        import json
        json_data = json.dumps(st.session_state.tenders, indent=2)
        st.download_button(
            label="📄 Download JSON",
            data=json_data,
            file_name=f"tenders_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )

if 'tenders' in st.session_state and st.session_state.tenders:
    st.markdown("---")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.header(f"📊 Results: {len(st.session_state.tenders)} Tenders")
    with col2:
        st.info(f"🕐 Scraped at: {st.session_state.scrape_time}")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        orgs = ["All"] + sorted(list(set([t.get("organization", "") for t in st.session_state.tenders if t.get("organization")])))
        org_filter = st.selectbox("🏢 Organization", orgs)
    with col2:
        cats = ["All"] + sorted(list(set([t.get("category", "") for t in st.session_state.tenders if t.get("category")])))
        cat_filter = st.selectbox("📁 Category", cats)
    with col3:
        locs = ["All"] + sorted(list(set([t.get("location", "") for t in st.session_state.tenders if t.get("location")])))
        loc_filter = st.selectbox("📍 Location", locs)
    
    filtered_tenders = st.session_state.tenders
    if org_filter != "All":
        filtered_tenders = [t for t in filtered_tenders if t.get("organization") == org_filter]
    if cat_filter != "All":
        filtered_tenders = [t for t in filtered_tenders if t.get("category") == cat_filter]
    if loc_filter != "All":
        filtered_tenders = [t for t in filtered_tenders if t.get("location") == loc_filter]
    
    st.markdown(f"**Showing {len(filtered_tenders)} of {len(st.session_state.tenders)} tenders**")
    
    for i, tender in enumerate(filtered_tenders):
        with st.expander(f"**{i+1}. {tender.get('tender_id', 'N/A')}** - {tender.get('organization', 'N/A')[:50]}..."):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"**🆔 Tender ID:** {tender.get('tender_id', 'N/A')}")
                st.markdown(f"**🏢 Organization:** {tender.get('organization', 'N/A')}")
                st.markdown(f"**📁 Category:** {tender.get('category', 'N/A')}")
                st.markdown(f"**📍 Location:** {tender.get('location', 'N/A')}")
            
            with col2:
                st.markdown(f"**💰 Value:** ₹{tender.get('value', 0):,.2f}")
                st.markdown(f"**📅 Start Date:** {tender.get('start_date', 'N/A')}")
                st.markdown(f"**⏰ Deadline:** {tender.get('deadline', 'N/A')}")
                if tender.get('link'):
                    st.markdown(f"**🔗 Link:** [View Tender]({tender.get('link')})")
            
            if tender.get('description'):
                st.markdown(f"**📝 Description:** {tender.get('description')}")
            
            st.markdown("---")
            st.markdown("**📄 JSON Format:**")
            st.json(tender)

else:
    st.info("👆 Click 'Start Scraping' to fetch latest tenders")
    
    st.markdown("### 📌 Features:")
    st.markdown("- ✅ Real-time scraping from GEM bidplus portal")
    st.markdown("- ✅ Real-time scraping from eTenders portal")
    st.markdown("- ✅ CAPTCHA handling in UI for eTenders")
    st.markdown("- ✅ Scrape multiple pages (up to 100 pages)")
    st.markdown("- ✅ Filter by Organization, Category, Location")
    st.markdown("- ✅ Download results as JSON")
    st.markdown("- ✅ View tender details with direct links")
    st.markdown("")
    st.markdown("### 🔒 For eTenders:")
    st.markdown("1. Click 'Load CAPTCHA' in sidebar")
    st.markdown("2. Enter the CAPTCHA text")
    st.markdown("3. Click 'Start Scraping'")

st.markdown("---")
st.markdown("**Built with Streamlit + FastAPI + Selenium** | 🔄 Real-time data | 🔒 CAPTCHA in UI")
