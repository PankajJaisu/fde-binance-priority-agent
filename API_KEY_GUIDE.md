# 🔑 API Key Setup Guide

## Quick Answer

**You provide API keys in the `.env` file** (not in code!)

---

## Step-by-Step Setup

### Option 1: Automated Setup (Recommended)

```bash
./setup_env.sh
```

This script will:
1. Create `.env` file from template
2. Prompt you for API keys
3. Configure everything automatically

### Option 2: Manual Setup

#### 1. Create `.env` file

```bash
cp .env.example .env
```

#### 2. Edit `.env` file

Open `.env` in any text editor and add your keys:

```bash
# Binance Testnet API Keys (Safe for testing)
BINANCE_TESTNET_API_KEY=your_actual_testnet_key_here
BINANCE_TESTNET_SECRET_KEY=your_actual_testnet_secret_here

# Configuration
USE_TESTNET=true
LOG_LEVEL=INFO
```

---

## 🎯 Getting Binance Testnet API Keys

### Why Testnet?
- ✅ **FREE** - No money required
- ✅ **SAFE** - Uses fake money
- ✅ **NO KYC** - No verification needed
- ✅ **UNLIMITED** - Test as much as you want

### How to Get Testnet Keys

1. **Visit**: [https://testnet.binance.vision/](https://testnet.binance.vision/)

2. **Click**: "Generate HMAC_SHA256 Key" button

3. **Copy**: Your API Key and Secret Key

4. **Paste**: Into your `.env` file

**Screenshot of what you'll see:**
```
API Key:     qwertyuiopasdfghjklzxcvbnm1234567890
Secret Key:  1234567890qwertyuiopasdfghjklzxcvbnm
```

---

## 📁 File Structure

```
your-project/
├── .env.example          # ✅ Template (safe to commit)
├── .env                  # ❌ Your actual keys (NEVER commit!)
└── .gitignore            # ✅ Excludes .env from git
```

---

## 🔒 Security Best Practices

### ✅ DO:
- ✅ Use `.env` file for API keys
- ✅ Start with Testnet keys
- ✅ Keep `.env` in `.gitignore`
- ✅ Use environment variables
- ✅ Rotate keys regularly

### ❌ DON'T:
- ❌ Hardcode keys in Python files
- ❌ Commit `.env` to git
- ❌ Share keys in screenshots
- ❌ Use production keys for testing
- ❌ Store keys in code comments

---

## 🧪 Testing Without API Keys

**Good news**: You can test the agent WITHOUT API keys!

The agent generates code and performs security audits **without** connecting to Binance:

```bash
# Works without API keys
python demo.py --quick
python tests/test_comparison.py
PYTHONPATH=. python tests/benchmark_cases/test_rsi_strategy.py
```

**You only need API keys if you want to:**
- Execute actual trades (on testnet)
- Fetch real market data
- Test the generated strategy with live API

---

## 📝 Example `.env` File

```bash
# ============================================
# Binance API Configuration
# ============================================

# Testnet API Keys (Safe for testing - uses fake money)
BINANCE_TESTNET_API_KEY=qwertyuiopasdfghjklzxcvbnm1234567890
BINANCE_TESTNET_SECRET_KEY=1234567890qwertyuiopasdfghjklzxcvbnm

# Production API Keys (DANGER - Real money! Only use when ready)
# BINANCE_API_KEY=your_production_key_here
# BINANCE_SECRET_KEY=your_production_secret_here

# ============================================
# Configuration
# ============================================

# Use testnet (true = safe, false = production)
USE_TESTNET=true

# Logging level (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL=INFO

# ============================================
# Risk Management Defaults
# ============================================

# Maximum position size as % of portfolio
MAX_POSITION_SIZE_PERCENT=2.0

# Default stop-loss percentage
DEFAULT_STOP_LOSS_PERCENT=2.0

# Default take-profit percentage
DEFAULT_TAKE_PROFIT_PERCENT=5.0

# ============================================
# Optional: OpenAI API (for future features)
# ============================================

# OPENAI_API_KEY=your_openai_key_here
```

---

## 🔍 How the Agent Uses Your Keys

The generated code loads keys securely:

```python
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API keys (NEVER hardcoded!)
api_key = os.getenv("BINANCE_TESTNET_API_KEY")
secret_key = os.getenv("BINANCE_TESTNET_SECRET_KEY")

# Validate keys exist
if not api_key or not secret_key:
    raise ValueError("API credentials not found in environment variables")

# Use keys securely
exchange = ccxt.binance({
    'apiKey': api_key,
    'secret': secret_key,
    'enableRateLimit': True,
    'testnet': True,
})
```

**Key points:**
- ✅ Keys loaded from environment (not hardcoded)
- ✅ Validation before use
- ✅ Never logged or printed
- ✅ Testnet mode by default

---

## 🚨 Troubleshooting

### Issue: "API credentials not found"

**Solution:**
1. Check `.env` file exists: `ls -la .env`
2. Check keys are set: `cat .env | grep API_KEY`
3. Ensure no extra spaces: `BINANCE_TESTNET_API_KEY=key` (not `= key`)

### Issue: "Invalid API key"

**Solution:**
1. Verify you're using **testnet** keys from testnet.binance.vision
2. Check for copy-paste errors (no extra spaces)
3. Regenerate keys if needed

### Issue: "Permission denied"

**Solution:**
1. Check Binance API key permissions
2. Ensure "Enable Reading" and "Enable Spot & Margin Trading" are checked
3. For testnet, all permissions are usually enabled by default

### Issue: ".env file not loading"

**Solution:**
```bash
# Install python-dotenv
pip install python-dotenv

# Verify .env is in project root
pwd
ls -la .env
```

---

## 🎯 Quick Verification

Test if your API keys work:

```python
# test_api_connection.py
import os
from dotenv import load_dotenv
import ccxt

load_dotenv()

api_key = os.getenv("BINANCE_TESTNET_API_KEY")
secret_key = os.getenv("BINANCE_TESTNET_SECRET_KEY")

if not api_key or not secret_key:
    print("❌ API keys not found in .env file")
    exit(1)

print("✅ API keys loaded from .env")
print(f"   API Key: {api_key[:10]}...")
print(f"   Secret: {secret_key[:10]}...")

try:
    exchange = ccxt.binance({
        'apiKey': api_key,
        'secret': secret_key,
        'enableRateLimit': True,
        'testnet': True,
    })
    
    # Test connection
    balance = exchange.fetch_balance()
    print("\n✅ Successfully connected to Binance Testnet!")
    print(f"   Account type: {balance.get('info', {}).get('accountType', 'SPOT')}")
    
except Exception as e:
    print(f"\n❌ Connection failed: {e}")
    print("\nTroubleshooting:")
    print("  1. Verify keys are from testnet.binance.vision")
    print("  2. Check for copy-paste errors")
    print("  3. Regenerate keys if needed")
```

Run it:
```bash
python test_api_connection.py
```

---

## 📚 Additional Resources

- **Binance Testnet**: https://testnet.binance.vision/
- **Binance API Docs**: https://binance-docs.github.io/apidocs/spot/en/
- **CCXT Documentation**: https://docs.ccxt.com/
- **Environment Variables**: https://pypi.org/project/python-dotenv/

---

## ✅ Checklist

Before running the agent with API keys:

- [ ] Created `.env` file from `.env.example`
- [ ] Added Binance Testnet API keys
- [ ] Set `USE_TESTNET=true`
- [ ] Verified `.env` is in `.gitignore`
- [ ] Tested connection (optional)
- [ ] Never committed `.env` to git

---

## 🚀 Ready to Test

Once your `.env` is configured:

```bash
# Test without API (works without keys)
python demo.py --quick

# Test with API (requires keys)
python my_generated_strategy.py
```

---

**Need help?** Check the other guides:
- 📖 `README.md` - Main documentation
- 🧪 `TESTING_GUIDE.md` - How to test
- 🛠️ `SETUP_GUIDE.md` - Full setup guide
