"""
Demo script for the Binance Strategy Agent.
Run this to see the agent in action!
"""

import sys
from agent import BinanceStrategyAgent, calculate_aes_score


def demo_interactive():
    """Interactive demo mode."""
    
    print("\n" + "=" * 70)
    print("🤖 BINANCE SMART STRATEGY & RISK AUDITOR AGENT")
    print("=" * 70)
    print("\nWelcome! This AI agent will:")
    print("  1. Analyze your trading strategy idea")
    print("  2. Check it against real-time Binance API structures")
    print("  3. Audit the code for security/risk")
    print("  4. Generate a backtest-ready script")
    print("\n" + "=" * 70)
    
    print("\nExample strategies you can try:")
    print("  • Buy BTC when RSI is below 30 and sell when RSI is above 70")
    print("  • Create a grid trading bot with 2% stop loss")
    print("  • DCA into ETH every time price drops 5%")
    print("  • Breakout strategy: buy when price breaks resistance")
    
    strategy = input("\n📝 Enter your strategy (or press Enter for demo): ").strip()
    
    if not strategy:
        strategy = "Buy BTC when RSI is below 30 with a 2% stop loss"
        print(f"\nUsing demo strategy: {strategy}")
    
    stop_loss = input("\n🛡️  Stop-loss % (default: 2.0): ").strip()
    stop_loss = float(stop_loss) if stop_loss else 2.0
    
    take_profit = input("🎯 Take-profit % (default: 5.0): ").strip()
    take_profit = float(take_profit) if take_profit else 5.0
    
    print("\n⚙️  Initializing agent...")
    agent = BinanceStrategyAgent(use_testnet=True)
    
    print("🔄 Generating strategy...")
    result = agent.generate_strategy(strategy, stop_loss, take_profit)
    
    print("\n" + "=" * 70)
    print("📊 STRATEGY ANALYSIS")
    print("=" * 70)
    print(f"Type: {result.analysis.strategy_type}")
    print(f"Risk Level: {result.analysis.risk_level}")
    print(f"Indicators: {', '.join(result.analysis.indicators)}")
    print(f"Position Size: {result.analysis.position_size}%")
    print(f"Entry: {result.analysis.entry_conditions}")
    print(f"Exit: {result.analysis.exit_conditions}")
    
    print(f"\n{result.audit_report}")
    
    success_rate = result.security_score / 100.0
    complexity_factor = len(result.analysis.endpoints)
    aes_score = calculate_aes_score(success_rate, complexity_factor, result.execution_time)
    
    print("\n" + "=" * 70)
    print("🏆 PERFORMANCE METRICS")
    print("=" * 70)
    print(f"Execution Time: {result.execution_time:.3f}s")
    print(f"Security Score: {result.security_score}/100")
    print(f"Audit Status: {'✅ PASSED' if result.passed_audit else '❌ FAILED'}")
    print(f"\n🎯 Agentic Efficiency Score (AES): {aes_score:,.0f} / 10,000")
    print(f"   Formula: ({success_rate:.2f} × {complexity_factor} / {result.execution_time:.3f}s) × 100")
    
    save = input("\n💾 Save generated code to file? (y/n): ").strip().lower()
    if save == 'y':
        filename = input("📁 Filename (default: generated_strategy.py): ").strip()
        filename = filename if filename else "generated_strategy.py"
        
        with open(filename, 'w') as f:
            f.write(result.code)
        
        print(f"\n✅ Code saved to: {filename}")
        print("\nTo run the strategy:")
        print(f"  1. Copy .env.example to .env")
        print(f"  2. Add your Binance Testnet API keys")
        print(f"  3. Run: python {filename}")
    
    print("\n" + "=" * 70)
    print("✨ Demo complete! Thank you for trying the Binance Strategy Agent.")
    print("=" * 70 + "\n")


def demo_quick():
    """Quick demo with predefined strategy."""
    
    print("\n🚀 Quick Demo: RSI Strategy Generation\n")
    
    agent = BinanceStrategyAgent(use_testnet=True)
    
    strategy = "Buy BTC when RSI is below 30 with a 2% stop loss and 5% take profit"
    
    print(f"Strategy: {strategy}\n")
    
    result = agent.generate_strategy(strategy, stop_loss=2.0, take_profit=5.0)
    
    print(f"✅ Generated in {result.execution_time:.3f}s")
    print(f"✅ Security Score: {result.security_score}/100")
    print(f"✅ Status: {'PASSED' if result.passed_audit else 'FAILED'}")
    
    aes_score = calculate_aes_score(
        result.security_score / 100.0,
        len(result.analysis.endpoints),
        result.execution_time
    )
    
    print(f"\n🏆 AES Score: {aes_score:,.0f} / 10,000\n")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--quick":
        demo_quick()
    else:
        demo_interactive()
