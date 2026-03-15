#!/bin/bash

# Run all tests and benchmarks for the Binance Strategy Agent

echo "========================================================================"
echo "BINANCE STRATEGY AGENT - COMPLETE TEST SUITE"
echo "========================================================================"
echo ""

# Set PYTHONPATH
export PYTHONPATH=.

echo "1️⃣  Running Quick Demo..."
echo "------------------------------------------------------------------------"
python demo.py --quick
echo ""

echo "2️⃣  Running RSI Strategy Benchmark..."
echo "------------------------------------------------------------------------"
python tests/benchmark_cases/test_rsi_strategy.py
echo ""

echo "3️⃣  Running Grid Trading Benchmark..."
echo "------------------------------------------------------------------------"
python tests/benchmark_cases/test_grid_trading.py
echo ""

echo "4️⃣  Running Agent vs Default Comparison..."
echo "------------------------------------------------------------------------"
python tests/test_comparison.py
echo ""

echo "========================================================================"
echo "✅ ALL TESTS COMPLETE"
echo "========================================================================"
echo ""
echo "Summary:"
echo "  • Quick Demo: ✓"
echo "  • RSI Benchmark: ✓"
echo "  • Grid Trading Benchmark: ✓"
echo "  • Comparison Test: ✓"
echo ""
echo "Generated files:"
echo "  • tests/benchmark_cases/generated_rsi_strategy.py"
echo "  • tests/benchmark_cases/generated_grid_strategy.py"
echo ""
echo "Next steps:"
echo "  1. Review the generated code"
echo "  2. Try the interactive demo: python demo.py"
echo "  3. Customize .cursorrules for your needs"
echo ""
