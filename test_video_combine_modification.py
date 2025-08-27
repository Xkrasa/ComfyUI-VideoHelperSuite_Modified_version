#!/usr/bin/env python3
"""
测试VideoCombine节点修改的脚本
验证新增的video_path输出是否正常工作
"""

import sys
import os
sys.path.append('.')

# 模拟导入必要的模块
try:
    from videohelpersuite.nodes import VideoCombine
    print("✅ 成功导入VideoCombine类")
    
    # 检查返回类型
    return_types = VideoCombine.RETURN_TYPES
    return_names = VideoCombine.RETURN_NAMES
    
    print(f"📋 返回类型: {return_types}")
    print(f"📋 返回名称: {return_names}")
    
    # 验证修改是否正确
    expected_types = ("VHS_FILENAMES", "STRING")
    expected_names = ("Filenames", "video_path")
    
    if return_types == expected_types:
        print("✅ 返回类型修改正确")
    else:
        print(f"❌ 返回类型不匹配，期望: {expected_types}, 实际: {return_types}")
    
    if return_names == expected_names:
        print("✅ 返回名称修改正确")
    else:
        print(f"❌ 返回名称不匹配，期望: {expected_names}, 实际: {return_names}")
    
    print("\n🎯 修改总结:")
    print("- 增加了第二个输出 'video_path' (STRING类型)")
    print("- 该输出将返回生成的视频文件的完整路径")
    print("- 可以用于后续节点处理或外部程序调用")
    
except ImportError as e:
    print(f"❌ 导入失败: {e}")
    print("请确保在ComfyUI环境中运行此脚本")

except Exception as e:
    print(f"❌ 测试过程中出现错误: {e}")