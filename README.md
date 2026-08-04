# 灵动点击

一个 macOS Finder 右键快速操作工具。

## 功能

- 复制绝对路径：将选中文件或文件夹的绝对路径复制到剪贴板。
- 创建文件夹：在目标目录创建新文件夹。
- 创建EXCLE：在目标目录创建空白 `.xlsx` 文件。
- 创建WORD：在目标目录创建空白 `.docx` 文件。
- 创建PPT：在目标目录创建单页空白 `.pptx` 文件。

选中文件时，Office 文件创建在该文件所在的目录；选中文件夹时，创建在该文件夹内。重名文件会自动追加编号。

## 安装

下载 [PathCopy.dmg](dist/PathCopy.dmg)，将“灵动点击.app”拖入 Applications 文件夹，然后启动一次应用。

若 Finder 右键菜单没有显示，请在“系统设置 → 通用 → 登录项与扩展 → Finder 扩展”中启用“灵动点击”，然后重新打开 Finder。

## 构建

需要 Xcode 与 macOS 13 或更高版本：

```zsh
zsh scripts/package_dmg.sh
```

生成的安装包位于 `dist/PathCopy.dmg`。
