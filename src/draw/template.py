#!/usr/bin/env python3
"""
模板生成模块
用于生成图片生成配置文件 template.txt
"""

import os
from pathlib import Path


class TemplateGenerator:
    """模板生成器类"""

    def __init__(self):
        self.template_content = '''# Draw CLI 图片生成配置模板
# 这个文件包含了生成图片所需的所有参数配置

# ============================================================================
# 模型配置
# ============================================================================

# 可用的模型选项:
# - "doubao-seedream-4-0-250828" (推荐): 豆包图像生成模型
# - 其他模型请参考官方文档: https://console.volcengine.com/ark/region:ark+cn-beijing/apikey
model="doubao-seedream-4-0-250828"

# ============================================================================
# 图片描述
# ============================================================================

# 图片生成提示词
# 描述你想要生成的图片内容，支持中文和英文
# 示例:
#   - "星际穿越，黑洞，黑洞里冲出一辆快支离破碎的复古列车，强视觉冲击力"
#   - "一只可爱的橘猫趴在阳光明媚的窗台上"
#   - "赛博朋克风格的未来城市夜景，霓虹灯闪烁"
prompt="请在这里输入你的图片描述"

# ============================================================================
# 图片设置
# ============================================================================

# 图片尺寸选项:
# - "2K": 2K分辨率 (推荐)
# - "1K": 1K分辨率
# - "4K": 4K分辨率
# 注意：更高分辨率可能需要更多时间和资源
size="2K"

# 响应格式选项:
# - "url": 返回图片URL链接 (推荐)
# - "b64_json": 返回base64编码的图片数据
response_format="url"

# 是否添加水印:
# - True: 添加水印 (免费用户可能需要)
# - False: 不添加水印 (推荐)
watermark=False

# ============================================================================
# 保存设置
# ============================================================================

# 图片下载保存路径
# 支持相对路径和绝对路径
# 示例:
#   - "./images" (当前目录下的images文件夹)
#   - "C:/Users/用户名/Pictures" (绝对路径)
#   - "~/Pictures" (用户主目录下的Pictures)
localpath="./images"

# 自定义图片文件名
# 如果留空，将使用时间戳自动生成文件名
# 支持的格式:
#   - "my_image"  -> my_image_20251123_123456.jpg
#   - "风景画"    -> 风景画_20251123_123456.jpg
#   - ""         -> 20251123_123456.jpg
images_name=""

# ============================================================================
# 高级选项 (可选)
# ============================================================================

# 参考图片URL (可选，用于图像变体)
# 如果需要基于参考图片生成新图片，请在这里提供URL
# image="https://example.com/reference-image.jpg"

# 生成数量 (可选，默认1张)
# 支持的值: 1-4
# n=1

# 质量设置 (可选)
# - "standard": 标准质量 (速度快)
# - "hd": 高质量 (推荐)
# quality="hd"

# ============================================================================
# 使用说明
# ============================================================================

# 1. 修改上述参数以符合你的需求
# 2. 运行命令: draw generate
# 3. 图片将自动下载到指定的 localpath 目录
# 4. 如果遇到错误，请检查:
#    - ARK_API_KEY 环境变量是否设置正确
#    - localpath 目录是否存在且有写入权限
#    - prompt 描述是否合理
'''

    def generate_template(self, output_file: str = "template.txt") -> bool:
        """
        生成模板文件

        Args:
            output_file: 输出文件名，默认为 "template.txt"

        Returns:
            bool: 生成成功返回 True，失败返回 False
        """
        try:
            # 检查当前目录是否可写
            current_dir = Path.cwd()
            if not os.access(current_dir, os.W_OK):
                print(f"错误: 当前目录 '{current_dir}' 不可写")
                return False

            # 写入模板文件
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(self.template_content)

            print(f"[成功] 模板文件 '{output_file}' 生成成功!")
            print(f"[位置] 文件位置: {current_dir / output_file}")
            print("[提示] 请编辑模板文件中的参数，然后运行 'draw generate' 生成图片")

            return True

        except PermissionError:
            print(f"[错误] 权限错误: 无法在当前目录创建文件 '{output_file}'")
            return False
        except Exception as e:
            print(f"[错误] 生成模板文件失败: {e}")
            return False

    def check_template_exists(self, file_path: str = "template.txt") -> bool:
        """
        检查模板文件是否存在

        Args:
            file_path: 模板文件路径

        Returns:
            bool: 存在返回 True，不存在返回 False
        """
        return Path(file_path).exists()

    def get_template_info(self, file_path: str = "template.txt") -> dict:
        """
        获取模板文件信息

        Args:
            file_path: 模板文件路径

        Returns:
            dict: 包含文件信息的字典
        """
        if not self.check_template_exists(file_path):
            return {"exists": False}

        try:
            stat = Path(file_path).stat()
            return {
                "exists": True,
                "size": stat.st_size,
                "modified": stat.st_mtime,
                "readable": os.access(file_path, os.R_OK)
            }
        except Exception:
            return {"exists": False}


def main():
    """主函数 - 用于独立测试模板生成功能"""
    import sys
    import argparse

    parser = argparse.ArgumentParser(description="Draw CLI 模板生成工具")
    parser.add_argument(
        "--output", "-o",
        default="template.txt",
        help="输出文件名 (默认: template.txt)"
    )
    parser.add_argument(
        "--check", "-c",
        help="检查指定模板文件是否存在",
        metavar="FILE"
    )
    parser.add_argument(
        "--info", "-i",
        help="显示模板文件信息",
        metavar="FILE"
    )

    args = parser.parse_args()

    generator = TemplateGenerator()

    if args.check:
        if generator.check_template_exists(args.check):
            print(f"[存在] 模板文件 '{args.check}' 存在")
            sys.exit(0)
        else:
            print(f"[不存在] 模板文件 '{args.check}' 不存在")
            sys.exit(1)

    elif args.info:
        info = generator.get_template_info(args.info)
        if info["exists"]:
            print(f"[文件] 文件: {args.info}")
            print(f"[大小] 大小: {info['size']} 字节")
            print(f"[权限] 可读: {'是' if info['readable'] else '否'}")
            print(f"[时间] 修改时间: {info['modified']}")
            sys.exit(0)
        else:
            print(f"[不存在] 文件 '{args.info}' 不存在")
            sys.exit(1)

    else:
        # 默认操作：生成模板文件
        success = generator.generate_template(args.output)
        sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()