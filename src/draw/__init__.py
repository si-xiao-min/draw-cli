#!/usr/bin/env python3
"""
Draw CLI - 基于火山引擎 Ark SDK 的命令行图片生成工具

这个包提供了以下主要功能:
- 模板生成: 创建图片生成配置文件
- 图片生成: 基于配置文件生成AI图片
- 项目测试: 验证环境和依赖

主要模块:
- template: 模板生成器
- generator: 图片生成器
- main_cli: 统一命令行入口
- cli: 项目可行性测试

使用示例:
    from draw import TemplateGenerator, ImageGenerator

    # 生成模板
    generator = TemplateGenerator()
    generator.generate_template()

    # 生成图片
    generator = ImageGenerator()
    generator.generate_and_download()
"""

__version__ = "0.1.0"
__author__ = "Draw CLI Team"
__description__ = "基于火山引擎 Ark SDK 的命令行图片生成工具"

# 导入主要类
try:
    from .template import TemplateGenerator
    from .generator import ImageGenerator
except ImportError:
    # 如果依赖未安装，提供一个警告
    import sys
    import warnings

    warnings.warn("Draw CLI 依赖未安装，请运行 'uv install' 安装依赖", ImportWarning)
    TemplateGenerator = None
    ImageGenerator = None

# 导入命令行入口函数
from .main_cli import main

__all__ = [
    'TemplateGenerator',
    'ImageGenerator',
    'main',
    '__version__',
    '__description__'
]