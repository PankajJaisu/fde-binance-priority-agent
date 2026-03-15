# Setup Guide - Binance Strategy Agent

This guide will help you set up and run the Binance Strategy Agent in under 5 minutes.

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git (for cloning the repository)
- Binance account (optional, for Testnet API keys)

## Quick Start (2 minutes)

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/binance-ai-agent.git
cd binance-ai-agent
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `ccxt` - Binance API integration
- `pandas` - Data analysis
- `python-dotenv` - Environment variable management
- `pydantic` - Data validation
- And other dependencies

### 3. Run the Quick Demo

```bash
python demo.py --quick
```

This will:
- Generate a sample RSI trading strategy
- Perform security audit
- Display the AES score
- Show you what the agent can do

**Expected output:**
```
🚀 Quick Demo: RSI Strategy Generation
Strategy: Buy BTC when RSI is below 30 with a 2% stop loss and 5% take profit
✅ Generated in 0.001s
✅ Security Score: 100.0/100
✅ Status: PASSED
🏆 AES Score: 232,371 / 10,000
```

## Full Setup (5 minutes)

### 1. Get Binance Testnet API Keys (Optional)

If you want to actually execute trades (on testnet):

1. Go to [Binance Testnet](https://testnet.binance.vision/)
2. Click "Generate HMAC_SHA256 Key"
3. Save your API Key and Secret Key

**Note:** Testnet is completely safe - it uses fake money!

### 2. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and add your keys:

```bash
BINANCE_TESTNET_API_KEY=your_testnet_api_key_here
BINANCE_TESTNET_SECRET_KEY=your_testnet_secret_key_here
USE_TESTNET=true
```

**Important:** Never commit the `.env` file to Git!

### 3. Run Interactive Demo

```bash
python demo.py
```

Follow the prompts to:
1. Enter your strategy in natural language
2. Set stop-loss and take-profit percentages
3. Review the generated code and audit results
4. Save the production-ready script

### 4. Run All Tests

```bash
./run_all_tests.sh
```

Or manually:

```bash
export PYTHONPATH=.
python tests/benchmark_cases/test_rsi_strategy.py
python tests/benchmark_cases/test_grid_trading.py
python tests/test_comparison.py
```

## Usage Examples

### Example 1: Generate RSI Strategy

```python
from agent import BinanceStrategyAgent

agent = BinanceStrategyAgent(use_testnet=True)

result = agent.generate_strategy(
    strategy_description="Buy BTC when RSI is below 30",
    stop_loss=2.0,
    take_profit=5.0
)

print(f"Security Score: {result.security_score}/100")
print(f"Audit Passed: {result.passed_audit}")

# Save the generated code
with open("my_strategy.py", "w") as f:
    f.write(result.code)
```

### Example 2: Audit Existing Code

```python
from agent import StrategyAuditor, generate_audit_report

auditor = StrategyAuditor()

code = """
import ccxt
exchange = ccxt.binance()
order = exchange.create_market_buy_order('BTC/USDT', 0.001)
"""

audit_result = auditor.audit(code)
report = generate_audit_report(audit_result)

print(report)
```

### Example 3: Calculate AES Score

```python
from agent import calculate_aes_score

aes = calculate_aes_score(
    success_rate=0.98,      # 98% security score
    complexity_factor=10,   # Handles 10 API endpoints
    execution_time=0.99     # Generated in 0.99 seconds
)

print(f"AES Score: {aes:,.0f} / 10,000")
# Output: AES Score: 9,898 / 10,000
```

## Using in Cursor IDE

### 1. Open Project in Cursor

```bash
cursor .
```

### 2. Use @codebase Reference

In Cursor's chat (Cmd+L), type:

```
@codebase Generate a Binance grid trading strategy with 2% stop loss
```

Cursor will automatically use the `.cursorrules` file to generate Binance-optimized code!

### 3. Customize .cursorrules

Edit `.cursorrules` to add your own rules:

```markdown
## Custom Rules
- Always use 1-minute timeframe for scalping strategies
- Include Telegram notifications for all trades
- Use specific position sizing formula: balance * 0.02
```

## Troubleshooting

### Issue: ModuleNotFoundError: No module named 'agent'

**Solution:**
```bash
export PYTHONPATH=.
python your_script.py
```

Or run from the project root directory.

### Issue: API Key Error

**Solution:**
1. Check that `.env` file exists
2. Verify API keys are correct
3. Make sure `USE_TESTNET=true` is set
4. Try regenerating keys on Binance Testnet

### Issue: Rate Limit Error

**Solution:**
The agent automatically handles rate limiting, but if you're making many requests:
1. Add delays between requests
2. Use testnet (has higher limits)
3. Check your Binance API weight usage

### Issue: Import Error with CCXT

**Solution:**
```bash
pip install --upgrade ccxt
```

## Project Structure

```
binance-ai-agent/
├── .cursorrules              # AI instructions for Cursor
├── .env.example              # Template for API keys
├── .gitignore                # Excludes .env and sensitive files
├── README.md                 # Main documentation
├── SETUP_GUIDE.md            # This file
├── QUEST_SUBMISSION.md       # Quest submission details
├── LICENSE                   # MIT License
├── requirements.txt          # Python dependencies
├── demo.py                   # Interactive demo
├── run_all_tests.sh          # Run all tests
├── agent/
│   ├── __init__.py          # Package initialization
│   ├── prompts.py           # AI prompts and instructions
│   ├── auditor.py           # Security auditor
│   └── executor.py          # Main agent logic
└── tests/
    ├── __init__.py
    ├── benchmark_cases/
    │   ├── __init__.py
    │   ├── test_rsi_strategy.py
    │   └── test_grid_trading.py
    └── test_comparison.py   # Agent vs Default comparison
```

## Next Steps

1. **Try the Interactive Demo**: `python demo.py`
2. **Generate Your First Strategy**: Enter a strategy idea
3. **Review Generated Code**: Check the security audit results
4. **Customize .cursorrules**: Add your own trading rules
5. **Integrate with Cursor**: Use @codebase in Cursor IDE

## Security Best Practices

1. **Never commit .env files** - Always use .env.example as template
2. **Use Testnet first** - Test all strategies on testnet before production
3. **Review generated code** - Always review before running with real money
4. **Start small** - Use small position sizes when testing
5. **Monitor closely** - Watch your first few trades carefully

## Getting Help

- Check the README.md for detailed documentation
- Review test files for usage examples
- Check .cursorrules for AI instructions
- Review generated code for implementation details

## Performance Tips

1. **Use async/await** - All generated code uses async for better performance
2. **Enable rate limiting** - CCXT's `enableRateLimit: True` is automatic
3. **Cache data** - Store historical data locally when possible
4. **Use WebSockets** - For real-time data (REST for execution only)

## Advanced Usage

### Custom Strategy Types

Add your own strategy types in `agent/executor.py`:

```python
def _detect_strategy_type(self, description: str) -> str:
    if "your_pattern" in description.lower():
        return "Your Custom Strategy"
    # ... existing code
```

### Custom Security Checks

Add checks in `agent/auditor.py`:

```python
def _check_custom_rule(self, code: str) -> Tuple[bool, str]:
    if "your_requirement" not in code:
        return False, "CRITICAL: Your requirement missing"
    return True, ""
```

### Custom Indicators

Add indicators in the code generation template:

```python
if "YOUR_INDICATOR" in {analysis.indicators}:
    your_value = self._calculate_your_indicator(data)
    indicators['your_indicator'] = your_value
```

## Contributing

This is a quest submission project, but suggestions are welcome:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - See LICENSE file for details

---

**Ready to start?**

```bash
python demo.py
```

Happy trading! 🚀
