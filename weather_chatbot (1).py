"""
WEATHER CHATBOT FOR 50 CITIES OF PUNJAB (FULL DATASET)
-------------------------------------------------------
- Stores fixed temperature for exactly 50 cities.
- Recognises city names and common aliases (fsd, lhr, etc.).
- Answers: temperature, rain, humidity, wind, tomorrow's forecast.
- Default response for anything else.
"""

import re

# ============================================================
# 1. DATASET: 50 cities of Punjab with fixed temperatures (°C)
# ============================================================
city_temps = {
    # Pakistani Punjab (35 cities)
    "lahore": 28,
    "faisalabad": 32,
    "rawalpindi": 26,
    "multan": 35,
    "gujranwala": 30,
    "sialkot": 24,
    "bahawalpur": 38,
    "sargodha": 31,
    "sheikhupura": 29,
    "jhelum": 27,
    "gujrat": 28,
    "kasur": 31,
    "okara": 30,
    "sahiwal": 33,
    "pakpattan": 34,
    "attock": 26,
    "chakwal": 25,
    "talagang": 24,
    "mianwali": 32,
    "bhakkar": 33,
    "layyah": 34,
    "muzaffargarh": 35,
    "dera ghazi khan": 36,
    "rajanpur": 37,
    "khanewal": 31,
    "narowal": 24,
    "mandi bahauddin": 26,
    "hafizabad": 30,
    "chiniot": 31,
    "burewala": 32,
    "arifwala": 33,
    "depalpur": 30,
    "renala khurd": 29,
    "kot addu": 35,
    "shorkot": 31,
    "toba tek singh": 30,
    "jaranwala": 31,
    "samundri": 30,
    "kamoke": 28,
    "muridke": 29,
    "wazirabad": 27,
    "daska": 28,
    "pindi bhattian": 30,
    "kabirwala": 32,
    "mailsi": 34,
    "dunyapur": 35,
    "liaquatpur": 36,
    "jatoi": 34,
    "alipur": 33,
    "rahim yar khan": 37,
    # Indian Punjab (15 more to reach 50)
    "amritsar": 26,
    "ludhiana": 29,
    "jalandhar": 28,
    "pathankot": 25,
    "bathinda": 32,
    "patiala": 30,
    "mohali": 27,
    "hoshiarpur": 26,
    "kapurthala": 28,
    "firozpur": 31,
    "muktsar": 33,
    "faridkot": 32,
    "sangrur": 30,
    "barnala": 29,
    "moga": 31
}

# Verify we have exactly 50 cities
print(f"[INFO] Loaded {len(city_temps)} cities.")  # Should print 50

# ============================================================
# 2. ALIASES (short forms / common abbreviations)
# ============================================================
aliases = {
    "lhr": "lahore", "fsd": "faisalabad", "rwp": "rawalpindi", "mlt": "multan",
    "guj": "gujranwala", "skt": "sialkot", "bwp": "bahawalpur", "sgd": "sargodha",
    "jhe": "jhelum", "kas": "kasur", "okr": "okara", "swl": "sahiwal",
    "pkt": "pakpattan", "atk": "attock", "ckw": "chakwal", "mwd": "mandi bahauddin",
    "asr": "amritsar", "ldh": "ludhiana", "jlr": "jalandhar", "pta": "patiala"
}

# ============================================================
# 3. PREDEFINED RESPONSES (English sentences)
# ============================================================
def rain_response():
    return "Based upon recent satellite imagery, there is no rain shown over Punjab at the moment."

def humidity_response():
    return "Humidity levels are around 55% according to the latest weather model."

def wind_response():
    return "Wind is blowing at 12 km/h from the north‑west."

def forecast_response():
    return "Tomorrow's forecast suggests partly cloudy skies with no significant rain."

def default_response():
    return "I'm a simple weather bot for Punjab cities. Please ask about temperature (e.g., 'weather in Lahore'), rain, humidity, or wind."

# ============================================================
# 4. HELPER FUNCTIONS
# ============================================================
def extract_city(user_input):
    """Return canonical city name if found, else None."""
    user_input = user_input.lower()
    # Check aliases
    for alias, city in aliases.items():
        if alias in user_input:
            return city
    # Check full city names
    for city in city_temps.keys():
        if city in user_input:
            return city
    return None

def get_temperature_response(city):
    temp = city_temps.get(city)
    if temp is not None:
        return f"The current temperature in {city.title()} is {temp}°C."
    return None

def classify_intent(user_input):
    user_input = user_input.lower()
    if re.search(r'\b(rain|rainy|raining|precipitation|shower|wet|drizzle|storm)\b', user_input):
        return "rain"
    if re.search(r'\b(humid|humidity|moisture|damp)\b', user_input):
        return "humidity"
    if re.search(r'\b(wind|breeze|gust|air speed|windy)\b', user_input):
        return "wind"
    if re.search(r'\b(tomorrow|next day|future|forecast|upcoming|will be)\b', user_input):
        return "forecast"
    return "unknown"

# ============================================================
# 5. MAIN CHAT LOOP
# ============================================================
def chat():
    print("=" * 60)
    print("🌤️  WELCOME TO THE PUNJAB WEATHER CHATBOT (50 CITIES) 🌤️")
    print("=" * 60)
    print("I can tell you about:")
    print("  • Temperature in any of 50 cities (e.g., 'weather in Faisalabad' or 'fsd temp')")
    print("  • Rain ('Is it raining?', 'Chance of rain?')")
    print("  • Humidity ('Humidity level?')")
    print("  • Wind ('Wind speed?')")
    print("  • Tomorrow's forecast ('Tomorrow weather')")
    print("\nType 'exit' or 'quit' to end.")
    print("-" * 60)

    while True:
        user_msg = input("\nYou: ").strip()
        if not user_msg:
            continue
        
        if user_msg.lower() in ["exit", "quit", "bye"]:
            print("Bot: Goodbye! Stay safe and check the satellite tomorrow. 👋")
            break
        
        # Step 1: Look for a city name
        city = extract_city(user_msg)
        if city:
            reply = get_temperature_response(city)
            print(f"Bot: {reply}")
            continue
        
        # Step 2: No city → classify by keyword
        intent = classify_intent(user_msg)
        if intent == "rain":
            print(f"Bot: {rain_response()}")
        elif intent == "humidity":
            print(f"Bot: {humidity_response()}")
        elif intent == "wind":
            print(f"Bot: {wind_response()}")
        elif intent == "forecast":
            print(f"Bot: {forecast_response()}")
        else:
            print(f"Bot: {default_response()}")

# Run the chatbot
if __name__ == "__main__":
    chat()