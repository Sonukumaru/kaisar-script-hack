# 🎰 Kaisar Lucky Spin Auto Script

Automated script for spinning the lucky wheel at [zero.kaisar.io](https://zero.kaisar.io).  
Supports multiple accounts, auto ticket buying, auto spinning, and target-based stopping.

---

## 🌟 Features

- ✅ Auto Balance Checker
- 🎟️ Auto Ticket Buyer (every 300 points)
- 🎰 Auto Lucky Spin (up to 500 per round)
- 🎯 Auto Stop when target is reached
- 🔐 Supports Multiple Tokens (accounts)

---

## 📲 How to Get Token (Step-by-Step)

### 🔍 English:

1. Download **Kiwi Browser** from Play Store:  
   📥 [Kiwi Browser - Play Store](https://play.google.com/store/apps/details?id=com.kiwibrowser.browser)

2. Open Kiwi and install this extension:  
   📦 [Telegram Bypass Extension](https://chrome.google.com/webstore/detail/telegram-bypass/jkhdphbpjeadmoebbbljblpllmafbfbl)

3. Open [https://zero.kaisar.io](https://zero.kaisar.io) in Kiwi Browser and login to your account.

4. After login, go to your **Dashboard**.

5. Tap the **3 dots** (top-right) → Open **Telegram Bypass** extension.

6. Scroll down to the bottom — you will find your **Token** there.

7. Copy that token and save it for script use.

---

### 🔍 हिन्दी (Hindi):

1. **Kiwi Browser** को Play Store से डाउनलोड करें:  
   📥 [Kiwi Browser - Play Store](https://play.google.com/store/apps/details?id=com.kiwibrowser.browser)

2. Kiwi को खोलें और इसमें यह extension इंस्टॉल करें:  
   📦 [Telegram Bypass Extension](https://chrome.google.com/webstore/detail/telegram-bypass/jkhdphbpjeadmoebbbljblpllmafbfbl)

3. फिर [https://zero.kaisar.io](https://zero.kaisar.io) खोलें और अपने अकाउंट से लॉगिन करें।

4. लॉगिन के बाद **Dashboard** में जाएं।

5. ऊपर दाईं ओर **तीन डॉट्स (︙)** पर क्लिक करें → **Telegram Bypass** extension खोलें।

6. सबसे नीचे स्क्रॉल करें — आपको वहाँ **Token** दिखेगा।

7. Token को कॉपी करें और सुरक्षित रखें।

---

## 🧑‍💻 Installation & Usage (on Termux)

### ✅ Termux Commands

```bash
# Step 1: Update & install Python & Git
pkg update && pkg upgrade -y
pkg install python git -y

# Step 2: Clone the repository
git clone https://github.com/Sonukumaru/kaisar-script-hack.git
cd kaisar-script-hack

# Step 3: Install Python requirements
pip install aiohttp brotli colorama

# Step 4: Run the script
python main.py
