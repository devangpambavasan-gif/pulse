import requests
from datetime import date

def get_weather(city="Thiruvananthapuram"):
    """
    [span_2](start_span)Fetch today's weather summary from wttr.in as plain text[span_2](end_span).
    """
    url = f"https://wttr.in/{city}?format=3"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text.strip()
    except Exception as e:
        return "Weather unavailable (API error)"

def get_quote():
    """
    [span_3](start_span)Fetch a random motivational quote from ZenQuotes API[span_3](end_span).
    """
    url = "https://zenquotes.io/api/random"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        quote = data[0]['q']
        author = data[0]['a']
        return f'"{quote}" - {author}'
    except Exception as e:
        return "Quote unavailable (API error)"

def build_summary():
    """
    [span_4](start_span)Assemble the full daily summary layout from all data sources[span_4](end_span).
    """
    today = date.today().strftime("%B %d, %Y")
    weather = get_weather()
    quote = get_quote()
    
    summary = f"""
====================================
PULSE Daily Summary
{today}
====================================

WEATHER
-------
{weather}

TODAY'S QUOTE
-------------
{quote}
====================================
"""
    return summary

def run():
    """
    Main entry point. [span_5](start_span)[span_6](start_span)Orchestrates building, printing, and saving the summary[span_5](end_span)[span_6](end_span).
    """
    summary = build_summary()
    print(summary)
    
    # [span_7](start_span)Save the summary as a local text file artifact[span_7](end_span)
    with open("daily_summary.txt", "w", encoding="utf-8") as f:
        f.write(summary)
        
    print("Pulse ran successfully.")

if __name__ == "__main__":
    run()