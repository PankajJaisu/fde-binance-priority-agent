"""
Main executor for the Binance Strategy Agent.
Converts natural language strategies into executable, audited code.
"""

import os
import re
import logging
from typing import Dict, Optional, Tuple
from dataclasses import dataclass

from agent.auditor import StrategyAuditor, generate_audit_report
from agent.prompts import (
    STRATEGY_ANALYSIS_PROMPT,
    CODE_GENERATION_PROMPT,
    RISK_ASSESSMENT_CRITERIA,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class StrategyAnalysis:
    """Analysis of a trading strategy."""
    
    strategy_type: str
    indicators: list
    entry_conditions: str
    exit_conditions: str
    risk_level: str
    position_size: float
    endpoints: list


@dataclass
class GeneratedStrategy:
    """Complete generated strategy with code and audit."""
    
    analysis: StrategyAnalysis
    code: str
    audit_report: str
    security_score: float
    passed_audit: bool
    execution_time: float


class BinanceStrategyAgent:
    """
    AI-powered agent that converts natural language trading strategies
    into secure, production-ready Binance trading scripts.
    """
    
    def __init__(self, use_testnet: bool = True):
        """
        Initialize the strategy agent.
        
        Args:
            use_testnet: Whether to use Binance Testnet (default: True)
        """
        self.use_testnet = use_testnet
        self.auditor = StrategyAuditor()
        logger.info(f"Initialized BinanceStrategyAgent (testnet={use_testnet})")
    
    def analyze_strategy(self, strategy_description: str) -> StrategyAnalysis:
        """
        Analyze a natural language strategy description.
        
        Args:
            strategy_description: Natural language description of the strategy
            
        Returns:
            StrategyAnalysis object with parsed information
        """
        logger.info(f"Analyzing strategy: {strategy_description}")
        
        strategy_type = self._detect_strategy_type(strategy_description)
        indicators = self._extract_indicators(strategy_description)
        risk_level = self._assess_risk_level(strategy_description)
        
        analysis = StrategyAnalysis(
            strategy_type=strategy_type,
            indicators=indicators,
            entry_conditions=self._extract_entry_conditions(strategy_description),
            exit_conditions=self._extract_exit_conditions(strategy_description),
            risk_level=risk_level,
            position_size=RISK_ASSESSMENT_CRITERIA[risk_level]["max_position_size"],
            endpoints=["spot/order", "spot/account", "spot/ticker"],
        )
        
        logger.info(f"Strategy type: {strategy_type}, Risk: {risk_level}")
        return analysis
    
    def generate_code(
        self,
        strategy_description: str,
        analysis: StrategyAnalysis,
        stop_loss: float = 2.0,
        take_profit: float = 5.0,
    ) -> str:
        """
        Generate production-ready Python code for the strategy.
        
        Args:
            strategy_description: Natural language description
            analysis: StrategyAnalysis object
            stop_loss: Stop-loss percentage (default: 2.0%)
            take_profit: Take-profit percentage (default: 5.0%)
            
        Returns:
            Generated Python code as string
        """
        logger.info("Generating strategy code...")
        
        code_template = self._get_code_template(
            strategy_description, analysis, stop_loss, take_profit
        )
        
        return code_template
    
    def audit_code(self, code: str) -> Tuple[str, float, bool]:
        """
        Audit generated code for security and risk management.
        
        Args:
            code: Python code to audit
            
        Returns:
            Tuple of (audit_report, security_score, passed)
        """
        logger.info("Auditing generated code...")
        
        audit_result = self.auditor.audit(code)
        report = generate_audit_report(audit_result)
        
        logger.info(f"Audit complete. Score: {audit_result.security_score:.1f}/100")
        
        return report, audit_result.security_score, audit_result.passed
    
    def generate_strategy(
        self,
        strategy_description: str,
        stop_loss: float = 2.0,
        take_profit: float = 5.0,
    ) -> GeneratedStrategy:
        """
        Complete pipeline: analyze, generate, and audit a trading strategy.
        
        Args:
            strategy_description: Natural language description
            stop_loss: Stop-loss percentage
            take_profit: Take-profit percentage
            
        Returns:
            GeneratedStrategy object with all results
        """
        import time
        
        start_time = time.time()
        
        analysis = self.analyze_strategy(strategy_description)
        
        code = self.generate_code(strategy_description, analysis, stop_loss, take_profit)
        
        audit_report, security_score, passed = self.audit_code(code)
        
        execution_time = time.time() - start_time
        
        logger.info(f"Strategy generation complete in {execution_time:.2f}s")
        
        return GeneratedStrategy(
            analysis=analysis,
            code=code,
            audit_report=audit_report,
            security_score=security_score,
            passed_audit=passed,
            execution_time=execution_time,
        )
    
    def _detect_strategy_type(self, description: str) -> str:
        """Detect the type of trading strategy."""
        description_lower = description.lower()
        
        if any(word in description_lower for word in ["rsi", "oversold", "overbought"]):
            return "Momentum/Mean Reversion"
        elif any(word in description_lower for word in ["grid", "range"]):
            return "Grid Trading"
        elif any(word in description_lower for word in ["arbitrage", "spread"]):
            return "Arbitrage"
        elif any(word in description_lower for word in ["breakout", "resistance", "support"]):
            return "Breakout"
        elif any(word in description_lower for word in ["dca", "average"]):
            return "Dollar Cost Averaging"
        else:
            return "Custom Strategy"
    
    def _extract_indicators(self, description: str) -> list:
        """Extract technical indicators from description."""
        indicators = []
        indicator_keywords = {
            "rsi": "RSI",
            "macd": "MACD",
            "bollinger": "Bollinger Bands",
            "ema": "EMA",
            "sma": "SMA",
            "volume": "Volume",
            "stochastic": "Stochastic",
        }
        
        description_lower = description.lower()
        for keyword, indicator in indicator_keywords.items():
            if keyword in description_lower:
                indicators.append(indicator)
        
        return indicators if indicators else ["Price Action"]
    
    def _assess_risk_level(self, description: str) -> str:
        """Assess risk level of the strategy."""
        description_lower = description.lower()
        
        high_risk_keywords = ["leverage", "futures", "short", "margin", "liquidation"]
        low_risk_keywords = ["conservative", "safe", "low risk", "dca", "spot"]
        
        if any(keyword in description_lower for keyword in high_risk_keywords):
            return "HIGH"
        elif any(keyword in description_lower for keyword in low_risk_keywords):
            return "LOW"
        else:
            return "MEDIUM"
    
    def _extract_entry_conditions(self, description: str) -> str:
        """Extract entry conditions from description."""
        if "buy" in description.lower():
            match = re.search(r"buy.*when\s+(.+?)(?:\.|$)", description.lower())
            if match:
                return match.group(1).strip()
        return "Based on strategy indicators"
    
    def _extract_exit_conditions(self, description: str) -> str:
        """Extract exit conditions from description."""
        if "sell" in description.lower():
            match = re.search(r"sell.*when\s+(.+?)(?:\.|$)", description.lower())
            if match:
                return match.group(1).strip()
        return "Stop-loss or take-profit triggered"
    
    def _get_code_template(
        self,
        strategy_description: str,
        analysis: StrategyAnalysis,
        stop_loss: float,
        take_profit: float,
    ) -> str:
        """Generate code template based on strategy analysis."""
        
        testnet_config = "testnet=True" if self.use_testnet else "testnet=False"
        
        code = f'''"""
Auto-generated Binance Trading Strategy
Strategy: {strategy_description}
Type: {analysis.strategy_type}
Risk Level: {analysis.risk_level}
Generated by: Binance Strategy Agent
"""

import os
import ccxt
import asyncio
import logging
from typing import Optional, Dict
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TradingStrategy:
    """
    {analysis.strategy_type} trading strategy for Binance.
    """
    
    def __init__(self, symbol: str = "BTC/USDT"):
        """
        Initialize the trading strategy.
        
        Args:
            symbol: Trading pair symbol (default: BTC/USDT)
        """
        self.symbol = symbol
        self.stop_loss_percent = {stop_loss}
        self.take_profit_percent = {take_profit}
        self.position_size_percent = {analysis.position_size}
        
        api_key = os.getenv("BINANCE_TESTNET_API_KEY" if {self.use_testnet} else "BINANCE_API_KEY")
        secret_key = os.getenv("BINANCE_TESTNET_SECRET_KEY" if {self.use_testnet} else "BINANCE_SECRET_KEY")
        
        if not api_key or not secret_key:
            raise ValueError("API credentials not found in environment variables")
        
        self.exchange = ccxt.binance({{
            'apiKey': api_key,
            'secret': secret_key,
            'enableRateLimit': True,
            '{testnet_config}': {self.use_testnet},
        }})
        
        logger.info(f"Initialized strategy for {{symbol}} (testnet={{self.use_testnet}})")
    
    async def get_balance(self) -> Optional[float]:
        """
        Get account balance for the quote currency.
        
        Returns:
            Available balance or None if error
        """
        try:
            balance = await self.exchange.fetch_balance()
            quote_currency = self.symbol.split('/')[1]
            available = balance.get('free', {{}}).get(quote_currency, 0)
            logger.info(f"Available balance: {{available}} {{quote_currency}}")
            return available
        except ccxt.NetworkError as e:
            logger.error(f"Network error fetching balance: {{e}}")
            return None
        except ccxt.ExchangeError as e:
            logger.error(f"Exchange error fetching balance: {{e}}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error fetching balance: {{e}}")
            return None
    
    async def get_current_price(self) -> Optional[float]:
        """
        Get current market price for the symbol.
        
        Returns:
            Current price or None if error
        """
        try:
            ticker = await self.exchange.fetch_ticker(self.symbol)
            price = ticker['last']
            logger.info(f"Current price for {{self.symbol}}: {{price}}")
            return price
        except ccxt.NetworkError as e:
            logger.error(f"Network error fetching price: {{e}}")
            await asyncio.sleep(5)
            return None
        except ccxt.ExchangeError as e:
            logger.error(f"Exchange error fetching price: {{e}}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error fetching price: {{e}}")
            return None
    
    async def calculate_indicators(self) -> Dict[str, float]:
        """
        Calculate technical indicators for the strategy.
        Indicators: {", ".join(analysis.indicators)}
        
        Returns:
            Dictionary of indicator values
        """
        try:
            ohlcv = await self.exchange.fetch_ohlcv(self.symbol, '1h', limit=100)
            
            if not ohlcv or len(ohlcv) < 14:
                logger.warning("Insufficient data for indicators")
                return {{}}
            
            closes = [candle[4] for candle in ohlcv]
            
            indicators = {{}}
            
            if "RSI" in {analysis.indicators}:
                rsi = self._calculate_rsi(closes, period=14)
                indicators['rsi'] = rsi
                logger.info(f"RSI: {{rsi:.2f}}")
            
            return indicators
            
        except Exception as e:
            logger.error(f"Error calculating indicators: {{e}}")
            return {{}}
    
    def _calculate_rsi(self, prices: list, period: int = 14) -> float:
        """Calculate RSI indicator."""
        if len(prices) < period + 1:
            return 50.0
        
        deltas = [prices[i] - prices[i-1] for i in range(1, len(prices))]
        gains = [d if d > 0 else 0 for d in deltas]
        losses = [-d if d < 0 else 0 for d in deltas]
        
        avg_gain = sum(gains[-period:]) / period
        avg_loss = sum(losses[-period:]) / period
        
        if avg_loss == 0:
            return 100.0
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        
        return rsi
    
    async def check_entry_signal(self) -> bool:
        """
        Check if entry conditions are met.
        Entry: {analysis.entry_conditions}
        
        Returns:
            True if should enter position
        """
        indicators = await self.calculate_indicators()
        
        if not indicators:
            return False
        
        if 'rsi' in indicators:
            rsi = indicators['rsi']
            if rsi < 30:
                logger.info(f"Entry signal: RSI ({{rsi:.2f}}) < 30 (oversold)")
                return True
        
        return False
    
    async def place_order(
        self,
        side: str,
        amount: float,
        price: Optional[float] = None
    ) -> Optional[Dict]:
        """
        Place an order on Binance.
        
        Args:
            side: 'buy' or 'sell'
            amount: Order amount in base currency
            price: Limit price (None for market order)
            
        Returns:
            Order info or None if error
        """
        if amount <= 0:
            logger.error(f"Invalid order amount: {{amount}}")
            return None
        
        try:
            order_type = 'limit' if price else 'market'
            
            logger.info(f"Placing {{side}} {{order_type}} order: {{amount}} {{self.symbol}}")
            
            if order_type == 'market':
                order = await self.exchange.create_market_order(
                    self.symbol, side, amount
                )
            else:
                order = await self.exchange.create_limit_order(
                    self.symbol, side, amount, price
                )
            
            logger.info(f"Order placed successfully: {{order['id']}}")
            return order
            
        except ccxt.InsufficientFunds as e:
            logger.error(f"Insufficient funds: {{e}}")
            return None
        except ccxt.InvalidOrder as e:
            logger.error(f"Invalid order: {{e}}")
            return None
        except ccxt.NetworkError as e:
            logger.error(f"Network error placing order: {{e}}")
            await asyncio.sleep(5)
            return None
        except ccxt.ExchangeError as e:
            logger.error(f"Exchange error placing order: {{e}}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error placing order: {{e}}")
            return None
    
    async def set_stop_loss_take_profit(
        self,
        entry_price: float,
        amount: float
    ) -> None:
        """
        Set stop-loss and take-profit orders.
        
        Args:
            entry_price: Entry price of the position
            amount: Position size
        """
        stop_loss_price = entry_price * (1 - self.stop_loss_percent / 100)
        take_profit_price = entry_price * (1 + self.take_profit_percent / 100)
        
        logger.info(f"Setting stop-loss at {{stop_loss_price:.2f}}")
        logger.info(f"Setting take-profit at {{take_profit_price:.2f}}")
        
        try:
            await self.exchange.create_order(
                self.symbol,
                'STOP_LOSS_LIMIT',
                'sell',
                amount,
                stop_loss_price,
                {{'stopPrice': stop_loss_price}}
            )
            
            await self.exchange.create_limit_order(
                self.symbol,
                'sell',
                amount,
                take_profit_price
            )
            
            logger.info("Stop-loss and take-profit orders placed")
            
        except Exception as e:
            logger.error(f"Error setting stop-loss/take-profit: {{e}}")
    
    async def run(self) -> None:
        """
        Main strategy execution loop.
        """
        logger.info("Starting strategy execution...")
        
        while True:
            try:
                if await self.check_entry_signal():
                    balance = await self.get_balance()
                    price = await self.get_current_price()
                    
                    if balance and price:
                        position_value = balance * (self.position_size_percent / 100)
                        amount = position_value / price
                        
                        if amount * price >= 10:
                            order = await self.place_order('buy', amount)
                            
                            if order:
                                await self.set_stop_loss_take_profit(price, amount)
                                logger.info("Position opened successfully")
                        else:
                            logger.warning("Order size too small (min $10)")
                
                await asyncio.sleep(300)
                
            except KeyboardInterrupt:
                logger.info("Strategy stopped by user")
                break
            except Exception as e:
                logger.error(f"Error in main loop: {{e}}")
                await asyncio.sleep(60)


async def main():
    """Main entry point."""
    strategy = TradingStrategy(symbol="BTC/USDT")
    await strategy.run()


if __name__ == "__main__":
    asyncio.run(main())
'''
        
        return code


def calculate_aes_score(
    success_rate: float,
    complexity_factor: int,
    execution_time: float
) -> float:
    """
    Calculate the Agentic Efficiency Score (AES).
    
    Formula: AES = (Success Rate × Complexity Factor / Time) × 100
    
    Args:
        success_rate: Success rate (0.0 to 1.0)
        complexity_factor: Number of API endpoints handled (1-10)
        execution_time: Time to execute in seconds
        
    Returns:
        AES score (0-10,000)
    """
    if execution_time <= 0:
        execution_time = 0.001
    
    aes = (success_rate * complexity_factor / execution_time) * 100
    return round(aes, 2)
