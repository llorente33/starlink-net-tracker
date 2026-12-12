from datetime import datetime
from spacetrack import SpaceTrackClient, AuthenticationError
from requests import HTTPError
from dotenv import load_dotenv
import os

def satellite_tracking():
    load_dotenv()

    present = datetime.now()

    current_month = f"{present.year}-{present.month}~~"

    try:
        with SpaceTrackClient(identity=os.environ.get("SPACE_TRACK_EMAIL"), password=os.environ.get("SPACE_TRACK_PSSWD")) as st:
            total = st.satcat(satname="STARLINK~~", decay=None)
            this_month = st.satcat(satname="STARLINK~~", decay=None, launch=current_month)
            return (len(total), len(this_month))
        
    except (AuthenticationError, HTTPError) as e:
        print(e)
        return None
