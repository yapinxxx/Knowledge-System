---
status: current
authority: 專案知識系統 ê 設計佮導入說明（通用、會當重複用）
source: 家己 ê 實務；對一个實際咧運作 ê 知識 repo 整理出來，專案 ê 細節攏提掉矣
verified: 2026-11-13
superseded_by:
expires:
---

# 知識系統 — 設計佮導入

[en-US](<Knowledge System.md>) · **fs-TW**

一个用 git 管理 ê 細 **知識 repo**，囥佇專案 ê 程式碼 repo 邊仔，保存程式碼保存袂著 ê 物件：啥物當咧做、決策 ê 原因、出過啥物問題閣按怎解決，佮猶賰啥物。三个 agent skill 負責予伊保持上新（resume → capture → closeout）。

**目標：** 任何人過幾若禮拜抑是幾若月轉來做這份工課，攏會當真緊揣轉來脈絡、了解進前 ê 決策，毋免重複調查就接落去做。

會當直接抄 ê 檔案佇 [kit/](kit/README.fs-TW.md)。佮專案有關係 ê 物件攏改做 `<PLACEHOLDER>`。日常按怎用：[使用指南](kit/USER-GUIDE.fs-TW.md)。

## 核心原則

1. **每一款知識干焦一个權威來源。** 程式碼講程式碼做啥物；issue tracker 負責 issue 佮 PR ê 狀態；這个 repo 負責「為啥物」佮猶未追蹤 ê backlog。其他 ê 所在攏用連結，毋抄。
2. **筆記負責原因，tracker 負責狀態。** 干焦囥 PR／issue 號碼，毋通共in ê 狀態當做事實；欲相信筆記進前，先查 tracker。
3. **一个項目一支 key。** `<Issue>-<Topic>` 做筆記資料夾、worktree 佮 branch ê 名，所以收尾就是揣 key 閣清理。
4. **短、有來源、有標記。** 每一个事實攏標 `[verified]`（佇程式碼、測試、git、tracker 看過）抑是 `[assumed]`。用袂變 ê 識別名（function 名、PR 號碼），毋用行號抑是 hash。
5. **寫角色，毋寫人名。** 紀錄寫「負責人」、「reviewer」、「tester」，按呢交予別人了後嘛讀會通。
6. **平常小寡記，了後才整理。** 工課 ê 過程記佇 `work/<key>/`；收尾 ê 時共久長 ê 知識徙去 `areas/<feature>.md`；過程紀錄歸檔。
7. **會使自由改，每禮拜檢查。** Agent 毋免問就會使 commit 知識 ê 改變；負責人一禮拜檢查一擺 `git log reviewed..HEAD`，然後徙 `reviewed` tag。
8. **久長 ê 文件有 front matter**（`status`、`authority`、`source`、`verified`、`superseded_by`、`expires`），予 script 會當揣出過時、到期抑是揣無後繼 ê 文件。
9. **防護規則。** 囥佇所有程式碼 repo ê 外口、絕對毋綴 release 出去、無秘密、干焦負責人會當貼去 tracker。

## 結構

```
<PROJECT>-Knowledge/
├── README.md        對遮開始：結構、key、生命週期、節奏
├── USER-GUIDE.md    日常使用指南（閣有 .fs-TW.md）
├── GOVERNANCE.md    角色、權威來源、核准、寫作規則
├── WORK.md          唯一 ê 索引：Active、Waiting、Backlog、Done
├── CLEANUP.md       收尾一个項目 ê 清單
├── work/<Key>/      當咧做 ê 項目 ê NOTES.md 佮草稿／報告（臨時）
├── areas/           一个功能這馬 ê 樣（久長）
├── decisions/       一个決策一个檔案，<YYYY-MM-DD>-<slug>.md
├── archive/<Key>/   做煞 ê 項目
├── templates/       NOTES.md、area.md、decision.md
└── skills/          knowledge-resume、knowledge-capture、knowledge-closeout
```

## 生命週期佮節奏

| 時機 | 做啥物 | Skill |
|---|---|---|
| 新 ê 工課進前 | 讀紀錄，佇 tracker 佮 git 確認狀態，予一份簡報 | `knowledge-resume` |
| 做工課 ê 時、每一擺交接 | 記決策、問題、陷阱、交接、backlog | `knowledge-capture` |
| PR merge 了後 | 整理入去 area 筆記、後續囥入 backlog、歸檔，會使做恢復測試 | `knowledge-closeout` Mode A |
| 禮拜尾 | 檢查 script 加上 tracker 盤點；提出計畫；干焦做負責人揀 ê | `knowledge-closeout` Mode B |
| 禮拜頭 | 負責人檢查猶未檢查 ê 知識 commit；徙 `reviewed` tag | — |

## 用佇新 ê 專案

1. 共 `kit/` 抄去一个佇所有程式碼 repo **外口** ê 新資料夾，比如 `<WORKSPACE>/<PROJECT>-Knowledge/`，閣 `git init`。先毋設 remote（了後嘛干焦私人 ê repo）。
2. 換掉佔位符（`grep -rn '<[A-Z_]*>' .` 會共in列出來）：

   | 佔位符 | 意思 | 例 |
   |---|---|---|
   | `<PROJECT>` | 專案名 | `Acme` |
   | `<KNOWLEDGE_REPO>` | 知識 repo ê 絕對路徑 | `~/work/Acme-Knowledge` |
   | `<REPOS>` | 包含 ê 程式碼 repo，寫做 `org/name` | `org/backend`、`org/web` |
   | `<TRACKER>` | Issue tracker，佮 agent 按怎讀伊 | Gitea／GitHub／GitLab／Jira，透過伊 ê MCP 抑是 CLI |
   | `<MAIN_BRANCH>`／`<RELEASE_BRANCH>` | 整合佮 release ê branch | `main`、`release/x.y` |
   | `<SKILL_LINK_DIR>` | Claude 揣 skill ê 所在 | `~/.claude/skills/` 抑是一个 plugin ê `skills/` |
   | `<NOTES_LANG>`／`<COMMIT_LANG>` | 筆記／commit message 用 ê 語言 | en-US／zh-TW |

3. 共 skill 改名做 `<project>-knowledge-resume|capture|closeout`（資料夾佮 `name:` 攏愛改），閣佇每一个 `description` 寫產品名，按呢就算無提著知識 repo，skill 嘛會家己啟動。
4. 共每一个 skill 資料夾 symlink 去 `<SKILL_LINK_DIR>`。Repo 若徙位，檢查 script 會報 `skill links: BROKEN`。
5. 第一个 commit，然後 `git tag reviewed HEAD`。
6. 佇每一个程式碼工作區 ê `README`／`CLAUDE.md` 加一逝指向知識 repo（干焦指標，毋通共內容抄入去）。
7. 選擇性：等習慣穩定了後，才替 skill 寫評測（每一个 case 一份 prompt 佮評分標準）。

## 毋囥入來 ê 物件

- 任何秘密：寫值是*按怎*設定（`from $APP_TEST_PASSWORD`），毋寫值本身。
- 共享筆記內底 ê 人名、客戶資料、內部主機名。
- 程式碼事實、使用手冊抑是 tracker 狀態 ê 副本 — 用連結指去權威來源。

## 佇這个筆記庫 ê 用途

這个筆記庫干焦是檢視工具佮個人日記；專案知識愛先寫入去彼个專案 ê 知識 repo。這頁佮 `kit/` 愛保持通用：無任何專案資料。
