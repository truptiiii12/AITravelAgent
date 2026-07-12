import streamlit as st
from agents.planner import create_itinerary

st.set_page_config(
    page_title="AI Travel Agent",
    page_icon="✈️"
)

st.title("✈️ AI Travel Agent")

destination = st.text_input("Destination")

days = st.slider(
    "Trip Duration (days)",
    1,
    14,
    5
)

budget = st.selectbox(
    "Budget",
    ["Low", "Medium", "Luxury"]
)

if st.button("Generate Itinerary"):
    if destination:
        with st.spinner("Planning your trip..."):
            plan = create_itinerary(destination, days, budget)
        st.markdown(plan)
    else:
        st.warning("Please enter a destination.")