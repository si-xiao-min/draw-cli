#!/usr/bin/env python3
"""
编码工具模块
解决Windows下的编码问题
"""

import os
import sys
from typing import Any


def setup_encoding():
    """
    设置环境编码，解决Windows下的中文显示问题
    """
    if sys.platform == "win32":
        # 设置环境变量
        os.environ['PYTHONIOENCODING'] = 'utf-8'

        # 尝试设置控制台编码
        try:
            import subprocess
            subprocess.run('chcp 65001', shell=True, capture_output=True)
        except:
            pass


def safe_print(*args, **kwargs):
    """
    安全的打印函数，处理编码问题
    """
    try:
        print(*args, **kwargs)
    except UnicodeEncodeError:
        # 如果出现编码错误，移除特殊字符后重试
        safe_args = []
        for arg in args:
            if isinstance(arg, str):
                # 移除emoji等特殊字符，保留中文和基本符号
                safe_arg = ''.join(char for char in arg if ord(char) < 0x10000)
                safe_args.append(safe_arg)
            else:
                safe_args.append(arg)

        # 重新尝试打印
        print(*safe_args, **kwargs)


def get_encoding() -> str:
    """
    获取当前系统编码
    """
    try:
        import locale
        return locale.getpreferredencoding()
    except:
        return 'utf-8'


def is_windows() -> bool:
    """检查是否为Windows系统"""
    return sys.platform == "win32"


# 自动设置编码（在导入时执行）
if is_windows():
    setup_encoding()