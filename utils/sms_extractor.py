import subprocess
import os
from tkinter import messagebox

def extract_sms():
    try:
        print("[INFO] Verificando dispositivo via ADB...")
        result = subprocess.check_output(['adb', 'devices']).decode().strip().split('\n')
        
        if len(result) <= 1 or 'device' not in result[1]:
            messagebox.showerror("Erro", "Nenhum dispositivo ADB encontrado.")
            return

        print("[INFO] Iniciando extração de SMS...")
        os.system('adb root')
        os.makedirs("data", exist_ok=True)

        output_path = os.path.join("data", "sms_backup.db")
        pull_command = f'adb pull /data/data/com.android.providers.telephony/databases/mmssms.db {output_path}'
        os.system(pull_command)

        if os.path.exists(output_path):
            messagebox.showinfo("Sucesso", f"SMS salvos em {output_path}")
        else:
            messagebox.showerror("Falha", "Não foi possível extrair o banco de dados.")

    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")
