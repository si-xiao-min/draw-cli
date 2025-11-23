#!/usr/bin/env python3
"""
Draw CLI - 统一命令行入口
整合模板生成和图片生成功能
"""

import argparse
import sys
import os
from pathlib import Path

# 设置编码环境，解决Windows中文显示问题
if sys.platform == "win32":
    os.environ['PYTHONIOENCODING'] = 'utf-8'

# 添加当前目录到Python路径
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

try:
    from template import TemplateGenerator
    from generator import ImageGenerator
except ImportError as e:
    print(f"[错误] 导入模块失败: {e}")
    print("请确保已安装所有依赖: uv install")
    sys.exit(1)


def handle_write_command(args):
    """处理write命令"""
    generator = TemplateGenerator()
    success = generator.generate_template(args.output)
    if success:
        print(f"[提示] 模板文件已生成: {args.output}")
        print("[提示] 请编辑模板文件中的参数，然后运行 'draw generate'")
    return success


def handle_generate_command(args):
    """处理generate命令"""
    try:
        generator = ImageGenerator()
        success = generator.generate_and_download(args.template)
        return success
    except Exception as e:
        print(f"[错误] {e}")
        return False


def handle_test_command(args):
    """处理test命令 - 运行可行性测试"""
    from cli import ProjectFeasibilityTest

    test_runner = ProjectFeasibilityTest()
    success = test_runner.run_all_tests()
    return success


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        prog="draw",
        description="Draw CLI - 基于火山引擎的命令行图片生成工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  draw write                    # 生成默认模板文件 template.txt
  draw write -o my_template.txt  # 生成自定义名称的模板文件
  draw generate                 # 使用 template.txt 生成图片
  draw generate -t my_template.txt  # 使用指定模板生成图片
  draw test                     # 运行项目可行性测试
        """
    )

    parser.add_argument(
        "command",
        choices=["write", "generate", "test"],
        help="要执行的命令"
    )

    parser.add_argument(
        "--template", "-t",
        default="template.txt",
        help="模板文件路径 (默认: template.txt)"
    )

    parser.add_argument(
        "--output", "-o",
        default="template.txt",
        help="输出文件名 (用于write命令，默认: template.txt)"
    )

    parser.add_argument(
        "--version", "-v",
        action="version",
        version="Draw CLI v0.1.0"
    )

    args = parser.parse_args()

    # 根据命令执行相应功能
    try:
        if args.command == "write":
            success = handle_write_command(args)
        elif args.command == "generate":
            success = handle_generate_command(args)
        elif args.command == "test":
            success = handle_test_command(args)
        else:
            print(f"[错误] 未知命令: {args.command}")
            success = False

        sys.exit(0 if success else 1)

    except KeyboardInterrupt:
        print("\n[信息] 操作被用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"[错误] 未预期的错误: {e}")
        if "--debug" in sys.argv:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()