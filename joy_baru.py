import requests
import pyttsx3
import subprocess
import os

# Inisialisasi Suara Balasan (Text-to-Speech)
engine = pyttsx3.init()
engine.setProperty('rate', 175)

def bicara(teks):
    print(f"\nJoy: {teks}")
    engine.say(teks)
    engine.runAndWait()

def eksekusi_perintah_sistem(perintah):
    perintah_lower = perintah.lower()
    if "buka notepad" in perintah_lower:
        bicara("Membuka Notepad untuk Anda.")
        subprocess.Popen(["notepad.exe"])
        return True
    elif "buka kalkulator" in perintah_lower:
        bicara("Membuka Kalkulator.")
        subprocess.Popen(["calc.exe"])
        return True
    elif "buka browser" in perintah_lower or "buka chrome" in perintah_lower:
        bicara("Membuka peramban web.")
        os.system("start msedge")
        return True
    return False

def tanya_joy(pesan):
    url = "http://localhost:11434/api/chat"
    payload = {
        "model": "llama3.2",
        "messages": [
            {"role": "system", "content": "Namamu adalah Joy, asisten pribadi AI offline untuk laptop Windows. Jawablah dengan singkat, padat, dan ramah dalam bahasa Indonesia."},
            {"role": "user", "content": pesan}
        ],
        "stream": False
    }
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            hasil = response.json()
            return hasil.get("message", {}).get("content", "Maaf, tidak ada respons.")
        else:
            return "Terjadi kesalahan pada server lokal Joy."
    except Exception as e:
        return f"Gagal terhubung ke Joy: {e}"

if __name__ == "__main__":
    bicara("Halo! Saya Joy, asisten pribadi AI kamu. Ketik perintahmu di bawah ya.")
    
    while True:
        try:
            perintah = input("\nAnda: ")
            
            if not perintah.strip():
                continue
                
            if "keluar" in perintah.lower() or "selesai" in perintah.lower():
                bicara("Sampai jumpa!")
                break
            
            # Cek apakah perintah untuk membuka aplikasi sistem
            sudah_dieksekusi = eksekusi_perintah_sistem(perintah)
            
            # Jika bukan perintah sistem, tanyakan ke model Llama 3.2
            if not sudah_dieksekusi:
                print("Joy sedang berpikir...")
                jawaban = tanya_joy(perintah)
                bicara(jawaban)
                
        except KeyboardInterrupt:
            print("\n")
            bicara("Sampai jumpa!")
            break