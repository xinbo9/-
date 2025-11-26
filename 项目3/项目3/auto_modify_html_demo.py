#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
非交互式HTML文件修改演示脚本
演示如何自动修改和保存HTML文件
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
            # 显示修改前的内容
            print(f"修改前第{line_number}行:")
            print(f"{line_number:3d}: {lines[line_number - 1].rstrip()}")
            print()
            
            # 修改指定行（注意：列表索引从0开始，所以行号减1）
            lines[line_number - 1] = new_content + '\n'
            
            # 保存修改后的内容
            with open(file_path, 'w', encoding='utf-8') as f:
                f.writelines(lines)
            
            print(f"✓ 成功修改文件: {file_path}")
            print(f"✓ 修改行号: {line_number}")
            print(f"✓ 新内容: {new_content}")
            print()
            
            # 显示修改后的内容
            print(f"修改后第{line_number}行:")
            print(f"{line_number:3d}: {new_content}")
            return True
        else:
            print(f"✗ 错误：行号 {line_number} 超出文件范围（文件共有 {len(lines)} 行）")
            return False
            
    except Exception as e:
        print(f"✗ 修改文件时发生错误: {e}")
        return False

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

if __name__ == "__main__":
    # 定义HTML文件路径
    html_file_path = "发货数据录入.html"
    
    print("=" * 60)
    print("        非交互式HTML文件修改演示")
    print("=" * 60)
    
    # 显示文件信息
    show_file_info(html_file_path)
    print()
    
    # 演示修改第106行的border-radius值
    print("演示修改第106行的border-radius值...")
    print()
    
    # 执行修改：将border-radius从6px改为8px
    new_line_content = "            border-radius: 8px;"
    success = modify_html_file(html_file_path, 106, new_line_content)
    
    if success:
        print("\n✓ 修改演示完成！")
        print("\n现在我们来验证修改是否正确保存...")
        print()
        
        # 重新读取文件，验证修改是否保存
        try:
            with open(html_file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            print("从文件中重新读取的第106行内容:")
            print(f"{106:3d}: {lines[105].rstrip()}")
            print()
            
            if lines[105].rstrip() == new_line_content:
                print("✓ 验证成功：修改已正确保存到文件中！")
            else:
                print("✗ 验证失败：修改似乎没有正确保存")
                
        except Exception as e:
            print(f"✗ 验证过程中发生错误: {e}")
    
    print("\n" + "=" * 60)
    print("演示完成")
    print("=" * 60)
    print("\n您可以：")
    print("1. 在浏览器中打开文件查看修改效果")
    print("2. 使用记事本或其他编辑器打开文件确认修改")
    print("3. 运行此脚本多次，每次都会修改并保存文件")
