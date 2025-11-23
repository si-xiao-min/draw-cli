#!/usr/bin/env python3
"""
Draw CLI 项目入口点
调用 src/draw/main_cli.py 中的 main 函数
"""

import sys
from pathlib import Path

# 添加 src 目录到 Python 路径
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

try:
    from draw.main_cli import main
    main()
except ImportError as e:
    print(f"[错误] 导入模块失败: {e}")
    print("请确保已安装所有依赖: uv install")
    sys.exit(1)
