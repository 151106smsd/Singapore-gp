# -*- coding: utf-8 -*-
"""
Created on Sun May  4 12:09:55 2025

@author: Moksh
"""

import fastf1
from fastf1.ergast import Ergast
import pandas as pd

# Set up FastF1
fastf1.Cache.enable_cache(r"C:\New folder\cache")  # Set your path here

# Load session data
year = 2025
gp_name = 'Singapore'
session = fastf1.get_session(year, gp_name, 'R')
session.load()

print(f"===== {gp_name} GP {year} - Race Summary =====\n")

# 1. 🏁 Race Winner
winner_lap = session.laps.pick_fastest()
race_winner = winner_lap['Driver']
print(f"🏁 Race Winner: {race_winner}")

# 2. 🥇 Pole Sitter (from Qualifying)
quali = fastf1.get_session(year, gp_name, 'Q')
quali.load()
pole_lap = quali.laps.pick_fastest()
pole_sitter = pole_lap['Driver']
print(f"🥇 Pole Position: {pole_sitter}")

# 3. ⏱ Fastest Lap in Race
fastest_lap = session.laps.pick_fastest()
print(f"⏱ Fastest Lap: {fastest_lap['Driver']} - {fastest_lap['LapTime']}")

# 4. 🔚 DNFs (Drivers who didn't finish)
dnf_drivers = session.laps[session.laps['PitInTime'].isnull()]['Driver'].unique()
print(f"💀 DNFs: {', '.join(dnf_drivers) if len(dnf_drivers) else 'None'}")

# 5. 🧊 Team Result Summary (Top 5)
laps = session.laps.pick_quicklaps()
summary = laps.groupby('Driver').agg({
    'LapTime': 'min',
    'Team': 'first'
}).sort_values('LapTime').head(5)

print("\n🏎 Top 5 Driver LapTimes:")
print(summary)

# 6. Full Race Classification (Optional)
# ergast = Ergast()
# results = ergast.get_race_results(year, session.event.RoundNumber)
# print(results)
