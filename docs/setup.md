# AI 每日早报 - 配置指南

## 1. 注册 Server酱（用于推送到微信）

1. 打开 https://sct.ftqq.com
2. 使用 GitHub 或微信扫码登录
3. 登录后复制你的 **SendKey**（一串字符）
4. 你会在微信上收到一条关注 "Server酱" 的消息通知

## 2. 配置本项目

1. 进入项目目录：
   ```powershell
   cd D:\One
   ```

2. 复制配置模板：
   ```powershell
   copy .env.example .env
   ```

3. 编辑 `.env` 文件，填入你的 SendKey：
   ```
   SERVERCHAN_SENDKEY=你复制的SendKey
   ```

## 3. 安装依赖

```powershell
cd D:\One
pip install -r requirements.txt
```

## 4. 测试运行

```powershell
cd D:\One
python run_daily.py
```

如果一切正常，你的微信会收到一条推送消息。

## 5. 设置定时任务（每天早8点自动运行）

用管理员身份打开 PowerShell，运行：

```powershell
schtasks /Create /SC DAILY /TN "DailyAINews" /TR "python D:\One\run_daily.py" /ST 08:00
```

如果想查看运行日志：

```powershell
schtasks /Create /SC DAILY /TN "DailyAINews" /TR "cmd /c python D:\One\run_daily.py >> D:\One\archive\cron.log 2>&1" /ST 08:00
```

## 可选：企业微信备选推送

如果 Server酱 不可用，可以配置企业微信机器人作为备选：

1. 在企业微信中创建一个群聊
2. 群设置 → 群机器人 → 添加机器人
3. 复制 Webhook URL
4. 填入 `.env` 文件的 `WECOM_WEBHOOK_URL`

## 查看存档

每天运行后，文章记录会保存在 `archive/YYYY-MM-DD.json` 文件中。
