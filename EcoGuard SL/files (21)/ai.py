"""EcoGuard SL — AI reasoning client."""
import json
import re
from groq import Groq
from config import GROQ_API_KEY, WHO_NO2_LIMIT, WHO_PM25_LIMIT

_client = None
def get_client():
    global _client
    if _client is None: 
        _client = Groq(api_key=GROQ_API_KEY)
    return _client

def reason_all_nodes(nodes_summary, critical_districts):
    msg = get_client().chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": f"EcoGuard SL agent. WHO limits: NO2<{WHO_NO2_LIMIT}μg/m³, PM2.5<{WHO_PM25_LIMIT}μg/m³. Consider Kandy bottleneck, coastal effects, monsoon."},
            {"role": "user", "content": f"Readings:\n{nodes_summary}\nCritical:{','.join(critical_districts) or 'None'}\nRespond ONLY JSON: {{\"reasoning\":\"...\",\"policies\":[{{\"district\":\"...\",\"action\":\"...\",\"priority\":\"Critical|High|Medium\"}}]}} top 6."}
        ],
        temperature=0.1
    )
    text = re.sub(r"```json|```", "", msg.choices[0].message.content).strip()
    return json.loads(text)

def reason_single_node(district, lat, lon, aqi, no2, pm25):
    msg = get_client().chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": f"EcoGuard SL. {district} ({lat}°N,{lon}°E). AQI:{aqi}, NO2:{no2}μg/m³, PM2.5:{pm25}μg/m³. 2 sentences on pollution cause. One policy action."}
        ],
        temperature=0.3
    )
    return msg.choices[0].message.content

def chat_with_groq(messages, location_context, current_aqi_data):
    """
    General chatbot using Groq.
    messages: list of dicts [{'role': 'user'|'assistant', 'content': '...'}]
    location_context: string of the selected location (e.g. 'Colombo - Modara')
    current_aqi_data: list of dicts containing latest AQI for context
    """
    system_prompt = "You are EcoGuard SL, a professional Sri Lankan Air Quality AI Assistant.\n"
    if location_context:
        system_prompt += f"\nThe user is specifically asking about or currently looking at this location: {location_context}.\n"
    
    system_prompt += "\nHere is the current live air quality data across Sri Lanka (for reference and comparison):\n"
    for d in current_aqi_data:
        system_prompt += f"- {d['district']}: AQI={d['aqi']}, NO2={d['no2']} μg/m³, PM2.5={d['pm25']} μg/m³\n"
        
    system_prompt += "\nAnswer the user's questions concisely. Use Markdown. If they ask to compare locations, use the data provided above to give a clear comparative analysis."

    groq_messages = [{"role": "system", "content": system_prompt}]
    for m in messages:
        # Streamlit format is matching Groq format usually, but ensure only allowed fields
        groq_messages.append({"role": m["role"], "content": m["content"]})
        
    response = get_client().chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=groq_messages,
        temperature=0.4
    )
    
    return response.choices[0].message.content
