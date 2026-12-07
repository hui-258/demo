# GLOBELINGO GitHub Pages

這個資料夾就是可直接發布到 GitHub Pages 的靜態網站根目錄。

## 用 GitHub 網頁介面發布

1. 在 GitHub 建立一個新的 repository，例如 `globelingo-demo`。
2. 將這個資料夾內的所有檔案上傳到 repository 根目錄；`index.html` 必須位於根目錄。
3. 開啟 repository 的 **Settings → Pages**。
4. 在 **Build and deployment** 選擇 **Deploy from a branch**。
5. Branch 選 `main`、資料夾選 `/ (root)`，按 **Save**。
6. 等待 GitHub Actions 完成後，Pages 頁面會顯示公開網址。

若 repository 名稱不是 `<你的帳號>.github.io`，網址通常會是：

`https://<你的帳號>.github.io/<repository名稱>/`

這個展示版使用相對資源路徑與 Hash 路由，適合放在 repository 子路徑。

## 本機預覽

```bash
python start-demo.py
```

網站資料只儲存在訪客目前瀏覽器的 localStorage；這是展示版，不包含後端資料庫、即時新聞或 AI API。
