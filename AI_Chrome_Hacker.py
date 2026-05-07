import os
import shutil
import json
import winreg
import sys
from pathlib import Path

# Εγκατάσταση/Εισαγωγή colorama για χρώματα στα Windows CMD
try:
    from colorama import init, Fore, Style, Back
    init(autoreset=True) # Αυτόματο reset χρωμάτων σε κάθε print
except ImportError:
    print("Παρακαλώ εγκαταστήστε το colorama: pip install colorama")
    sys.exit(1)

# ============================================
# CONFIG
# ============================================

DRY_RUN = False
VERBOSE = True

CHROME_PATHS = [
    Path(os.getenv("LOCALAPPDATA", "")) / "Google/Chrome/User Data",
    Path(os.getenv("PROGRAMFILES", "")) / "Google/Chrome/Application",
    Path(os.getenv("PROGRAMFILES(X86)", "")) / "Google/Chrome/Application",
]

AI_KEYWORDS = [
    "optimization_guide", "on_device", "model", "models", 
    "machine_learning", "ml", "translate_kit", "tflite", 
    "gemini", "ai", "language_detection", "prediction", "tensorflow",
]

# ============================================
# LOGGING (Hacker Style)
# ============================================

def log(msg):
    print(f"{Fore.CYAN}[{Fore.WHITE}*{Fore.CYAN}] {msg}")

def success(msg):
    print(f"{Fore.GREEN}[{Fore.WHITE}+{Fore.GREEN}] {Style.BRIGHT}{msg}")

def warning(msg):
    print(f"{Fore.YELLOW}[{Fore.WHITE}!{Fore.YELLOW}] {msg}")

def error(msg):
    print(f"{Fore.RED}[{Fore.WHITE}-{Fore.RED}] {Style.BRIGHT}{msg}")

def banner():
    print(Fore.GREEN + Style.BRIGHT + "=" * 60)
    print(Fore.GREEN + r"""
    CHROME AI PURGE TOOL v1.0
    [☠] System Cleanup & Policy Injection
    """)
    print(Fore.GREEN + "=" * 60 + "\n")

# ============================================
# FILE DISCOVERY
# ============================================

def is_ai_related(path: Path):
    name = path.name.lower()
    return any(keyword in name for keyword in AI_KEYWORDS)

def scan_for_ai_files():
    findings = []
    for base in CHROME_PATHS:
        if not base.exists():
            continue

        log(f"Scanning Sector: {Fore.WHITE}{base}")
        try:
            for root, dirs, files in os.walk(base):
                for d in dirs:
                    p = Path(root) / d
                    if is_ai_related(p):
                        findings.append(p)
                for f in files:
                    p = Path(root) / f
                    if is_ai_related(p):
                        findings.append(p)
        except Exception as e:
            error(f"Scan Breach Failed: {e}")
    return findings

# ============================================
# DELETE FILES
# ============================================

def remove_path(path: Path):
    try:
        if DRY_RUN:
            warning(f"SIMULATION: Would purge {path}")
            return

        if path.is_dir():
            shutil.rmtree(path, ignore_errors=True)
        else:
            path.unlink(missing_ok=True)
        
        # Μικρό "εφέ" για το μάτι
        print(f"{Fore.RED}[PURGED] {Fore.WHITE}{path}")

    except Exception as e:
        error(f"Access Denied: {path} | {e}")

# ============================================
# CHROME POLICIES & REGISTRY
# ============================================

POLICY_PATH = r"SOFTWARE\Policies\Google\Chrome"
POLICIES = {
    "OptimizationGuideEnabled": 0,
    "TranslateEnabled": 0,
    "AutofillAddressEnabled": 0,
    "AutofillCreditCardEnabled": 0,
    "SearchSuggestEnabled": 0,
    "SpellcheckEnabled": 0,
    "MetricsReportingEnabled": 0,
    "PasswordManagerEnabled": 0,
}

def backup_registry():
    backup = {}
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, POLICY_PATH, 0, winreg.KEY_READ)
        i = 0
        while True:
            try:
                name, value, _ = winreg.EnumValue(key, i)
                backup[name] = value
                i += 1
            except OSError:
                break
        with open("chrome_policy_backup.json", "w") as f:
            json.dump(backup, f, indent=4)
        success("Registry evidence backed up to JSON")
    except FileNotFoundError:
        warning("No existing policies found to backup")
    except Exception as e:
        error(f"Backup Aborted: {e}")

def apply_policies():
    try:
        key = winreg.CreateKey(winreg.HKEY_LOCAL_MACHINE, POLICY_PATH)
        for name, value in POLICIES.items():
            if DRY_RUN:
                warning(f"SIMULATION: Set {name} to {value}")
                continue
            winreg.SetValueEx(key, name, 0, winreg.REG_DWORD, value)
            success(f"Policy Injected: {name}")
        winreg.CloseKey(key)
    except PermissionError:
        error("CRITICAL: Root privileges (Admin) required for Registry injection!")
    except Exception as e:
        error(f"Injection Failed: {e}")

def disable_component_updates():
    try:
        key = winreg.CreateKey(winreg.HKEY_LOCAL_MACHINE, POLICY_PATH)
        if not DRY_RUN:
            winreg.SetValueEx(key, "ComponentUpdatesEnabled", 0, winreg.REG_DWORD, 0)
        success("Component Updates: DISABLED")
    except Exception as e:
        error(f"Update Killswitch Failed: {e}")

# ============================================
# MAIN EXPLOIT RUN
# ============================================

def main():
    banner()
    
    findings = scan_for_ai_files()

    if not findings:
        warning("No AI modules detected in the target paths.")
    else:
        success(f"Targeting {len(findings)} AI-related assets...")
        print("-" * 60)
        for item in findings:
            remove_path(item)
        print("-" * 60)

    print()
    log("Infiltrating Registry...")
    backup_registry()
    apply_policies()
    disable_component_updates()

    print("\n" + Fore.GREEN + Style.BRIGHT + "[-] OPERATION COMPLETE.")
    warning("REBOOT CHROME TO APPLY CHANGES.")
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()