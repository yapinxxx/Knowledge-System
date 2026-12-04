# <PROJECT>-Knowledge

[en-US](README.md) · **fs-TW**

<PROJECT> 工課 ê **知識角色**：記錄啥物當咧做、為啥物、紲落來欲做啥，佮學著啥物。伊囥佇程式碼工作區 ê 邊仔，包含 <REPOS>。

```
<WORKSPACE>/
├── <PROJECT>-Code/          程式碼角色（README、ROLES、worktree）
└── <PROJECT>-Knowledge/     這个 repo：知識角色
```

**對遮開始：** [WORK.md](WORK.md) — Active、Waiting、Backlog、Done。**規則：** [GOVERNANCE.md](GOVERNANCE.md) — 角色、啥物囥佇佗位、節奏、核准。**按怎用：** [USER-GUIDE.fs-TW.md](USER-GUIDE.fs-TW.md)。

## 防護規則

這个 repo 囥內部 ê 筆記、草稿佮決策。伊絕對袂使走入去產品 repo 抑是 release。

1. **囥佇程式碼 repo ê 外口。** 無佇任何 worktree 內底，所以產品 repo ê `git add` 無可能共伊加入去。
2. **先囥佇本機。** 佇負責人認為伊成熟進前，毋設 remote；了後嘛干焦會使用私人 ê repo。有 remote 了後，每一个知識 commit 攏愛 push 去遐做備份。
3. **毋寫秘密。** 毋通寫密碼、API key 抑是 token；愛寫伊是按怎設定 ê（比如「用了就擲掉，對 `$APP_TEST_PASSWORD` 提」）。
4. **干焦一个出口，經過負責人。** PR 說明佮 issue 回覆佇遮起草；干焦負責人會當共貼去 <TRACKER>。
5. **程式碼工作區干焦指來遮。** In ê README／CLAUDE.md 寫這个路徑；無任何內容抄入去產品 repo。

## 目錄結構

| 路徑 | 內容 |
|---|---|
| [WORK.md](WORK.md) | 所有 repo 做伙用 ê 唯一工作索引 |
| [GOVERNANCE.md](GOVERNANCE.md) | 規則：角色、權責、節奏、核准、寫作規則 |
| `work/<Key>/` | 每一項當咧做 ê 工課一个資料夾：`NOTES.md`，閣有草稿、報告、圖 |
| `areas/` | 一个功能**這馬** ê 樣：地圖、已經定案 ê 決策、已知 ê 限制。囥較久 |
| `archive/<Key>/` | 做煞 ê 項目，對 `work/` 徙過來 |
| `decisions/` | 一个決策一个檔案，`<YYYY-MM-DD>-<slug>.md`（[範本](templates/decision.md)） |
| `skills/` | 維護這个 repo ê 三个 skill：resume、capture、closeout |
| [templates/](templates/NOTES.md) | NOTES、area 筆記佮決策 ê 範本 |
| [CLEANUP.md](CLEANUP.md) | 收尾一个項目 ê 清單（worktree、branch、container、筆記） |

## 項目 key

用一个 key `<Issue>-<Topic>` 共一个項目 ê 物件串做伙，比如 `123-Login-Timeout`：

| 物件 | 名 |
|---|---|
| 筆記 | `work/123-Login-Timeout/` |
| 臨時 ê worktree | `<repo>-Dev/123-Login-Timeout`、`<repo>-Test/123-Login-Timeout` |
| Branch | `dev/123-login-timeout`、`pr/123-login-timeout`（照團隊 ê 習慣調整） |

所以收尾一个項目是機械式 ê 工課：用伊 ê key 揣出所有物件、清清氣（[CLEANUP.md](CLEANUP.md)），共 `work/<Key>` 徙去 `archive/`。

## 生命週期

| 階段 | 時機 | 工課 |
|---|---|---|
| 記錄 | 做工課 ê 時、每一擺交接（review 揣著 ê 問題、測試結果、PR 留言） | 佇 WORK.md Backlog 寫一逝，附伊 ê 來源 |
| 建立 | 一个項目開始 | 用範本建立 `work/<Key>/NOTES.md`；加入 Active |
| 保持上新 | 每一步：修正 → review → PR → merge | 更新項目 ê State 佮 Next step |
| 分類 | 每禮拜，抑是每一个 release | 每一逝 Backlog：開 tracker issue、留咧，抑是放掉 |
| 收尾 | PR merge、issue 關 | 久長 ê 決策佮陷阱 → `areas/`；清理；歸檔 |
| 退休 | 一份文件已經無正確 | 標做 `superseded`，抑是（經過核准）刪掉 |

## 每禮拜 ê 節奏

- **禮拜內：** session 毋免問就會使記錄佮 commit 知識（干焦家己 ê 檔案），有 remote 就 push。
- **禮拜尾：** 知識檢查（`knowledge-closeout`，Mode B）。Claude 提出這禮拜 ê 計畫；負責人揀欲做啥物。
- **禮拜頭：** 負責人檢查 tag `reviewed` 了後 ê 知識 commit（`git log reviewed..HEAD`）。Session 會提醒負責人。檢查了：`git tag -f reviewed <commit>`。

有 issue ê 物件，伊 ê **狀態**由 <TRACKER> 負責；這个 repo 負責**思考** ê 部分（為啥物、按怎做、學著啥物），佮猶未開 issue ê Backlog。

## 其他角色

程式碼角色（developer、reviewer、fixer、tester、PR preparer）ê worktree 囥佇程式碼工作區。每一擺交接，in 會留一逝予這个角色：「review 揣著 X」、「e2e 過矣，報告佇 …」。這个角色共伊歸檔。
