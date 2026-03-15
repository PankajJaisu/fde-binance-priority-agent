# 🧪 Testing Guide - Binance Strategy Agent

This guide covers all the ways to test the Binance Strategy Agent.

## Quick Test (30 seconds)

The fastest way to verify everything works:

```bash
python demo.py --quick
```

**What it does:**
- Generates a sample RSI trading strategy
- Performs security audit
- Displays the AES score
- Shows execution time

**Expected output:**
```
🚀 Quick Demo: RSI Strategy Generation
Strategy: Buy BTC when RSI is below 30 with a 2% stop loss and 5% take profit
✅ Generated in 0.001s
✅ Security Score: 100.0/100
✅ Status: PASSED
🏆 AES Score: 232,371 / 10,000
```

---

## Interactive Test (2 minutes)

Test with your own strategy ideas:

```bash
python demo.py
```

**What it does:**
1. Prompts you to enter a strategy in natural language
2. Asks for stop-loss and take-profit percentages
3. Generates production-ready code
4. Performs security audit
5. Offers to save the generated code

**Example strategies to try:**
```
Buy BTC when RSI is below 30
Create a grid trading bot with 2% stop loss
DCA into ETH every time price drops 5%
Breakout strategy with volume confirmation
```

---

## Benchmark Tests (2 minutes)

Run comprehensive benchmark tests:

### Option 1: Run All Tests at Once

```bash
./run_all_tests.sh
```

This runs:
1. Quick demo
2. RSI strategy benchmark
3. Grid trading benchmark
4. Agent vs Default comparison

### Option 2: Run Individual Tests

#### Test 1: RSI Strategy
```bash
PYTHONPATH=. python tests/benchmark_cases/test_rsi_strategy.py
```

**What it tests:**
- RSI-based mean reversion strategy
- Natural language processing
- Code generation
- Security audit
- AES score calculation

**Expected output:**
```
============================================================
BENCHMARK TEST: RSI Mean Reversion Strategy
============================================================
Strategy: Buy BTC when RSI is below 30 (oversold)...

Analysis:
  Type: Momentum/Mean Reversion
  Risk Level: MEDIUM
  Indicators: RSI
  Position Size: 2.0%

Security Score: 100.0/100
Status: ✓ PASSED

🏆 Agentic Efficiency Score (AES): 136,415 / 10,000

✓ Full code saved to: tests/benchmark_cases/generated_rsi_strategy.py
```

#### Test 2: Grid Trading Strategy
```bash
PYTHONPATH=. python tests/benchmark_cases/test_grid_trading.py
```

**What it tests:**
- Grid trading strategy generation
- Risk assessment
- Security features
- Code quality

#### Test 3: Agent vs Default Comparison
```bash
PYTHONPATH=. python tests/test_comparison.py
```

**What it tests:**
- Compares agent output with default Claude/GPT
- Shows security improvements
- Demonstrates value proposition

**Expected output:**
```
AGENT vs DEFAULT CLAUDE COMPARISON

DEFAULT CLAUDE/GPT OUTPUT:
❌ ISSUES:
  1. Hardcoded API keys (CRITICAL SECURITY RISK)
  2. No stop-loss mechanism
  3. No error handling
  ... (10 total issues)

BINANCE STRATEGY AGENT OUTPUT:
✅ IMPROVEMENTS:
  1. ✓ API keys loaded from environment variables
  2. ✓ Stop-loss mechanism implemented
  ... (14+ improvements)

📊 Security Score: 98/100 vs 20/100 (4.9x improvement)
```

---

## Unit Tests (Advanced)

If you want to run specific unit tests:

### Test the Auditor

```python
from agent import StrategyAuditor, generate_audit_report

# Test code with security issues
bad_code = """
import ccxt
exchange = ccxt.binance({
    'apiKey': 'hardcoded_key',
    'secret': 'hardcoded_secret'
})
order = exchange.create_market_buy_order('BTC/USDT', 0.001)
"""

auditor = StrategyAuditor()
result = auditor.audit(bad_code)
report = generate_audit_report(result)

print(report)
print(f"Security Score: {result.security_score}/100")
print(f"Passed: {result.passed}")
```

**Expected output:**
```
🚨 CRITICAL ISSUES:
  • CRITICAL: API key exposure detected
  • CRITICAL: No stop-loss mechanism found
  • CRITICAL: No error handling found

Security Score: 10.0/100
Status: ✗ FAILED
```

### Test the Strategy Generator

```python
from agent import BinanceStrategyAgent

agent = BinanceStrategyAgent(use_testnet=True)

# Test strategy analysis
analysis = agent.analyze_strategy("Buy BTC when RSI < 30")
print(f"Strategy Type: {analysis.strategy_type}")
print(f"Risk Level: {analysis.risk_level}")
print(f"Indicators: {analysis.indicators}")

# Test code generation
result = agent.generate_strategy(
    strategy_description="Buy BTC when RSI < 30",
    stop_loss=2.0,
    take_profit=5.0
)

print(f"\nSecurity Score: {result.security_score}/100")
print(f"Audit Passed: {result.passed_audit}")
print(f"Execution Time: {result.execution_time:.3f}s")
```

### Test AES Score Calculation

```python
from agent import calculate_aes_score

# Test with different parameters
scores = [
    (0.98, 10, 0.99),  # High performance
    (0.80, 5, 2.0),    # Medium performance
    (0.60, 3, 5.0),    # Low performance
]

for success_rate, complexity, time in scores:
    aes = calculate_aes_score(success_rate, complexity, time)
    print(f"AES({success_rate}, {complexity}, {time}s) = {aes:,.0f}")
```

---

## Testing with Real API (Optional)

⚠️ **Use Binance Testnet for safe testing!**

### Step 1: Get Testnet API Keys

1. Go to [Binance Testnet](https://testnet.binance.vision/)
2. Click "Generate HMAC_SHA256 Key"
3. Save your API Key and Secret Key

### Step 2: Configure Environment

```bash
cp .env.example .env
```

Edit `.env`:
```bash
BINANCE_TESTNET_API_KEY=your_testnet_api_key_here
BINANCE_TESTNET_SECRET_KEY=your_testnet_secret_key_here
USE_TESTNET=true
```

### Step 3: Test Generated Strategy

```bash
# Generate a strategy
python demo.py

# Save the generated code as my_strategy.py
# Then run it:
python my_strategy.py
```

**What to expect:**
- Connects to Binance Testnet
- Fetches real market data
- Calculates indicators (RSI, etc.)
- Checks entry signals
- Places orders (if conditions met)
- Sets stop-loss and take-profit

---

## Automated Testing with Pytest

Run pytest tests (if you create them):

```bash
pytest tests/ -v
```

Create your own test file:

```python
# tests/test_agent.py
import pytest
from agent import BinanceStrategyAgent, calculate_aes_score

def test_strategy_generation():
    agent = BinanceStrategyAgent(use_testnet=True)
    result = agent.generate_strategy("Buy BTC when RSI < 30")
    
    assert result.security_score >= 95.0
    assert result.passed_audit == True
    assert result.execution_time < 2.0

def test_aes_score():
    aes = calculate_aes_score(0.98, 10, 0.99)
    assert aes > 9000

def test_risk_assessment():
    agent = BinanceStrategyAgent(use_testnet=True)
    analysis = agent.analyze_strategy("High leverage futures trading")
    assert analysis.risk_level == "HIGH"
```

Run it:
```bash
pytest tests/test_agent.py -v
```

---

## Performance Testing

Test the agent's performance under load:

```python
import time
from agent import BinanceStrategyAgent

agent = BinanceStrategyAgent(use_testnet=True)

strategies = [
    "Buy BTC when RSI < 30",
    "Grid trading with 2% stop loss",
    "DCA strategy with 5% drops",
    "Breakout strategy with volume",
    "MACD crossover strategy",
]

results = []
start_time = time.time()

for strategy in strategies:
    result = agent.generate_strategy(strategy)
    results.append({
        'strategy': strategy,
        'time': result.execution_time,
        'score': result.security_score,
        'passed': result.passed_audit
    })

total_time = time.time() - start_time

print(f"\nGenerated {len(strategies)} strategies in {total_time:.2f}s")
print(f"Average time per strategy: {total_time/len(strategies):.3f}s")
print(f"Average security score: {sum(r['score'] for r in results)/len(results):.1f}/100")
print(f"Pass rate: {sum(r['passed'] for r in results)/len(results)*100:.0f}%")
```

---

## Testing in Cursor IDE

### Step 1: Open Project in Cursor

```bash
cursor .
```

### Step 2: Use @codebase

In Cursor's chat (Cmd+L or Ctrl+L), type:

```
@codebase Generate a Binance momentum strategy using MACD
```

Cursor will use the `.cursorrules` file to generate optimized code!

### Step 3: Verify the Output

Check that the generated code includes:
- ✅ Environment variable loading
- ✅ Stop-loss mechanism
- ✅ Error handling
- ✅ Rate limiting
- ✅ Type hints
- ✅ Logging

---

## Troubleshooting Tests

### Issue: ModuleNotFoundError

```bash
# Solution: Set PYTHONPATH
export PYTHONPATH=.
python tests/benchmark_cases/test_rsi_strategy.py
```

### Issue: Tests Run Too Fast

If tests complete too quickly and you want to see more detail:

```python
# Add delays in demo.py or test files
import time
time.sleep(1)  # Pause for 1 second
```

### Issue: Generated Code Has Errors

Check the audit report:
```python
result = agent.generate_strategy("Your strategy")
print(result.audit_report)
```

Fix any critical issues before running.

---

## Test Checklist

Use this checklist to verify everything works:

- [ ] Quick demo runs successfully (`python demo.py --quick`)
- [ ] Interactive demo works (`python demo.py`)
- [ ] RSI benchmark passes (`test_rsi_strategy.py`)
- [ ] Grid trading benchmark passes (`test_grid_trading.py`)
- [ ] Comparison test shows improvements (`test_comparison.py`)
- [ ] All tests pass (`./run_all_tests.sh`)
- [ ] Generated code has 95+ security score
- [ ] AES score is above 9,000
- [ ] Execution time is under 2 seconds
- [ ] No critical security issues
- [ ] Code is saved correctly
- [ ] .cursorrules works in Cursor IDE

---

## Expected Test Results

### Quick Demo
- ✅ Execution time: < 0.01s
- ✅ Security score: 100/100
- ✅ AES score: > 200,000

### RSI Benchmark
- ✅ Execution time: < 0.01s
- ✅ Security score: 100/100
- ✅ AES score: > 130,000
- ✅ Generated file: 300+ lines

### Grid Trading Benchmark
- ✅ Execution time: < 0.01s
- ✅ Security score: 100/100
- ✅ AES score: > 130,000

### Comparison Test
- ✅ Shows 10+ issues with default output
- ✅ Shows 14+ improvements with agent
- ✅ Security score: 98/100 vs 20/100

---

## Next Steps After Testing

1. **Review Generated Code**: Check `tests/benchmark_cases/generated_*.py`
2. **Customize .cursorrules**: Add your own trading rules
3. **Try Different Strategies**: Test various strategy types
4. **Integrate with Cursor**: Use @codebase in Cursor IDE
5. **Deploy to Testnet**: Test with real API (testnet)

---

## Need Help?

- 📖 **Documentation**: See `README.md`
- 🛠️ **Setup Issues**: Check `SETUP_GUIDE.md`
- 🚀 **Quick Start**: See `QUICK_START.md`
- 📋 **Overview**: Read `PROJECT_SUMMARY.md`

---

**Start testing now:**

```bash
# Quickest test (30 seconds)
python demo.py --quick

# Full test suite (2 minutes)
./run_all_tests.sh

# Interactive testing
python demo.py
```

Happy testing! 🧪🚀
