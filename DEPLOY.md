# 周易·大衍卜筮 - 部署指南

## 方式一：Vercel部署（推荐）

### 1. 准备工作
确保已安装 Node.js 和 npm

### 2. 安装 Vercel CLI
```bash
npm i -g vercel
```

### 3. 登录 Vercel
```bash
vercel login
```

### 4. 部署项目
在项目目录下运行：
```bash
vercel
```

按照提示操作，几秒钟后就会得到一个免费的部署链接！

---

## 方式二：GitHub Pages

### 1. 创建 GitHub 仓库
将项目推送到 GitHub

### 2. 开启 GitHub Pages
- 进入仓库 Settings
- 找到 Pages 选项
- Source 选择 `main` 分支
- 点击 Save

### 3. 访问网站
几分钟后，您的网站将可通过以下地址访问：
`https://[您的用户名].github.io/[仓库名]/`

---

## 方式三：Netlify

### 1. 访问 Netlify
https://www.netlify.com

### 2. 拖拽部署
直接将项目文件夹拖到 Netlify 网站上即可！

---

## 项目文件说明

- `index.html` / `yijing.html` - 主页面
- `package.json` - 项目配置
- `vercel.json` - Vercel 配置
- `.gitignore` - Git 忽略文件

---

祝您使用愉快！
