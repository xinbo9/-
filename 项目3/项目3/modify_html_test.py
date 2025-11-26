#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
HTML文件修改测试脚本
演示如何使用Python修改和保存HTML文件
"""

import os

def modify_html_file(file_path, line_number, new_content):
    """修改HTML文件中的指定行并保存"""
    try:
        # 读取文件内容
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # 检查行号是否有效
        if 1 <= line_number <= len(lines):
            # 修改指定行（注意：列表索引从0开始，所以行号减1）
            lines[line_number - 1] = new_content + '\n'
            
            # 保存修改后的内容
            with open(file_path, 'w', encoding='utf-8') as f:
                f.writelines(lines)
            
            print(f"✓ 成功修改文件: {file_path}")
            print(f"✓ 修改行号: {line_number}")
            print(f"✓ 新内容: {new_content}")
        else:
            print(f"✗ 错误：行号 {line_number} 超出文件范围（文件共有 {len(lines)} 行）")
            
    except Exception as e:
        print(f"✗ 修改文件时发生错误: {e}")

def show_file_info(file_path):
    """显示文件信息"""
    try:
        # 检查文件是否存在
        if os.path.exists(file_path):
            # 获取文件大小
            file_size = os.path.getsize(file_path)
            # 读取文件行数
            with open(file_path, 'r', encoding='utf-8') as f:
                line_count = len(f.readlines())
            
            print(f"文件信息：")
            print(f"- 文件名: {os.path.basename(file_path)}")
            print(f"- 路径: {file_path}")
            print(f"- 大小: {file_size} 字节")
            print(f"- 行数: {line_count}")
        else:
            print(f"✗ 文件不存在: {file_path}")
            
    except Exception as e:
        print(f"✗ 获取文件信息时发生错误: {e}")

def show_specific_line(file_path, line_number):
    """显示文件中的指定行"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        if 1 <= line_number <= len(lines):
            print(f"第 {line_number} 行的内容:")
            print(f"{line_number:3d}: {lines[line_number - 1].rstrip()}")
        else:
            print(f"✗ 错误：行号 {line_number} 超出文件范围（文件共有 {len(lines)} 行）")
            
    except Exception as e:
        print(f"✗ 读取文件时发生错误: {e}")

if __name__ == "__main__":
    # 定义HTML文件路径
    html_file_path = "发货数据录入.html"
    
    print("=" * 60)
    print("        HTML文件修改测试脚本")
    print("=" * 60)
    
    # 显示文件信息
    show_file_info(html_file_path)
    print()
    
    # 显示第106行（用户提到的border-radius行）
    print("当前第106行的内容（border-radius设置）:")
    show_specific_line(html_file_path, 106)
    print()
    
    # 询问用户是否要修改这一行
    user_input = input("是否要修改第106行的border-radius值？(y/n): ")
    
    if user_input.lower() == 'y':
        # 获取用户输入的新值
        new_radius = input("请输入新的border-radius值（例如：8px）: ")
        
        # 构造新的CSS行
        new_line_content = f"            border-radius: {new_radius};"
        
        # 执行修改
        print("\n正在修改文件...")
        modify_html_file(html_file_path, 106, new_line_content)
        
        # 显示修改后的内容
        print("\n修改后的内容:")
        show_specific_line(html_file_path, 106)
        
        print("\n✓ 修改完成！您可以在浏览器中打开文件查看效果。")
    else:
        print("\n操作已取消。")
    
    print("\n" + "=" * 60)
    print("脚本执行完毕")
    print("=" * 60)
