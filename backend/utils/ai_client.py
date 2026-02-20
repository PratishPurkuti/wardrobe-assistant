import os
import json
from groq import Groq

def generate_outfit(wardrobe, weather_info, current_outfit=None, is_swap=False):
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("Using mock outfit because GROQ_API_KEY is not set.")
        return _get_mock_outfit(wardrobe)
        
    client = Groq(api_key=api_key)
    prompt = _build_prompt(wardrobe, weather_info, current_outfit, is_swap)
    
    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a men's virtual stylist. You strictly output valid JSON. Do not include markdown formatting or extra text outside the JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            response_format={"type": "json_object"}
        )
        content = completion.choices[0].message.content
        return json.loads(content)
    except Exception as e:
        print("Groq API Error:", str(e))
        return {"error": "Failed to generate outfit", "details": str(e)}

def _build_prompt(wardrobe, weather_info, current_outfit, is_swap):
    wardrobe_str = json.dumps(wardrobe.get("items", []))
    prompt = f"""
    Given the following wardrobe:
    {wardrobe_str}
    
    And the current weather: {weather_info.get('condition', 'warm')} ({weather_info.get('temperature', 20)}°C), time of day: {"Day" if weather_info.get('is_day') else "Night"}.
    
    Please suggest an outfit consisting of items from the wardrobe that suit this weather.
    Output ONLY a JSON object with the following structure. You MUST select an item for "top" and "bottom".
    If no suitable item exists, pick the best available item from the wardrobe.
    {{
        "top": {{"id": "item_id", "type": "...", "color": "..."}},
        "bottom": {{"id": "item_id", "type": "...", "color": "..."}},
        "outerwear": {{"id": "item_id", "type": "...", "color": "..."}} // optional, can be null
    }}
    """
    if is_swap and current_outfit:
        prompt += f"\n\nThe user wants an ALTERNATIVE to this outfit: {json.dumps(current_outfit)}. Pick different items if possible."
        
    return prompt

def _get_mock_outfit(wardrobe):
    items = wardrobe.get("items", [])
    top = next((item for item in items if item.get("category") == "tops"), None)
    bottom = next((item for item in items if item.get("category") == "bottoms"), None)
    outer = next((item for item in items if item.get("category") == "outerwear"), None)
    
    return {
        "top": top,
        "bottom": bottom,
        "outerwear": outer
    }
