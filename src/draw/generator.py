#!/usr/bin/env python3
"""
图片生成模块
基于火山引擎 Ark SDK 生成图片并下载到本地
"""

import os
import sys
import json
import time
import requests
from pathlib import Path
from typing import Dict, Optional, Any


class ImageGenerator:
    """图片生成器类"""

    def __init__(self, api_key: Optional[str] = None):
        """
        初始化图片生成器

        Args:
            api_key: 火山引擎 API Key，如果不提供则从环境变量获取
        """
        self.api_key = api_key or os.getenv('ARK_API_KEY')
        self.base_url = "https://ark.cn-beijing.volces.com/api/v3"
        self.client = None

        # 验证API Key
        if not self.api_key:
            raise ValueError("API Key 未提供，请设置 ARK_API_KEY 环境变量或传入 api_key 参数")

        self._init_client()

    def _init_client(self):
        """初始化Ark客户端"""
        try:
            # 尝试导入和初始化Ark客户端
            from volcenginesdkarkruntime import Ark
            self.client = Ark(
                base_url=self.base_url,
                api_key=self.api_key,
            )
        except ImportError as e:
            raise ImportError(f"无法导入 volcenginesdkarkruntime: {e}。请使用 'uv install' 安装依赖。")
        except Exception as e:
            raise RuntimeError(f"初始化Ark客户端失败: {e}")

    def load_template(self, template_file: str = "template.txt") -> Dict[str, Any]:
        """
        从模板文件加载配置

        Args:
            template_file: 模板文件路径

        Returns:
            Dict: 解析后的配置字典

        Raises:
            FileNotFoundError: 模板文件不存在
            ValueError: 配置格式错误
        """
        if not Path(template_file).exists():
            raise FileNotFoundError(f"模板文件 '{template_file}' 不存在")

        config = {}
        try:
            with open(template_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            for line in lines:
                line = line.strip()
                # 跳过注释和空行
                if not line or line.startswith('#'):
                    continue

                # 解析键值对
                if '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()

                    # 移除引号
                    if value.startswith('"') and value.endswith('"'):
                        value = value[1:-1]
                    elif value.startswith("'") and value.endswith("'"):
                        value = value[1:-1]

                    # 处理布尔值
                    if value.lower() == 'true':
                        value = True
                    elif value.lower() == 'false':
                        value = False

                    config[key] = value

            # 验证必要参数
            required_params = ['model', 'prompt', 'size', 'response_format']
            missing_params = [param for param in required_params if param not in config]
            if missing_params:
                raise ValueError(f"缺少必要参数: {', '.join(missing_params)}")

            return config

        except Exception as e:
            if isinstance(e, (FileNotFoundError, ValueError)):
                raise
            raise ValueError(f"解析模板文件失败: {e}")

    def generate_image(self, config: Dict[str, Any]) -> Optional[str]:
        """
        生成图片

        Args:
            config: 图片生成配置

        Returns:
            str: 图片URL，失败返回None
        """
        try:
            # 准备API调用参数
            api_params = {
                'model': config['model'],
                'prompt': config['prompt'],
                'size': config['size'],
                'response_format': config['response_format'],
                'watermark': config.get('watermark', False),
            }

            # 可选参数
            if 'image' in config and config['image']:
                api_params['image'] = config['image']
            if 'n' in config:
                api_params['n'] = config['n']
            if 'quality' in config:
                api_params['quality'] = config['quality']

            # 调用API生成图片
            print("[信息] 正在生成图片，请稍候...")
            response = self.client.images.generate(**api_params)

            # 获取图片URL
            if hasattr(response, 'data') and response.data:
                image_url = response.data[0].url
                print(f"[成功] 图片生成完成!")
                return image_url
            else:
                print("[错误] API响应格式异常")
                return None

        except Exception as e:
            print(f"[错误] 图片生成失败: {e}")
            return None

    def download_image(self, image_url: str, config: Dict[str, Any]) -> Optional[str]:
        """
        下载图片到本地

        Args:
            image_url: 图片URL
            config: 配置字典，包含保存路径等信息

        Returns:
            str: 本地文件路径，失败返回None
        """
        try:
            # 获取保存路径
            save_dir = Path(config.get('localpath', './images'))
            save_dir.mkdir(parents=True, exist_ok=True)

            # 生成文件名
            images_name = config.get('images_name', '')
            if images_name:
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                filename = f"{images_name}_{timestamp}.jpg"
            else:
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                filename = f"{timestamp}.jpg"

            save_path = save_dir / filename

            # 下载图片
            print(f"[下载] 正在下载图片到: {save_path}")
            response = requests.get(image_url, timeout=30)
            response.raise_for_status()

            # 保存文件
            with open(save_path, 'wb') as f:
                f.write(response.content)

            print(f"[完成] 图片下载成功: {save_path}")
            return str(save_path)

        except requests.RequestException as e:
            print(f"[错误] 网络请求失败: {e}")
            return None
        except PermissionError:
            print(f"[错误] 没有权限写入目录: {save_dir}")
            return None
        except Exception as e:
            print(f"[错误] 下载图片失败: {e}")
            return None

    def generate_and_download(self, template_file: str = "template.txt") -> bool:
        """
        从模板文件生成并下载图片的完整流程

        Args:
            template_file: 模板文件路径

        Returns:
            bool: 成功返回True，失败返回False
        """
        try:
            # 1. 加载配置
            print(f"[配置] 正在读取配置文件: {template_file}")
            config = self.load_template(template_file)
            print(f"[配置] 配置加载成功，模型: {config['model']}")

            # 2. 生成图片
            image_url = self.generate_image(config)
            if not image_url:
                return False

            # 3. 下载图片
            if config['response_format'] == 'url':
                local_path = self.download_image(image_url, config)
                if local_path:
                    print(f"[成功] 所有操作完成! 图片保存至: {local_path}")
                    return True
                else:
                    print("[警告] 图片生成成功但下载失败")
                    return False
            else:
                # 如果是base64格式，直接打印URL供用户查看
                print(f"[提示] 图片URL: {image_url}")
                return True

        except Exception as e:
            print(f"[错误] 处理失败: {e}")
            return False

    def check_requirements(self) -> Dict[str, bool]:
        """
        检查运行环境和要求

        Returns:
            Dict: 检查结果
        """
        results = {}

        # 检查API Key
        results['api_key'] = bool(self.api_key)

        # 检查SDK导入
        try:
            from volcenginesdkarkruntime import Ark
            results['sdk_import'] = True
        except ImportError:
            results['sdk_import'] = False

        # 检查requests库
        try:
            import requests
            results['requests'] = True
        except ImportError:
            results['requests'] = False

        # 检查模板文件
        results['template_exists'] = Path("template.txt").exists()

        # 检查目录权限
        try:
            test_dir = Path("./test_download")
            test_dir.mkdir(exist_ok=True)
            (test_dir / "test.txt").write_text("test")
            (test_dir / "test.txt").unlink()
            test_dir.rmdir()
            results['write_permission'] = True
        except Exception:
            results['write_permission'] = False

        return results


def main():
    """主函数 - 用于独立测试图片生成功能"""
    import argparse

    parser = argparse.ArgumentParser(description="Draw CLI 图片生成工具")
    parser.add_argument(
        "--template", "-t",
        default="template.txt",
        help="模板文件路径 (默认: template.txt)"
    )
    parser.add_argument(
        "--check", "-c",
        action="store_true",
        help="检查运行环境和要求"
    )
    parser.add_argument(
        "--api-key",
        help="火山引擎API Key"
    )

    args = parser.parse_args()

    try:
        generator = ImageGenerator(api_key=args.api_key)

        if args.check:
            print("=== 环境检查 ===")
            results = generator.check_requirements()

            print(f"API Key: {'✓' if results['api_key'] else '✗'}")
            print(f"SDK导入: {'✓' if results['sdk_import'] else '✗'}")
            print(f"Requests库: {'✓' if results['requests'] else '✗'}")
            print(f"模板文件: {'✓' if results['template_exists'] else '✗'}")
            print(f"写入权限: {'✓' if results['write_permission'] else '✗'}")

            all_good = all(results.values())
            print(f"\n环境状态: {'完全满足要求' if all_good else '存在未满足的条件'}")
            sys.exit(0 if all_good else 1)

        else:
            success = generator.generate_and_download(args.template)
            sys.exit(0 if success else 1)

    except Exception as e:
        print(f"[错误] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()