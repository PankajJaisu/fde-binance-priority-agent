#!/bin/bash

# Environment Setup Script for Binance Strategy Agent

echo "🔑 Binance Strategy Agent - API Key Setup"
echo "=========================================="
echo ""

# Check if .env already exists
if [ -f .env ]; then
    echo "⚠️  .env file already exists!"
    read -p "Do you want to overwrite it? (y/n): " overwrite
    if [ "$overwrite" != "y" ]; then
        echo "❌ Setup cancelled."
        exit 0
    fi
fi

# Copy template
cp .env.example .env
echo "✅ Created .env file from template"
echo ""

# Prompt for API keys
echo "📝 Please enter your Binance API credentials:"
echo ""
echo "💡 TIP: Use Binance TESTNET for safe testing!"
echo "   Get testnet keys at: https://testnet.binance.vision/"
echo ""

read -p "Binance Testnet API Key: " api_key
read -p "Binance Testnet Secret Key: " secret_key

# Update .env file
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    sed -i '' "s/BINANCE_TESTNET_API_KEY=.*/BINANCE_TESTNET_API_KEY=$api_key/" .env
    sed -i '' "s/BINANCE_TESTNET_SECRET_KEY=.*/BINANCE_TESTNET_SECRET_KEY=$secret_key/" .env
else
    # Linux
    sed -i "s/BINANCE_TESTNET_API_KEY=.*/BINANCE_TESTNET_API_KEY=$api_key/" .env
    sed -i "s/BINANCE_TESTNET_SECRET_KEY=.*/BINANCE_TESTNET_SECRET_KEY=$secret_key/" .env
fi

echo ""
echo "✅ API keys configured successfully!"
echo ""
echo "📋 Your .env file is ready with:"
echo "   - Testnet API Key: ${api_key:0:10}..."
echo "   - Testnet Secret: ${secret_key:0:10}..."
echo "   - USE_TESTNET: true"
echo ""
echo "🔒 SECURITY REMINDER:"
echo "   - .env file is in .gitignore (won't be committed)"
echo "   - Never share your API keys"
echo "   - Testnet keys are safe (fake money)"
echo ""
echo "🚀 Next steps:"
echo "   1. Test the setup: python demo.py --quick"
echo "   2. Try interactive mode: python demo.py"
echo ""
