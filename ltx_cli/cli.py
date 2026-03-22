#!/usr/bin/env python3
"""
LTX Video Generation CLI Tool

Usage:
    ltx-cli.py --prompt "貓咪在跑步" --output cat.mp4
    ltx-cli.py --prompt "A golden retriever running" --duration 8 --resolution 1920x1080
"""

import argparse
import sys
from pathlib import Path

import requests


def load_api_key() -> str:
    """從配置檔讀取 API key"""
    key_path = Path.home() / ".config/ltx-desktop/api-key.txt"
    if not key_path.exists():
        print(f"❌ API key 未找到: {key_path}", file=sys.stderr)
        print("請先執行 LTX Desktop 註冊 API key", file=sys.stderr)
        sys.exit(1)
    
    return key_path.read_text().strip()


def generate_video(
    prompt: str,
    output: str,
    duration: int = 5,
    resolution: str = "1920x1080",
    api_key: str = None
) -> bool:
    """
    呼叫 LTX API 生成影片
    
    Args:
        prompt: 影片描述文字
        output: 輸出檔案路徑
        duration: 影片長度（秒），預設 5
        resolution: 解析度，預設 1920x1080
        api_key: LTX API key（若未提供則自動載入）
    
    Returns:
        成功返回 True，失敗返回 False
    """
    if api_key is None:
        api_key = load_api_key()
    
    print(f"🎬 生成影片...")
    print(f"   Prompt: {prompt}")
    print(f"   Duration: {duration}s")
    print(f"   Resolution: {resolution}")
    
    # LTX API endpoint (官方文檔: https://docs.ltx.video/quickstart)
    url = "https://api.ltx.video/v1/text-to-video"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "prompt": prompt,
        "model": "ltx-2-3-pro",  # LTX 2.3 Pro model
        "resolution": resolution,
        "duration": duration
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=300)
        response.raise_for_status()
        
        # 儲存影片
        output_path = Path(output)
        output_path.write_bytes(response.content)
        
        print(f"✅ 影片已儲存: {output_path}")
        print(f"   大小: {len(response.content) / 1024 / 1024:.2f} MB")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ API 呼叫失敗: {e}", file=sys.stderr)
        if hasattr(e, 'response') and e.response is not None:
            print(f"   回應內容: {e.response.text}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(
        description="LTX Video Generation CLI Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
範例:
  %(prog)s --prompt "貓咪在跑步" --output cat.mp4
  %(prog)s --prompt "A golden retriever running" --duration 8
  %(prog)s --prompt "Sunset over the ocean" --resolution 1280x720
        """
    )
    
    parser.add_argument(
        "--prompt", "-p",
        required=True,
        help="影片描述文字"
    )
    
    parser.add_argument(
        "--output", "-o",
        default="output.mp4",
        help="輸出檔案路徑（預設: output.mp4）"
    )
    
    parser.add_argument(
        "--duration", "-d",
        type=int,
        default=5,
        help="影片長度（秒），預設 5"
    )
    
    parser.add_argument(
        "--resolution", "-r",
        default="1920x1080",
        help="解析度，預設 1920x1080"
    )
    
    parser.add_argument(
        "--api-key",
        help="LTX API key（若未提供則從 ~/.config/ltx-desktop/api-key.txt 讀取）"
    )
    
    args = parser.parse_args()
    
    success = generate_video(
        prompt=args.prompt,
        output=args.output,
        duration=args.duration,
        resolution=args.resolution,
        api_key=args.api_key
    )
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
