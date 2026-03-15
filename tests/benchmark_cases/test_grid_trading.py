"""
Benchmark Test Case 2: Grid Trading Strategy
"""

import time
from agent import BinanceStrategyAgent, calculate_aes_score


def test_grid_trading():
    """Test grid trading strategy generation and audit."""
    
    strategy_description = "Create a grid trading bot for BTC/USDT with 2% stop loss. Buy at support levels and sell at resistance levels in a range."
    
    print("\n" + "=" * 60)
    print("BENCHMARK TEST: Grid Trading Strategy")
    print("=" * 60)
    print(f"\nStrategy: {strategy_description}\n")
    
    agent = BinanceStrategyAgent(use_testnet=True)
    
    start_time = time.time()
    
    result = agent.generate_strategy(
        strategy_description=strategy_description,
        stop_loss=2.0,
        take_profit=4.0
    )
    
    execution_time = time.time() - start_time
    
    print(f"Analysis:")
    print(f"  Type: {result.analysis.strategy_type}")
    print(f"  Risk Level: {result.analysis.risk_level}")
    print(f"  Indicators: {', '.join(result.analysis.indicators)}")
    print(f"  Position Size: {result.analysis.position_size}%")
    
    print(f"\n{result.audit_report}")
    
    print(f"\nPerformance Metrics:")
    print(f"  Execution Time: {execution_time:.3f}s")
    print(f"  Security Score: {result.security_score}/100")
    print(f"  Audit Status: {'✓ PASSED' if result.passed_audit else '✗ FAILED'}")
    
    success_rate = result.security_score / 100.0
    complexity_factor = len(result.analysis.endpoints)
    
    aes_score = calculate_aes_score(success_rate, complexity_factor, execution_time)
    
    print(f"\n🏆 Agentic Efficiency Score (AES): {aes_score:,.0f} / 10,000")
    print(f"   Formula: ({success_rate:.2f} × {complexity_factor} / {execution_time:.3f}s) × 100")
    
    with open("tests/benchmark_cases/generated_grid_strategy.py", "w") as f:
        f.write(result.code)
    print("\n✓ Full code saved to: tests/benchmark_cases/generated_grid_strategy.py")
    
    return {
        "passed": result.passed_audit,
        "aes_score": aes_score,
        "execution_time": execution_time,
        "security_score": result.security_score,
    }


if __name__ == "__main__":
    result = test_grid_trading()
    print("\n" + "=" * 60)
    print("TEST RESULT:", "✓ PASSED" if result["passed"] else "✗ FAILED")
    print("=" * 60)
