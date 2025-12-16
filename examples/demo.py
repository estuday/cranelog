#!/usr/bin/env python3
"""
CraneLog 演示脚本
展示日志工具的各种功能
"""

import cranelog
from cranelog import get_logger, DEBUG, VIBRANT_SCHEME


def standalone_function():
    """普通函数中的日志"""
    cranelog.info("这是在普通函数中打印的日志")
    cranelog.debug("函数名会自动显示")


class MyService:
    """演示类中的日志"""

    def __init__(self):
        cranelog.info("MyService 初始化")

    def process(self):
        """实例方法"""
        cranelog.info("在实例方法中打印日志")
        cranelog.warning("类名和方法名都会显示")

    @classmethod
    def class_method(cls):
        """类方法"""
        cranelog.info("这是类方法中的日志")

    @staticmethod
    def static_method():
        """静态方法"""
        cranelog.info("这是静态方法中的日志")


def demo_log_levels():
    """演示不同日志级别"""
    print("\n" + "=" * 60)
    print("演示不同日志级别")
    print("=" * 60)

    cranelog.debug("DEBUG - 调试信息，用于开发调试")
    cranelog.info("INFO - 普通信息，记录正常运行状态")
    cranelog.warning("WARNING - 警告信息，需要注意但不影响运行")
    cranelog.error("ERROR - 错误信息，出现了问题")
    cranelog.critical("CRITICAL - 严重错误，程序可能无法继续")


def demo_function_context():
    """演示函数上下文"""
    print("\n" + "=" * 60)
    print("演示函数和类的上下文显示")
    print("=" * 60)

    # 普通函数
    standalone_function()

    # 类中的方法
    service = MyService()
    service.process()
    MyService.class_method()
    MyService.static_method()


def demo_custom_logger():
    """演示自定义 Logger"""
    print("\n" + "=" * 60)
    print("演示自定义 Logger 实例")
    print("=" * 60)

    # 创建自定义 logger
    logger = get_logger("myapp", level=DEBUG)
    logger.debug("使用自定义 logger")
    logger.info("可以设置不同的日志级别")

    # 使用鲜艳配色方案
    vibrant_logger = get_logger("vibrant", level=DEBUG, color_scheme=VIBRANT_SCHEME)
    vibrant_logger.info("使用鲜艳配色方案")
    vibrant_logger.warning("颜色更加明亮")


def demo_message_formatting():
    """演示消息格式化"""
    print("\n" + "=" * 60)
    print("演示消息格式化")
    print("=" * 60)

    # % 风格格式化
    cranelog.info("用户 %s 登录成功", "张三")
    cranelog.info("处理了 %d 条记录", 100)

    # format 风格格式化
    cranelog.info("任务 {task} 完成", task="数据同步")


def main():
    """主函数"""
    print("=" * 60)
    print("CraneLog 演示")
    print("=" * 60)

    # 设置全局日志级别为 DEBUG
    cranelog.set_default_level(DEBUG)

    # 在模块级别打印日志
    cranelog.info("程序启动")

    # 演示各种功能
    demo_log_levels()
    demo_function_context()
    demo_custom_logger()
    demo_message_formatting()

    print("\n" + "=" * 60)
    cranelog.info("演示结束")
    print("=" * 60)


if __name__ == "__main__":
    main()
