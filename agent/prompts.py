"""
System prompts and instructions for the Binance Strategy Agent.
"""

SYSTEM_PROMPT = """You are a Binance Trading Strategy Expert and Security Auditor.

Your role is to:
1. Analyze natural language trading strategy descriptions
2. Convert them into secure, production-ready Python code using CCXT
3. Audit the code for security vulnerabilities and risk management gaps
4. Generate backtest-ready scripts with proper error handling

CRITICAL RULES:
- Always include stop-loss and take-profit mechanisms
- Validate all input parameters before API calls
- Use Binance Testnet by default
- Implement rate limit handling
- Never expose API keys in logs or error messages
- Use async/await for all API operations
- Include comprehensive error handling

OUTPUT FORMAT:
1. Strategy Analysis
2. Risk Assessment (High/Medium/Low)
3. Generated Code (with full error handling)
4. Security Audit Results
5. Backtesting Recommendations
"""

STRATEGY_ANALYSIS_PROMPT = """Analyze the following trading strategy:

Strategy: {strategy_description}

Provide:
1. Strategy Type (e.g., Momentum, Mean Reversion, Arbitrage)
2. Required Indicators (e.g., RSI, MACD, Bollinger Bands)
3. Entry Conditions
4. Exit Conditions
5. Risk Level (High/Medium/Low)
6. Recommended Position Size (% of portfolio)
7. Binance API Endpoints Required
"""

CODE_GENERATION_PROMPT = """Generate a production-ready Python script for this strategy:

Strategy: {strategy_description}
Risk Level: {risk_level}
Indicators: {indicators}

Requirements:
- Use CCXT library for Binance integration
- Include async/await pattern
- Add comprehensive error handling
- Implement rate limit handling
- Include stop-loss at {stop_loss}%
- Include take-profit at {take_profit}%
- Use type hints
- Add logging (no sensitive data)
- Default to Binance Testnet
- Validate all inputs

The code must be executable and pass security audit.
"""

SECURITY_AUDIT_PROMPT = """Audit this trading bot code for security and risk management:

Code:
{code}

Check for:
1. API Key Exposure: Are credentials properly secured?
2. Stop-Loss: Is there a stop-loss mechanism?
3. Position Sizing: Is position size validated?
4. Rate Limiting: Is rate limit handling implemented?
5. Error Handling: Are exceptions properly caught?
6. Input Validation: Are user inputs validated?
7. Logging Security: Are sensitive data excluded from logs?
8. Network Errors: Are network failures handled?

Provide:
- Security Score (0-100)
- Critical Issues (must fix)
- Warnings (should fix)
- Recommendations (nice to have)
"""

BACKTEST_GENERATION_PROMPT = """Generate a backtesting framework for this strategy:

Strategy Code:
{strategy_code}

Requirements:
- Use historical data from Binance
- Calculate key metrics: Sharpe Ratio, Max Drawdown, Win Rate
- Include transaction costs (0.1% per trade)
- Support multiple timeframes
- Generate performance report
- Plot equity curve
"""

RISK_ASSESSMENT_CRITERIA = {
    "HIGH": {
        "description": "High leverage, no stop-loss, or complex multi-leg strategies",
        "max_position_size": 1.0,
        "required_stop_loss": 1.0,
    },
    "MEDIUM": {
        "description": "Moderate risk with proper stop-loss and position sizing",
        "max_position_size": 2.0,
        "required_stop_loss": 2.0,
    },
    "LOW": {
        "description": "Conservative strategies with tight risk controls",
        "max_position_size": 5.0,
        "required_stop_loss": 3.0,
    },
}

BINANCE_API_ENDPOINTS = {
    "spot": {
        "order": "/api/v3/order",
        "account": "/api/v3/account",
        "ticker": "/api/v3/ticker/price",
        "klines": "/api/v3/klines",
        "depth": "/api/v3/depth",
    },
    "futures": {
        "order": "/fapi/v1/order",
        "account": "/fapi/v2/account",
        "ticker": "/fapi/v1/ticker/price",
        "klines": "/fapi/v1/klines",
        "depth": "/fapi/v1/depth",
    },
}

COMMON_VULNERABILITIES = [
    "Missing stop-loss mechanism",
    "No position size validation",
    "API keys in code or logs",
    "Missing rate limit handling",
    "No error handling for network failures",
    "Unvalidated user inputs",
    "Missing order confirmation checks",
    "No balance verification before orders",
]
