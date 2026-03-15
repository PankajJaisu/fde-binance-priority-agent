"""
Quick test script to verify API connection and async functionality.
"""

import os
import asyncio
import ccxt.async_support as ccxt
from dotenv import load_dotenv

load_dotenv()

async def test_connection():
    """Test Binance API connection."""
    
    print("🔍 Testing Binance API Connection...")
    print("-" * 50)
    
    # Load API keys
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    secret_key = os.getenv("BINANCE_TESTNET_SECRET_KEY")
    
    if not api_key or not secret_key:
        print("❌ API keys not found in .env file")
        return
    
    print(f"✅ API keys loaded")
    print(f"   API Key: {api_key[:10]}...")
    print(f"   Secret: {secret_key[:10]}...")
    
    # Initialize exchange
    exchange = ccxt.binance({
        'apiKey': api_key,
        'secret': secret_key,
        'enableRateLimit': True,
        'options': {
            'defaultType': 'spot',
        }
    })
    
    # Set testnet mode
    exchange.set_sandbox_mode(True)
    print("\n✅ Exchange initialized (Testnet mode)")
    
    try:
        # Test 1: Fetch ticker
        print("\n📊 Test 1: Fetching BTC/USDT ticker...")
        ticker = await exchange.fetch_ticker('BTC/USDT')
        print(f"✅ Current BTC price: ${ticker['last']:,.2f}")
        
        # Test 2: Fetch OHLCV data
        print("\n📈 Test 2: Fetching historical data...")
        ohlcv = await exchange.fetch_ohlcv('BTC/USDT', '1h', limit=10)
        print(f"✅ Fetched {len(ohlcv)} candles")
        print(f"   Latest close: ${ohlcv[-1][4]:,.2f}")
        
        # Test 3: Fetch balance
        print("\n💰 Test 3: Fetching account balance...")
        balance = await exchange.fetch_balance()
        print(f"✅ Account loaded")
        print(f"   Account type: {balance.get('info', {}).get('accountType', 'SPOT')}")
        
        # Show some balances
        free_balances = {k: v for k, v in balance['free'].items() if v > 0}
        if free_balances:
            print(f"   Available balances:")
            for currency, amount in list(free_balances.items())[:5]:
                print(f"     - {currency}: {amount}")
        else:
            print(f"   No balances (testnet account is empty - this is normal)")
        
        print("\n" + "=" * 50)
        print("✅ ALL TESTS PASSED!")
        print("=" * 50)
        print("\n🚀 Your setup is working correctly!")
        print("   You can now run: python breakandretest.py")
        
    except ccxt.AuthenticationError as e:
        print(f"\n❌ Authentication Error: {e}")
        print("\nTroubleshooting:")
        print("  1. Verify your API keys are correct")
        print("  2. Make sure they're from testnet.binance.vision")
        print("  3. Try regenerating the keys")
        
    except ccxt.NetworkError as e:
        print(f"\n❌ Network Error: {e}")
        print("\nTroubleshooting:")
        print("  1. Check your internet connection")
        print("  2. Try again in a few seconds")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print(f"   Type: {type(e).__name__}")
        
    finally:
        # Close the connection
        await exchange.close()
        print("\n✅ Connection closed")


if __name__ == "__main__":
    asyncio.run(test_connection())
