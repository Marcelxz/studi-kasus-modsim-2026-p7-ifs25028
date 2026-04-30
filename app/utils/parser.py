import json
import re

def parse_llm_response(result):
    try:
        # 1. Mengambil teks balasan AI. 
        # API Groq menyimpan teksnya di dalam struktur 'choices' -> 'message' -> 'content'
        if isinstance(result, dict) and "choices" in result:
            content = result["choices"][0]["message"]["content"]
        else:
            content = result.get("response") or result

        # Jadikan string untuk berjaga-jaga
        content = str(content)

        # 2. Hapus markdown code fence: ```json ... ``` (Jika AI tidak sengaja menambahkannya)
        content = re.sub(r"```json\n|\n```|```", "", content).strip()

        # 3. Ubah string JSON menjadi dictionary Python
        parsed = json.loads(content)

        # 4. Ambil array kalimat pembukanya (di prompt kita atur key-nya bernama "data")
        return parsed.get("data", [])

    except Exception as e:
        raise Exception(f"Invalid JSON from LLM: {str(e)}")