# 阿里云部署指南

> **说明**：当前代码仓库中未包含历史服务器配置（如 Nginx 配置、部署脚本、CI/CD 工作流或服务器地址），以下文档基于本项目的实际构建结构与路由模式整理，用于指导重新部署或核对现有阿里云环境。

## 1. 项目部署架构特征

本项目为**纯前端静态单页应用（SPA）**，无后端服务与数据库依赖：

- **实际工程目录**：`WordKiller/`（仓库根目录仅包含空锁文件与工程子目录）
- **静态词库文件**：`WordKiller/public/data/vocabulary.json`（构建后输出至 `dist/data/vocabulary.json`）
- **用户学习数据**：全部保存在浏览器 `localStorage`（`wordkiller-*` 键）
- **路由模式**：`WordKiller/src/router/index.ts` 使用 `createWebHistory(import.meta.env.BASE_URL)`（History 模式）

---

## 2. 本地打包构建

Node.js 版本要求：`^22.18.0 || >=24.12.0`（见 `WordKiller/package.json`）。

```bash
cd WordKiller
npm install
npm run build
```

构建完成后会在 `WordKiller/dist/` 生成全部静态资源：

```text
WordKiller/dist/
├── index.html
├── favicon.ico
├── assets/
└── data/
    └── vocabulary.json
```

> **提示**：`npm run build` 会执行 `vue-tsc --build` 类型检查与 `vite build`。若部署到域名子路径（如 `/wordkiller/`），需先在 `WordKiller/vite.config.ts` 中配置 `base: '/wordkiller/'` 后再打包。

---

## 3. 方式一：阿里云 ECS + Nginx（最常见）

### 3.1 上传构建产物

将本地生成的 `WordKiller/dist/` 内容上传至阿里云 ECS 站点目录（路径以服务器实际配置为准，如 `/var/www/wordkiller`）：

```bash
# 本地执行示例：同步 dist 目录到服务器
rsync -avz --delete WordKiller/dist/ <user>@<ecs-ip>:/var/www/wordkiller/
```

### 3.2 Nginx 配置要点

由于路由使用 HTML5 History 模式（`/dictation` 等路径无真实文件），**必须配置 `try_files` 回退到 `index.html`**，否则直接访问或刷新听写页面会报 `404`。此外词库 `vocabulary.json` 体积约 850KB，建议开启 `gzip` 压缩：

```nginx
server {
    listen 80;
    # 替换为实际域名或服务器公网 IP
    server_name your-domain.com;

    root /var/www/wordkiller;
    index index.html;

    # 开启 gzip 压缩，显著减小 vocabulary.json 与 JS/CSS 传输体积
    gzip on;
    gzip_min_length 1k;
    gzip_types text/plain text/css application/javascript application/json;

    # SPA History 路由回退
    location / {
        try_files $uri $uri/ /index.html;
    }

    # 静态资源缓存（带 hash 的构建产物可长缓存）
    location /assets/ {
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    # 词表文件避免过长强缓存，方便后续更新词库
    location /data/ {
        expires 1h;
        add_header Cache-Control "public";
    }
}
```

### 3.3 生效配置

```bash
sudo nginx -t
sudo systemctl reload nginx
```

> **防火墙与安全组**：若通过公网访问，需确认阿里云控制台 **ECS 安全组**已放行 `80`（HTTP）或 `443`（HTTPS）端口。

---

## 4. 方式二：阿里云 OSS 静态网站托管

如果不使用 ECS，而是直接托管在阿里云 OSS：

1. 将 `WordKiller/dist/` 下所有文件上传至 Bucket 根目录。
2. 在 OSS 控制台开启 **静态页面**，设置：
   - **默认首页**：`index.html`
   - **默认 404 页**：`index.html`（用于兼容 `/dictation` 等 History 路由刷新）
3. 绑定自定义域名并按需配置 CDN 与 HTTPS 证书。

---

## 5. 上线前核对清单（需与你的实际环境确认）

- [ ] 确认阿里云账号下对应的资源形态（ECS + Nginx / 轻量应用服务器 / OSS）。
- [ ] 确认服务器实际站点目录路径与域名/HTTPS 配置。
- [ ] 部署后验证首页加载、`data/vocabulary.json` 请求状态（HTTP 200）、以及进入 `/dictation` 后刷新浏览器是否正常渲染而非 404。
- [ ] 建议顺手在服务器或本地备份一份实际的 Nginx 配置文件，或纳入本仓库管理以免再次遗忘。
