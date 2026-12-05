# 知識系統

[en-US](../README.md) · **fs-TW**

用 Git 保存軟體專案 ê 工課脈絡。知識 repo 囥佇程式碼 repo 邊仔，記錄當初為啥物按呢決定、歹揣 ê 問題是按怎解決，佮後一个接手 ê 人抑是 agent session 愛先做啥物。

[Starter kit](../kit/README.fs-TW.md) 會當直接抄去家己 ê 專案用。內底有 Markdown templates、三个 agent skill、收尾清單，佮一个干焦讀資料 ê health check。

## 資料愛去佗位揣

| 欲知影啥物 | 去佗位揣 |
| --- | --- |
| 軟體這馬是按怎運作 | 產品 repo ê 程式碼佮測試 |
| Issue 猶開咧無，抑是 PR merge 矣無 | 去 issue tracker 抑是 code forge 查。筆記留 issue 抑是 PR 號碼，予讀 ê 人會當查上新 ê 狀態。 |
| 為啥物揀這个方案，抑是放棄另外一个 | `decisions/<date>-<slug>.md` |
| 猶咧做 ê 工課愛對佗位接落去 | [`WORK.md`](../kit/WORK.md) 佮 `work/<Key>/NOTES.md` |
| 一个功能按怎組起來，有啥物限制，抑是捌修過啥物 | `areas/<feature>.md` |
| 猶愛做、嘛猶未開 issue ê 工課 | [`WORK.md`](../kit/WORK.md) 內底 ê Backlog |

逐項工課攏有一个 key，親像 `123-Login-Timeout`。筆記、worktree 佮 branch 攏用仝一个 key，交接佮收尾 ê 時就揣會著對應 ê 紀錄佮 checkout。

## 工課按怎行

| 時機 | Skill | 會留落啥物 |
| --- | --- | --- |
| 開始抑是接續工課 | [`knowledge-resume`](../kit/skills/knowledge-resume/SKILL.md) | 對筆記、Git 佮 tracker 整理出一份短短 ê 簡報，講這馬 ê 狀態佮下一步 |
| 學著值得記落來 ê 代誌 | [`knowledge-capture`](../kit/skills/knowledge-capture/SKILL.md) | 決策、debug 筆記、交接紀錄，抑是 backlog 項目 |
| 一項工課做煞 | [`knowledge-closeout`](../kit/skills/knowledge-closeout/SKILL.md) Mode A | 更新 area 筆記，共後續工課囥入去 backlog，閣共工課資料夾歸檔 |
| 逐禮拜檢查 | [`knowledge-closeout`](../kit/skills/knowledge-closeout/SKILL.md) Mode B | 一份檢查報告佮一份計畫，予負責人看了才決定 |

譬如欲做 issue **#123**，先建立 `work/123-Login-Timeout/NOTES.md`。Debug ê 時，記落來為啥物會 timeout，佮團隊為啥物揀這个修法。PR merge 了，共以後閣會用著 ê 理由囥入去 `areas/login.md`，閣共工課筆記徙去 `archive/123-Login-Timeout/`。後一个 session 會當先讀 area 筆記，閣綴連結去查細節。

## 共專案設定起來

1. 共 [`kit/`](../kit/README.fs-TW.md) 內底 ê 檔案抄去新 ê 資料夾，比如 `<WORKSPACE>/<PROJECT>-Knowledge/`，愛囥佇所有程式碼 repo 外口。入去彼个資料夾行 `git init`。
2. 填專案名、repo 路徑、issue tracker、branch 佮語言偏好。檢查 `GOVERNANCE.md` ê 時，共 `verified` 填做彼工 ê 日期。
3. 共 skill 改做專案專用 ê 名，閣共 skill 資料夾 symlink 去 agent 揣會著 ê 所在。Kit 內底有 Claude ê 設定方式。
4. 共設定好 ê kit commit，用 `git tag reviewed HEAD` 標記頭一筆。
5. 佇逐个程式碼 workspace ê `README.md` 抑是 `CLAUDE.md` 加一逝路徑，予新 session 知影專案知識囥佇佗位。

佇新 ê 知識 repo 內底，用 Python 3 行檢查。

```sh
python3 -I skills/*knowledge-closeout/scripts/knowledge_check.py
```

檢查會列出過時 ê 文件、欠 metadata ê 文件、斷去 ê 連結，佮猶未 review ê commit。用 `git log reviewed..HEAD` 看這改有啥物變化，確定了才共 `reviewed` tag 徙去你檢查過 ê commit。

設定 ê 時先共專案紀錄囥佇本機。以後若需要 remote，就用私人 ê remote。筆記用連結指轉去資料 ê 來源，密碼佮 key 攏莫寫入去。知識 ê 改變由負責人 review，tracker ê 更新嘛由負責人貼。

## 閣較詳細 ê 說明

| 主題 | en-US | fs-TW |
| --- | --- | --- |
| 設計原則佮導入 | [Design guide](../Knowledge%20System.md) | [設計佮導入](../Knowledge%20System.fs-TW.md) |
| Kit ê 目錄佮約定 | [Starter kit](../kit/README.md) | [Starter kit](../kit/README.fs-TW.md) |
| Prompt ê 例佮逐禮拜 review | [User guide](../kit/USER-GUIDE.md) | [使用指南](../kit/USER-GUIDE.fs-TW.md) |

[Governance](../kit/GOVERNANCE.md) 有寫角色、證據佮啥物代誌愛負責人答應。[收尾清單](../kit/CLEANUP.md) 有寫按怎歸檔佮清理 workspace。
