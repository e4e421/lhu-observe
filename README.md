# 龍華科技大學｜校園輿情監測站

此版本以 Google 新聞 RSS 搜尋索引蒐集公開新聞標題、來源及連結，每小時第 17 分啟動 GitHub Actions；排程可能延遲。RSS 搜尋不是有穩定服務保證的正式 API，平台可能改變或限制存取。系統只以標題篩選校名，可能遺漏或誤納資料，並非全網監測。Dcard、Threads、Facebook 目前僅提供搜尋入口，沒有自動蒐集。

## 首次啟用

1. 在儲存庫 Settings → Pages → Build and deployment 選擇 **Deploy from a branch**、`main`、`/(root)` 並儲存。網站可能需要數分鐘才會啟用。GitHub Pages 為公開網站。
2. 到 Actions → 更新公開新聞 → Run workflow 手動執行第一次。若 Actions 被停用，先依 GitHub 畫面啟用；若提交資料失敗，檢查 Actions 的 workflow permissions 是否允許寫入。之後會依排程執行。
3. 預期網址為 https://e4e421.github.io/lhu-observe/ 。若無資料，先看 Actions 執行結果；畫面顯示的時間為最後一次成功更新，失敗時沿用舊資料。

## 資料與隱私

儲存庫與 Pages 公開：新聞索引和程式可被任何人查看，請勿在檔案中放置帳密、個資、未公開處理紀錄或機密。手動新增、備註和狀態僅存於本機瀏覽器，可能因清理瀏覽器資料而消失，不會跨裝置同步或備份。新聞及摘要僅供人工查核；關鍵字標記不代表事實成立或確為負面。

執行 `python scripts/update_news.py` 可手動更新，失敗時保留舊資料；測試為 `python -m unittest discover -s tests`。
