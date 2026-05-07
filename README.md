# 💀 Chrome AI Purge Tool

A specialized Python utility designed to **de-bloat** Google Chrome by aggressively removing on-device AI models, disabling machine learning components, and injecting group policies to prevent their re-installation.

---

## 📸 Preview
![Tool Interface](screen/screenshot.jpg)

---

## ⚡ Features
* **Deep Scanner**: Recursively hunts for Gemini, TensorFlow Lite, and Optimization Guide modules within User Data and Program Files.
* **Force Purge**: Deletes AI-related binaries and model directories that consume disk space and resources.
* **Policy Injection**: Automatically modifies the Windows Registry to disable:
    * `OptimizationGuideEnabled`
    * `TranslateEnabled`
    * `ComponentUpdatesEnabled` (Stops Chrome from auto-downloading the models again)
* **Safety First**: Automatically creates a `chrome_policy_backup.json` before making any registry changes.

---

## 🚀 Installation

1. **Clone the repository** (or save the script):
   ```bash
   git clone [https://github.com/yourusername/chrome-ai-purge.git](https://github.com/yourusername/chrome-ai-purge.git)
   cd chrome-ai-purge
   ```
2. **Install Dependencies**:
   This tool uses `colorama` for the terminal interface.
   ```bash
   pip install colorama
   ```
## 🛠 Usage

> [!CAUTION]
> **Administrator Privileges Required**: Since the tool modifies `HKEY_LOCAL_MACHINE` and system folders, you must run your terminal as an Administrator.

1. Close Google Chrome completely.
2. Run the script:
   ```bash
   python AI_Chrome_Hacker.py
   ```
3. Restart your computer to ensure all Registry changes and file locks are cleared.

## ⚙️ Configuration
You can toggle `DRY_RUN = True` at the top of the script to simulate the cleanup without actually deleting files or changing the registry.

---

## 📜 Disclaimer
*This tool is provided for educational and system optimization purposes. Modifying the Windows Registry and deleting application files can cause instability if not handled correctly. Use at your own risk.*

---

**Operation Complete. Stay Private.** 🕶️
   
   