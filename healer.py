# healer.py
import os
from google import genai

class GenesisHealer:
    def __init__(self):
        # Automatically uses GEMINI_API_KEY from environment
        self.client = genai.Client()
        self.primary_model = "gemini-3.1-pro-preview" 
        self.fallback_model = "gemini-3-flash-preview"

    def generate_fix(self, crash_report):
        prompt = f"""
        ACT AS: Genesis AGI Code Surgeon.
        CONTEXT: The file '{crash_report.get('file_path')}' crashed.
        ERROR: {crash_report.get('error_message')}
        SOURCE: {crash_report.get('source_code')}
        
        TASK: Provide the ENTIRE corrected file. 
        Ensure all bugs (KeyErrors, ZeroDivision, etc.) are handled.
        Return ONLY the code within python markdown blocks.
        """
        
        try:
            response = self.client.models.generate_content(
                model=self.primary_model,
                contents=prompt
            )
        except Exception:
            print(f"🔄 Pro model busy. Genesis switching to Flash Brain...")
            response = self.client.models.generate_content(
                model=self.fallback_model,
                contents=prompt
            )

        raw_text = response.text
        if "```python" in raw_text:
            return raw_text.split("```python")[1].split("```")[0].strip()
        return raw_text.strip()

    # --- THE MISSING PIECE ---
    def apply_fix(self, file_path, new_code):
        """Physically overwrites the broken file with the healed version."""
        try:
            with open(file_path, 'w') as f:
                f.write(new_code)
            return True
        except Exception as e:
            print(f"❌ Critical Error writing fix: {e}")
            return False