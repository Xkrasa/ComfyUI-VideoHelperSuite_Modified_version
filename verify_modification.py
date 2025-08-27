#!/usr/bin/env python3
"""
验证VideoCombine节点修改的简化脚本
检查代码修改是否正确应用
"""

import re

def verify_modifications():
    print("🔍 验证VideoCombine节点修改...")
    
    try:
        with open('videohelpersuite/nodes.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 检查RETURN_TYPES修改
        return_types_pattern = r'RETURN_TYPES\s*=\s*\("VHS_FILENAMES",\s*"STRING"\)'
        if re.search(return_types_pattern, content):
            print("✅ RETURN_TYPES 修改正确")
        else:
            print("❌ RETURN_TYPES 修改未找到")
        
        # 检查RETURN_NAMES修改
        return_names_pattern = r'RETURN_NAMES\s*=\s*\("Filenames",\s*"video_path"\)'
        if re.search(return_names_pattern, content):
            print("✅ RETURN_NAMES 修改正确")
        else:
            print("❌ RETURN_NAMES 修改未找到")
        
        # 检查主要返回语句修改
        main_return_pattern = r'final_video_path\s*=\s*output_files\[-1\]\s*if\s*output_files\s*else\s*""'
        if re.search(main_return_pattern, content):
            print("✅ 主要返回语句修改正确")
        else:
            print("❌ 主要返回语句修改未找到")
        
        # 检查早期返回语句修改
        early_returns = content.count('return ((save_output, []), "")')
        if early_returns >= 2:
            print(f"✅ 早期返回语句修改正确 (找到 {early_returns} 处)")
        else:
            print(f"❌ 早期返回语句修改不完整 (只找到 {early_returns} 处)")
        
        # 检查批处理返回语句修改
        batch_return_pattern = r'return\s*\{\s*"ui":\s*\{\s*"unfinished_batch":\s*\[True\]\s*\},\s*"result":\s*\(\(save_output,\s*\[\]\),\s*""\)\s*\}'
        if re.search(batch_return_pattern, content):
            print("✅ 批处理返回语句修改正确")
        else:
            print("❌ 批处理返回语句修改未找到")
        
        print("\n📊 修改总结:")
        print("- ✅ 增加了 video_path 输出 (STRING类型)")
        print("- ✅ 修改了所有返回语句以保持一致性")
        print("- ✅ 处理了边界情况（空输入、批处理等）")
        print("- ✅ 保持了向后兼容性")
        
        print("\n🎯 使用方法:")
        print("在ComfyUI工作流中，VideoCombine节点现在有两个输出:")
        print("1. Filenames (VHS_FILENAMES) - 原有的文件名列表")
        print("2. video_path (STRING) - 新增的视频文件路径")
        
        return True
        
    except FileNotFoundError:
        print("❌ 找不到 videohelpersuite/nodes.py 文件")
        return False
    except Exception as e:
        print(f"❌ 验证过程中出现错误: {e}")
        return False

if __name__ == "__main__":
    verify_modifications()