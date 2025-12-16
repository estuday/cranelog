#!/usr/bin/env python3
"""
CraneLog 文件日志演示脚本
展示将日志保存到本地文件的功能
"""

import cranelog
from cranelog import get_logger, DEBUG


def demo_module_level_file_logging():
    """演示模块级文件日志"""
    print("\n" + "=" * 60)
    print("演示模块级文件日志")
    print("=" * 60)

    # 添加文件处理器（使用默认文件名）
    log_file = cranelog.add_file_handler()
    print(f"日志文件保存到: {log_file}")

    cranelog.debug("这条 DEBUG 日志会同时输出到终端和文件")
    cranelog.info("这条 INFO 日志也会保存到文件")
    cranelog.warning("WARNING 级别的日志")
    cranelog.error("ERROR 级别的日志")

    # 获取当前所有日志文件路径
    log_files = cranelog.get_log_files()
    print(f"当前日志文件: {log_files}")

    # 移除文件处理器
    cranelog.remove_file_handler()
    cranelog.info("这条日志只输出到终端，不保存到文件")


def demo_custom_filename():
    """演示自定义文件名"""
    print("\n" + "=" * 60)
    print("演示自定义日志文件名")
    print("=" * 60)

    # 使用自定义文件名
    log_file = cranelog.add_file_handler("my_app.log")
    print(f"日志文件保存到: {log_file}")

    cranelog.info("使用自定义文件名 my_app.log")
    cranelog.info("用户 %s 执行了操作 %s", "张三", "登录")

    # 清理
    cranelog.remove_file_handler()


def demo_logger_instance_file_logging():
    """演示 Logger 实例的文件日志"""
    print("\n" + "=" * 60)
    print("演示 Logger 实例的文件日志")
    print("=" * 60)

    # 方式1: 创建 Logger 时指定日志文件
    logger1 = get_logger("app1", level=DEBUG, log_file="app1.log")
    logger1.info("Logger 创建时指定了日志文件")
    logger1.debug("调试信息也会记录到 app1.log")

    # 方式2: 创建后添加文件处理器
    logger2 = get_logger("app2", level=DEBUG)
    logger2.add_file_handler("app2.log")
    logger2.info("后续添加的文件处理器")

    # 一个 Logger 可以有多个日志文件
    logger2.add_file_handler("app2_backup.log")
    logger2.warning("这条日志会写入两个文件")

    # 获取所有日志文件
    print(f"Logger2 的日志文件: {logger2.get_log_files()}")

    # 清理
    logger1.close()
    logger2.close()


def demo_log_to_directory():
    """演示将日志保存到指定目录"""
    print("\n" + "=" * 60)
    print("演示将日志保存到指定目录")
    print("=" * 60)

    # 保存到 logs 目录下
    log_file = cranelog.add_file_handler("logs/application.log")
    print(f"日志文件保存到: {log_file}")

    cranelog.info("日志保存到 logs 目录")
    cranelog.info("目录会自动创建")

    # 清理
    cranelog.remove_file_handler()


def main():
    """主函数"""
    print("=" * 60)
    print("CraneLog 文件日志演示")
    print("=" * 60)

    # 设置全局日志级别为 DEBUG
    cranelog.set_default_level(DEBUG)

    # 运行各种演示
    demo_module_level_file_logging()
    demo_custom_filename()
    demo_logger_instance_file_logging()
    demo_log_to_directory()

    print("\n" + "=" * 60)
    cranelog.info("演示结束")
    print("=" * 60)
    
    print("\n提示: 查看生成的 .log 文件以验证日志内容")


if __name__ == "__main__":
    main()

