import asyncio
from email.quoprimime import quote
import os
from typing import Optional, Any, Dict
from xmlrpc import client

from click import style
import httpx
from openai import base_url
from utils import load_env


async def create_async(
    *,
    style: str = "ציור שמן סוריאליסטי",
    quote: str,
    typography_style: str = "Glowing Neon Hebrew Letters",
    custom_art_style: str,
    aspect_ratio: str = "1:1",
    size: str = "1024x1024",
    # base64_image: str,
    # refinement_prompt: str,
    timeout: Optional[float] = 120.0,
) -> Dict[str, Any]:

    load_env()
    base_url = "https://agentposterfunction-142333217300.europe-west1.run.app"
    print("BASE URL USED:", repr(base_url))
    print(f"Using API URL: {base_url}")
    payload = {
        "style": style,
        "quote": quote,
        "typography_style": typography_style,
        "custom_art_style": custom_art_style,
        "aspect_ratio": aspect_ratio,
        "size": size,
        # "base64_image": base64_image,
        # "refinement_prompt": refinement_prompt,
    }
    print(payload)
    async with httpx.AsyncClient(timeout=timeout) as client:
        print("RAW ENV VALUE:", repr(os.getenv("MALKABRUK_API_URL")))
        print("FINAL BASE_URL:", repr(base_url))
        resp = await client.post(base_url, json=payload)
    
    print(f"Status Code: {resp.status_code}")
    print(f"Response Text: {resp.text}")
    
    try:
        response_data = resp.json()
        print(f"Response JSON: {response_data}")
    except Exception as e:
        print(f"Error parsing JSON: {e}")
        response_data = {"text": resp.text, "status_code": resp.status_code}
    
    resp.raise_for_status()
    return response_data

__all__ = ["create_async"]