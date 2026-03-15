# 🔧 Troubleshooting Guide

## Common Issues and Solutions

### ✅ FIXED: "API credentials not found in environment variables"

**Problem:** Your `.env` file had the wrong variable names.

**Solution:** Updated `.env` file with correct variable names:
```bash
BINANCE_TESTNET_API_KEY=your_key_here
BINANCE_TESTNET_SECRET_KEY=your_secret_here
```

---

### 🔴 Current Issue: "ModuleNotFoundError: No module named 'ccxt'"

**Problem:** The required Python packages are not installed in your `adani` conda environment.

**Solution:** Install the dependencies:

```bash
# Make sure you're in the project directory
cd /Users/pankaj/Desktop/Tutorial/fde-binance-priority-agent

# Install all required packages
pip install -r requirements.txt
```

**Or install individually:**
```bash
pip install ccxt pandas numpy python-dotenv pydantic aiohttp
```

---

### After Installing Dependencies

Try running your script again:
```bash
python breakandretest.py
```

---

## Quick Checklist

Before running any generated strategy:

- [x] ✅ `.env` file created with correct variable names
- [x] ✅ API keys added to `.env` file
- [ ] ⏳ Dependencies installed (`pip install -r requirements.txt`)
- [ ] ⏳ Script runs without errors

---

## Testing Without Running the Strategy

If you just want to test the agent (without executing trades):

```bash
# These don't require ccxt or API keys
python demo.py --quick
python tests/test_comparison.py
```

---

## Need Help?

Check these guides:
- 📖 `README.md` - Main documentation
- 🔑 `API_KEY_GUIDE.md` - API key setup
- 🧪 `TESTING_GUIDE.md` - How to test
- 🛠️ `SETUP_GUIDE.md` - Full setup
