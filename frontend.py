import streamlit as st
import requests
import pandas as pd
import json

# Page config
st.set_page_config(page_title="Tender Scraper", page_icon="📋", layout="wide")

# Backend URL
BACKEND_URL = "http://localhost:8001"

st.title("🏛️ Government Tender Scraper")
st.markdown("Scrape tenders from Indian government websites")

# Sidebar
st.sidebar.header("Scraping Options")
source = st.sidebar.selectbox(
    "Select Source",
    ["All Sources", "eTenders Only", "GEM Only", "CPPP Only"]
)

max_results = st.sidebar.slider("Max Results", 10, 100, 25)

# Main content
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🚀 Start Scraping", type="primary"):
        with st.spinner("Scraping tenders..."):
            try:
                if source == "All Sources":
                    response = requests.get(f"{BACKEND_URL}/scrape-tenders?max_per_source={max_results}")
                elif source == "eTenders Only":
                    response = requests.get(f"{BACKEND_URL}/scrape-etenders?max_results={max_results}")
                elif source == "GEM Only":
                    response = requests.get(f"{BACKEND_URL}/scrape-gem?max_results={max_results}")
                else:  # CPPP Only
                    response = requests.get(f"{BACKEND_URL}/scrape-cppp?max_results={max_results}")
                
                if response.status_code == 200:
                    data = response.json()
                    st.session_state.tenders = data.get("tenders", [])
                    st.success(f"✅ Scraped {data.get('count', 0)} tenders!")
                else:
                    st.error("❌ Failed to scrape tenders")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

with col2:
    if st.button("🔄 Clear Results"):
        if 'tenders' in st.session_state:
            del st.session_state.tenders
        st.success("Results cleared!")

with col3:
    if 'tenders' in st.session_state and st.session_state.tenders:
        if st.button("💾 Download CSV"):
            df = pd.DataFrame(st.session_state.tenders)
            csv = df.to_csv(index=False)
            st.download_button(
                label="Download",
                data=csv,
                file_name="tenders.csv",
                mime="text/csv"
            )

# Display results
if 'tenders' in st.session_state and st.session_state.tenders:
    st.header(f"📊 Results ({len(st.session_state.tenders)} tenders)")
    
    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        org_filter = st.selectbox("Filter by Organization", 
            ["All"] + list(set([t.get("organization", "") for t in st.session_state.tenders if t.get("organization")])))
    with col2:
        cat_filter = st.selectbox("Filter by Category",
            ["All"] + list(set([t.get("category", "") for t in st.session_state.tenders if t.get("category")])))
    with col3:
        loc_filter = st.selectbox("Filter by Location",
            ["All"] + list(set([t.get("location", "") for t in st.session_state.tenders if t.get("location")])))
    
    # Apply filters
    filtered_tenders = st.session_state.tenders
    if org_filter != "All":
        filtered_tenders = [t for t in filtered_tenders if t.get("organization") == org_filter]
    if cat_filter != "All":
        filtered_tenders = [t for t in filtered_tenders if t.get("category") == cat_filter]
    if loc_filter != "All":
        filtered_tenders = [t for t in filtered_tenders if t.get("location") == loc_filter]
    
    # Display cards
    for i, tender in enumerate(filtered_tenders):
        with st.expander(f"🏢 {tender.get('organization', 'N/A')} - {tender.get('tender_id', 'N/A')}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**ID:** {tender.get('tender_id', 'N/A')}")
                st.write(f"**Organization:** {tender.get('organization', 'N/A')}")
                st.write(f"**Category:** {tender.get('category', 'N/A')}")
                st.write(f"**Location:** {tender.get('location', 'N/A')}")
            
            with col2:
                st.write(f"**Value:** ₹{tender.get('value', 0):,.2f}")
                st.write(f"**Deadline:** {tender.get('deadline', 'N/A')}")
                if tender.get('link'):
                    st.markdown(f"**Link:** [View Tender]({tender.get('link')})")

                # Show additional GEM fields if available
                if tender.get('source') == 'GEM':
                    if tender.get('ra_number'):
                        st.write(f"**RA Number:** {tender.get('ra_number')}")
                        if tender.get('ra_link'):
                            st.markdown(f"**RA Link:** [View RA]({tender.get('ra_link')})")

                    if tender.get('corrigendum_info'):
                        st.write(f"**Corrigendum:** {tender.get('corrigendum_info')}")
                        if tender.get('corrigendum_link'):
                            st.markdown(f"**Corrigendum Link:** [View Details]({tender.get('corrigendum_link')})")

            if tender.get('description'):
                st.write(f"**Description:** {tender.get('description')}")
    
    st.info(f"Showing {len(filtered_tenders)} of {len(st.session_state.tenders)} tenders")

else:
    st.info("👆 Click 'Start Scraping' to fetch tenders")

# Footer
st.markdown("---")
st.markdown("Built with Streamlit • Backend: FastAPI + Selenium")