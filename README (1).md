# Punjab Weather Chatbot

A rule-based command-line chatbot written in Python that answers weather questions for **65 cities of Punjab** (50 in Pakistani Punjab, 15 in Indian Punjab).

> **Note:** This is a learning project. All weather values are **hardcoded sample data**, not live data. It does not connect to any weather API or satellite service. Do not use it for real weather decisions.

## Features

- Temperature lookup for 65 Punjab cities
- City aliases (for example `lhr`, `fsd`, `rwp`, `mlt`)
- Keyword-based intent detection using regular expressions (rain, humidity, wind, forecast)
- Friendly fallback reply for unknown questions
- Pure Python, no external libraries

## Requirements

- Python 3.6 or newer
- No `pip install` needed (uses only the built-in `re` module)

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/punjab-weather-chatbot.git
   cd punjab-weather-chatbot
   ```
2. Run the bot:
   ```bash
   python weather_chatbot.py
   ```
3. Type `exit`, `quit` or `bye` to stop.

## Example

```
You: weather in Lahore
Bot: The current temperature in Lahore is 28°C.

You: fsd temp
Bot: The current temperature in Faisalabad is 32°C.

You: hello
Bot: I'm a simple weather bot for Punjab cities. Please ask about temperature (e.g., 'weather in Lahore'), rain, humidity, or wind.
```

## How It Works

1. `extract_city()` looks for a city name or alias in the message.
2. If no city is found, `classify_intent()` uses regex keywords to detect rain, humidity, wind or forecast questions.
3. The bot replies with a predefined response.

## Limitations

- Weather data is fixed and never changes.
- Rain, humidity, wind and forecast replies are the same for every city.
- Only exact city names and listed aliases are recognised (no spelling correction).
- It is not an AI model. It only matches keywords.

## Ideas for Improvement

- Connect to a real weather API (for example OpenWeatherMap)
- Add per-city humidity and wind data
- Handle questions like "Will it rain in Multan tomorrow?"
- Add fuzzy matching for misspelled city names

## Project Structure

```
punjab-weather-chatbot/
├── weather_chatbot.py
├── README.md
└── LICENSE
```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
