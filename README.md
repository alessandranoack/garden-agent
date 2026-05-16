# 🌱 Garden Watering Agent

A smart garden assistant that sends you personalised watering recommendations for your plants. It considers your local weather, 30-day precipitation history, and each plant's individual watering needs — powered by Claude AI.
Run it manually each morning, or set it up to run automatically on a schedule (see Automating Daily Runs).

---

## How It Works

Each time it runs, the agent:
1. Fetches today's weather and the last 30 days of precipitation data for your location
2. Analyses your plants' watering needs against the weather data using Claude AI
3. Sends you a beautifully formatted email with personalised recommendations
4. Automatically updates each plant's last watered date if watering was recommended

---

## Prerequisites

- Python 3.10+
- A Gmail account
- An [Anthropic API key](https://console.anthropic.com)

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/garden-agent.git
cd garden-agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies

```bash
pip install requests anthropic python-dotenv markdown
```

### 4. Configure your environment variables

Create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your-anthropic-api-key
EMAIL_SENDER=your.gmail@gmail.com
EMAIL_PASSWORD=your-gmail-app-password
EMAIL_RECEIVER=your.email@example.com
```

> **Gmail app password:** Go to [myaccount.google.com](https://myaccount.google.com) → Security → App passwords. 2-Step Verification must be enabled.

### 5. Configure your garden

Edit `plants.json` with your location and plants:

```json
{
    "location": "Your City, Country",
    "postcode": "1234",
    "plants": [
        {
            "name": "carrots",
            "watering_frequency_days": 2,
            "last_watered": "2026-05-16"
        },
        {
            "name": "leaf salad",
            "watering_frequency_days": 1,
            "last_watered": "2026-05-16"
        }
    ]
}
```

- `watering_frequency_days` — how often the plant normally needs water
- `last_watered` — the last date you watered it (format: YYYY-MM-DD)

> **Note:** Location lookup is done by postcode using the [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api). For best results, use your postal code.

---

## Running the Agent

```bash
python main.py
```

You will receive an email with today's watering recommendations within a few seconds.

---

## Automating Daily Runs

### Windows (Task Scheduler)

1. Open Task Scheduler and click **Create Basic Task**
2. Set the trigger to **Daily** at your preferred time (e.g. 7:00 AM)
3. Set the action to **Start a program**:
   - Program: `C:\path\to\garden-agent\venv\Scripts\python.exe`
   - Arguments: `main.py`
   - Start in: `C:\path\to\garden-agent`

### Mac/Linux (cron)

```bash
crontab -e
```

Add this line to run at 7:00 AM daily:

```
0 7 * * * /path/to/garden-agent/venv/bin/python /path/to/garden-agent/main.py
```

---

## Project Structure

```
garden-agent/
├── main.py              # Entry point — orchestrates the full agent flow
├── weather.py           # Fetches weather data and coordinates from Open-Meteo
├── claude_client.py     # Handles communication with the Claude API
├── email_sender.py      # Sends the formatted watering advice via email
├── plants.json          # Your garden configuration and plant data
├── tests/               # Test files for each module
└── .env                 # Your secrets (not committed to Git)
```

---

## APIs Used

| API | Purpose | Cost |
|-----|---------|------|
| [Open-Meteo](https://open-meteo.com) | Weather & geocoding | Free |
| [Anthropic Claude](https://anthropic.com) | AI watering recommendations | ~$0.01/month |

---

## Future Plans

- Chatbot interface to add/remove plants interactively
- Smarter rain tracking across missed days
- Optional watering frequency — if not provided, Claude uses its general knowledge about the plant type

---

## License

MIT
