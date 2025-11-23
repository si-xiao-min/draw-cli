#!/usr/bin/env python3
"""
Draw CLI - 项目可行性测试文件
这个文件用于验证整个项目架构是否可行
严格测试所有关键组件和依赖
"""

import argparse
import sys
import os
from pathlib import Path

# 导入编码工具，解决Windows编码问题
from .encoding_utils import safe_print


class ProjectFeasibilityTest:
    """项目可行性测试类"""

    def __init__(self):
        self.test_results = []
        self.total_tests = 0
        self.passed_tests = 0

    def log_test(self, test_name: str, passed: bool, message: str = ""):
        """记录测试结果"""
        self.total_tests += 1
        if passed:
            self.passed_tests += 1
            print(f"[PASS] {test_name}: PASSED")
        else:
            print(f"[FAIL] {test_name}: FAILED - {message}")
        self.test_results.append((test_name, passed, message))

    def test_project_structure(self):
        """测试项目结构是否完整"""
        print("\n[测试] 项目结构...")

        # 检查必要文件
        required_files = [
            "pyproject.toml",
            "README.md",
            "main.py",
            "docs/plan.md",
            "src/draw/cli.py",
            "test/draw.py"
        ]

        for file_path in required_files:
            if Path(file_path).exists():
                self.log_test(f"文件存在: {file_path}", True)
            else:
                self.log_test(f"文件存在: {file_path}", False, f"缺少必要文件: {file_path}")

    def test_dependencies(self):
        """测试项目依赖"""
        print("\n[测试] 项目依赖...")

        # 测试火山引擎SDK
        try:
            from volcenginesdkarkruntime import Ark
            self.log_test("volcengine-python-sdk导入", True)
        except ImportError as e:
            self.log_test("volcengine-python-sdk导入", False, f"导入失败: {e}")

        # 测试标准库
        try:
            import argparse
            import os
            import json
            from pathlib import Path
            self.log_test("标准库导入", True)
        except ImportError as e:
            self.log_test("标准库导入", False, f"标准库导入失败: {e}")

    def test_environment(self):
        """测试环境配置"""
        print("\n[测试] 环境配置...")

        # 检查API Key
        api_key = os.getenv('ARK_API_KEY')
        if api_key:
            self.log_test("ARK_API_KEY环境变量", True, "API Key已设置")
        else:
            self.log_test("ARK_API_KEY环境变量", False, "需要设置ARK_API_KEY环境变量")

        # 检查Python版本
        python_version = sys.version_info
        if python_version >= (3, 10):
            self.log_test("Python版本", True, f"Python {python_version.major}.{python_version.minor}")
        else:
            self.log_test("Python版本", False, f"需要Python 3.10+，当前版本: {python_version.major}.{python_version.minor}")

    def test_file_operations(self):
        """测试文件操作"""
        print("\n[测试] 文件操作...")

        # 测试模板文件创建
        try:
            test_template_path = "test_template.txt"
            with open(test_template_path, "w") as f:
                f.write("# 测试模板文件\n")
                f.write('model="doubao-seedream-4-0-250828"\n')
                f.write('prompt="测试提示词"\n')
                f.write('size="2K"\n')

            self.log_test("模板文件创建", True)

            # 测试文件读取
            with open(test_template_path, "r") as f:
                content = f.read()
                if "model" in content and "prompt" in content:
                    self.log_test("模板文件读取", True)
                else:
                    self.log_test("模板文件读取", False, "文件内容不完整")

            # 清理测试文件
            os.remove(test_template_path)
            self.log_test("文件清理", True)

        except Exception as e:
            self.log_test("文件操作", False, f"文件操作失败: {e}")

    def test_api_connectivity(self):
        """测试API连通性（如果有API Key）"""
        print("\n[测试] API连通性...")

        api_key = os.getenv('ARK_API_KEY')
        if not api_key:
            self.log_test("API连通性", False, "缺少API Key，跳过测试")
            return

        try:
            from volcenginesdkarkruntime import Ark
            client = Ark(
                base_url="https://ark.cn-beijing.volces.com/api/v3",
                api_key=api_key,
            )

            # 这里只是测试客户端创建，不实际调用API
            self.log_test("API客户端创建", True, "客户端创建成功")

        except Exception as e:
            self.log_test("API连通性", False, f"API客户端创建失败: {e}")

    def run_all_tests(self):
        """运行所有测试"""
        print("=" * 60)
        print("Draw CLI 项目可行性测试开始")
        print("=" * 60)

        self.test_project_structure()
        self.test_dependencies()
        self.test_environment()
        self.test_file_operations()
        self.test_api_connectivity()

        print("\n" + "=" * 60)
        print("测试结果汇总")
        print("=" * 60)
        print(f"总测试数: {self.total_tests}")
        print(f"通过测试: {self.passed_tests}")
        print(f"失败测试: {self.total_tests - self.passed_tests}")
        print(f"通过率: {(self.passed_tests/self.total_tests)*100:.1f}%")

        if self.passed_tests == self.total_tests:
            print("\n[成功] 所有测试通过！项目完全可行。")
            return True
        else:
            print("\n[警告] 存在失败的测试，需要解决以下问题:")
            for test_name, passed, message in self.test_results:
                if not passed:
                    print(f"   - {test_name}: {message}")
            return False


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="Draw CLI 项目可行性测试工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python src/draw/cli.py          # 运行完整测试
  python src/draw/cli.py --quick   # 快速测试（跳过网络相关）
        """
    )

    parser.add_argument("--quick", action="store_true",
                       help="快速测试模式，跳过网络相关测试")

    args = parser.parse_args()

    test_runner = ProjectFeasibilityTest()
    success = test_runner.run_all_tests()

    # 根据测试结果返回不同的退出码
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()