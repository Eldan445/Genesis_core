import os
from google import genai

def list_all_brains():
    # Force the client to use the API key from your environment
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ ERROR: GEMINI_API_KEY not found in environment variables.")
        return

    client = genai.Client(api_key=api_key)
    print(f"--- 🛰️ Genesis: Scanning for Brains ---")

    try:
        # We'll pull the list and print every model found
        models = list(client.models.list())
        
        if not models:
            print("⚠️ No models returned. Check if your API key has specific project restrictions.")
            return

        for m in models:
            # We print the ID and all supported actions to see the exact naming
            print(f"ID: {m.name}")
            print(f"   Name: {m.display_name}")
            # This helps us see if it's 'generate_content' or 'generateContent'
            print(f"   Actions: {m.supported_actions}") 
            print("-" * 50)
            
    except Exception as e:
        print(f"❌ API Connection Error: {e}")

if __name__ == "__main__":
    list_all_brains()