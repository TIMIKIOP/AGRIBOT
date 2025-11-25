import subprocess
import time
import os

print("\n🚀 Starting AGRIBOT Backend Servers...\n")

# All backend Flask servers
scripts = [
    ("🌿 Disease Detection API", "disease_api.py"),
    ("📰 News API", "news_api.py"),
    ("🧪 Labs API", "labs_api.py"),
    ("☁️ Weather API", "weather_api.py"),
    ("🌾 Crop Recommendation API", "crop_api.py"),
]

# Open each script in a new command window
for name, script in scripts:
    print(f"▶️ Launching {name}...")
    subprocess.Popen(["start", "cmd", "/k", f"cd /d {os.getcwd()} && python {script}"], shell=True)
    time.sleep(2)  # small delay between launches

print("\n✅ All APIs launched successfully!\n")
print("Now start frontend server:\n")
print("👉 python -m http.server 5500 (in agribot_site folder)\n")
print("Then open: http://127.0.0.1:5500/dashboard.html\n")
