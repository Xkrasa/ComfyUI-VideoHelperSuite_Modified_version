# Video Combine 节点修改说明

## 修改概述

对 `VideoCombine` 节点进行了增强，新增了一个视频文件路径输出，使得用户可以直接获取生成的视频文件路径。

## 修改内容

### 1. 输出类型修改

**修改前:**
```python
RETURN_TYPES = ("VHS_FILENAMES",)
RETURN_NAMES = ("Filenames",)
```

**修改后:**
```python
RETURN_TYPES = ("VHS_FILENAMES", "STRING")
RETURN_NAMES = ("Filenames", "video_path")
```

### 2. 返回值修改

**修改前:**
```python
return {"ui": {"gifs": [preview]}, "result": ((save_output, output_files),)}
```

**修改后:**
```python
# 获取最终的视频文件路径
final_video_path = output_files[-1] if output_files else ""
return {"ui": {"gifs": [preview]}, "result": ((save_output, output_files), final_video_path)}
```

### 3. 边界情况处理

所有早期返回的情况都已更新，确保始终返回两个值：
- 当没有图像输入时：`return ((save_output, []), "")`
- 当图像张量为空时：`return ((save_output, []), "")`
- 当批处理未完成时：`return {"ui": {"unfinished_batch": [True]}, "result": ((save_output, []), "")}`

## 新功能特性

### 新增输出：`video_path`
- **类型**: STRING
- **描述**: 返回生成的视频文件的完整路径
- **用途**: 
  - 可以传递给其他节点进行后续处理
  - 便于外部程序或脚本调用
  - 支持自动化工作流

### 使用示例

```python
# 在工作流中使用
video_combine_node = VideoCombine()
filenames, video_path = video_combine_node.combine_video(
    frame_rate=24,
    loop_count=0,
    images=image_batch,
    filename_prefix="my_video",
    format="video/h264-mp4",
    save_output=True
)

# video_path 现在包含完整的文件路径，例如:
# "/path/to/ComfyUI/output/my_video_00001.mp4"
```

## 兼容性

- ✅ **向后兼容**: 现有工作流仍然可以正常工作
- ✅ **新功能可选**: 新的输出是额外的，不影响现有功能
- ✅ **类型安全**: 新输出使用标准的STRING类型

## 应用场景

1. **自动化工作流**: 将生成的视频路径传递给文件处理节点
2. **批量处理**: 收集多个视频文件路径进行批量操作
3. **外部集成**: 与外部程序或API集成时需要文件路径
4. **条件处理**: 根据生成的文件路径进行条件判断

## 测试

运行测试脚本验证修改：
```bash
python test_video_combine_modification.py
```

## 注意事项

- 当没有生成文件时，`video_path` 返回空字符串 `""`
- 当有多个输出文件时，返回最后一个文件的路径（通常是最完整的版本）
- 路径格式遵循操作系统标准（Windows使用反斜杠，Unix系统使用正斜杠）