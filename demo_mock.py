import time
import json
import random

def simulate_step(name, duration=1.5):
    print(f"[*] {name}...", end="", flush=True)
    time.sleep(duration)
    print(" [DONE]")

def demo():
    print("="*60)
    print("       ReelRecall - EPHEMERAL TO ESSENTIAL (DEMO)       ")
    print("="*60)
    print("\n[INPUT] Shared Reel: https://www.instagram.com/reels/DA0f8_lS-Xn/")
    print("-" * 60)

    simulate_step("Initializing Scraper Service")
    simulate_step("Bypassing Instagram Cookie Wall (Home IP via Cloudflare)")
    simulate_step("Downloading High-Quality Stream (yt-dlp)")
    simulate_step("Executing Multimodal Pre-processing (FFmpeg 480p/2FPS)")
    
    print("\n[AI] Uploading to Gemini 1.5 Flash (Files API)...")
    time.sleep(2)
    print("[AI] Analyzing Video Temporal Context...")
    simulate_step("Extracting Ingredients & Steps", 3)
    
    extraction = {
        "title": "Crispy Parmesan Garlic Potatoes",
        "creator": "TheFoodGeek",
        "category": "Recipe",
        "summary": "A fast and highly addictive side dish featuring crispy-skinned potatoes tossed in a rich parmesan and garlic butter emulsion.",
        "details": {
            "ingredients": [
                "500g Baby Potatoes",
                "1/2 cup Grated Parmesan",
                "3 cloves Garlic (minced)",
                "2 tbsp Salted Butter",
                "Fresh Parsley",
                "1 tsp Smoked Paprika"
            ],
            "steps": [
                "1. Halve the baby potatoes and parboil for 8 minutes.",
                "2. Toss with paprika and garlic butter.",
                "3. Spread parmesan cheese on a baking tray.",
                "4. Press potatoes cut-side down into the cheese.",
                "5. Bake at 200C for 15-20 minutes until golden and crispy."
            ]
        }
    }

    print("\n--- AI EXTRACTION RESULT ---")
    print(json.dumps(extraction, indent=2))
    print("-" * 60)

    simulate_step("Formatting Document (fpdf2)")
    simulate_step("Routing to Telegram Bot API")

    print("\n[SUCCESS] Document 'DA0f8_lS-Xn.pdf' sent to Telegram!")
    print("Check your Telegram chat for the formatted recipe! 🚀")
    print("="*60)

if __name__ == "__main__":
    demo()
