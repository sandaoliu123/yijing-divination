# GitHub 仓库部署指南

## 📋 准备工作

### 1. 安装 Git
如果还没有安装 Git，请先下载安装：
- 下载地址：https://git-scm.com/downloads
- 安装完成后，重启终端

### 2. 注册 GitHub 账号
- 访问：https://github.com
- 点击右上角 "Sign up" 注册账号

---

## 🚀 部署步骤

### 第一步：在 GitHub 上创建新仓库

1. 登录 GitHub 后，点击右上角的 **+** 号
2. 选择 **"New repository"**
3. 填写仓库信息：
   - **Repository name**: `yijing-divination` (或您喜欢的名字)
   - **Description**: `周易·大衍卜筮 - 易经在线卜卦应用`
   - 选择 **Public** (公开) 或 **Private** (私有)
   - **不要**勾选 "Initialize this repository with" 下的任何选项
4. 点击 **"Create repository"**

---

### 第二步：初始化本地 Git 仓库

打开 PowerShell 或命令提示符，进入项目目录：

```bash
cd d:\project_wolf\mowen
```

然后依次执行以下命令：

```bash
# 1. 初始化 Git 仓库
git init

# 2. 添加所有文件
git add .

# 3. 提交文件
git commit -m "初始提交：周易·大衍卜筮应用"

# 4. 添加远程仓库（请将下面的 URL 替换为您的实际仓库 URL）
git remote add origin https://github.com/您的用户名/yijing-divination.git

# 5. 推送到 GitHub
git branch -M main
git push -u origin main
```

**注意**：请将 `https://github.com/您的用户名/yijing-divination.git` 替换为您实际的仓库 URL！

---

### 第三步：开启 GitHub Pages

1. 进入您的 GitHub 仓库
2. 点击顶部的 **"Settings"** 标签
3. 在左侧菜单中找到 **"Pages"**（在 "Code and automation" 部分）
4. 在 **"Build and deployment"** 下：
   - **Source**: 选择 `Deploy from a branch`
   - **Branch**: 选择 `main` 分支，文件夹选择 `/ (root)`
5. 点击 **"Save"**

---

### 第四步：访问您的网站

等待几分钟（通常1-5分钟），然后您的网站就可以通过以下地址访问了：

```
https://您的用户名.github.io/yijing-divination/
```

---

## 📝 注意事项

### 如果使用其他分支名
如果您的主分支叫 `master` 而不是 `main`，请相应调整命令。

### 更新网站
当您修改了代码后，只需执行：

```bash
git add .
git commit -m "描述您的修改"
git push
```

GitHub Pages 会自动重新部署！

---

## 🎯 项目文件说明

- `index.html` - 主页面（GitHub Pages 默认加载）
- `yijing.html` - 原始页面
- `package.json` - 项目配置
- `vercel.json` - Vercel 配置（可选）
- `.gitignore` - Git 忽略文件

---

## 💡 提示

- 如果您不想使用命令行，也可以使用 GitHub Desktop 图形界面工具：https://desktop.github.com
- 首次推送时，GitHub 可能会要求您验证身份，请按照提示操作

祝您部署顺利！🎉
