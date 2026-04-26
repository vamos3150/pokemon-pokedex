#!/bin/bash
set -e

cd "$(dirname "$0")/backend"

if ! command -v python3 &>/dev/null; then
  echo "Python3 が見つかりません。インストールしてください。"
  exit 1
fi

if [ ! -d ".venv" ]; then
  echo "仮想環境を作成中..."
  python3 -m venv .venv
fi

source .venv/bin/activate
pip install -q -r requirements.txt

echo ""
echo "========================================"
echo "  TaskFlow バックエンド起動中"
echo "  API: http://localhost:8000"
echo "  Docs: http://localhost:8000/docs"
echo "  フロント: frontend/index.html をブラウザで開く"
echo "========================================"
echo ""

uvicorn main:app --host 0.0.0.0 --port 8000 --reload
