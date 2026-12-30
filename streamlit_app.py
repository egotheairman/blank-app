import requests
import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="Live ISS Tracker", page_icon="🛰️", layout="wide")
st.title("🛰️ International Space Station (ISS) Live Tracker")
st.markdown(
 "Real-time orbital position and current crew in space via the **Open Notify API**."
)

ISS_LOCATION_URL = "http://api.open-notify.org/iss-now.json"
PEOPLE_IN_SPACE_URL = "http://api.open-notify.org/astros.json"


def fetch_iss_location():
    """Fetch current latitude, longitude, and timestamp of the ISS."""
    response = requests.get(ISS_LOCATION_URL, timeout=10)
    response.raise_for_status()
    return response.json()

@st.cache_data(ttl=300)  # Cache astronaut data for 5 minutes
def fetch_people_in_space():
    """Fetch the current list of people in space and their spacecraft."""
    response = requests.get(PEOPLE_IN_SPACE_URL, timeout=10)
    response.raise_for_status()
    return response.json()


if st.button("🔄 Refresh Live Position"):
 st.rerun()



col1, col2 = st.columns([2, 1], gap="large")


# --- Column 1: Live Location ---
with col1:
    st.subheader("Current ISS Location")
    try:
       # Call ISS location from iss module
       # as iss.fetch_iss_location()
       # parse it into lat and lon variables as float
       location_data = fetch_iss_location()
       lat = float(location_data["iss_position"]["latitude"])
       lon = float(location_data["iss_position"]["longitude"])

       m1, m2 = st.columns(2)
       m1.metric("Latitude", f"{lat:.4f}°")
       m2.metric("Longitude", f"{lon:.4f}°")

       # this is for showing satellite position on map
       # do not change it
       delta = 25
       min_lon = max(-180.0, lon - delta)
       max_lon = min(180.0, lon + delta)
       min_lat = max(-85.0, lat - delta)
       max_lat = min(85.0, lat + delta)
       components.iframe(
          f"https://www.openstreetmap.org/export/embed.html"
          f"?bbox={min_lon}%2C{min_lat}%2C{max_lon}%2C{max_lat}"
          f"&layer=mapnik&marker={lat}%2C{lon}", height=450
       )

    except requests.RequestException as e:
       st.error(f"Failed to fetch ISS location {e}")

# --- Column 2: People in Space ---
with col2:
    st.subheader("👨‍🚀 People Currently in Space")
    try:
        # Call api to check people in space
        # as iss.fetch_people_in_space()
        # fill variables astro_data, total_people, people_list
        astro_data = fetch_people_in_space()
        people_list = astro_data.get("people", [])
        total_people = astro_data.get("number", len(people_list))

        st.metric("Total Humans in Orbit", total_people)

        print(people_list)
        if people_list:
            st.table(people_list)
        else:
            st.info("No astronaut data available at the moment.")
    except requests.RequestException as e:
        st.error(f"Failed to fetch astronaut data: {e}")