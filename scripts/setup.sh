#!/usr/bin/env bash
# setup.sh — install and enable the Evonith MCP server on Raspberry Pi
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SERVICE_NAME="evonith-mcp"

echo "==> Project root: $REPO_DIR"

# 1. Check uv is installed
if ! command -v uv &>/dev/null; then
    echo "Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.cargo/bin:$PATH"
fi

# 2. Create venv and install dependencies
echo "==> Creating virtual environment and installing dependencies..."
cd "$REPO_DIR"
uv venv
uv pip install -e .

# 3. Ensure .env exists
if [ ! -f "$REPO_DIR/.env" ]; then
    cp "$REPO_DIR/.env.example" "$REPO_DIR/.env"
    echo ""
    echo "  ** .env created from .env.example **"
    echo "  Fill in your InfluxDB credentials and MCP_API_KEY before starting the service."
    echo ""
fi

# 4. Install and enable systemd service
echo "==> Installing systemd service..."

# Patch WorkingDirectory and venv path in service file to match actual location
VENV_PYTHON="$REPO_DIR/.venv/bin/evonith-mcp"
TMP_SERVICE="/tmp/${SERVICE_NAME}.service"

sed \
    -e "s|WorkingDirectory=.*|WorkingDirectory=$REPO_DIR|" \
    -e "s|EnvironmentFile=.*|EnvironmentFile=$REPO_DIR/.env|" \
    -e "s|ExecStart=.*|ExecStart=$VENV_PYTHON|" \
    "$REPO_DIR/systemd/${SERVICE_NAME}.service" > "$TMP_SERVICE"

sudo cp "$TMP_SERVICE" "/etc/systemd/system/${SERVICE_NAME}.service"
sudo systemctl daemon-reload
sudo systemctl enable "$SERVICE_NAME"

echo ""
echo "==> Setup complete."
echo ""
echo "Next steps:"
echo "  1. Edit $REPO_DIR/.env with your credentials"
echo "  2. sudo systemctl start $SERVICE_NAME"
echo "  3. sudo systemctl status $SERVICE_NAME"
echo "  4. journalctl -u $SERVICE_NAME -f    (live logs)"
echo ""
echo "Health check:"
echo "  curl http://localhost:\$(grep MCP_PORT $REPO_DIR/.env | cut -d= -f2)/health"
