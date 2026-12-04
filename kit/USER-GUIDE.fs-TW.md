# 使用指南 — <PROJECT> 知識系統

[en-US](USER-GUIDE.md) · **fs-TW**

這份指南講日常按怎用知識 repo。背後 ê 規則佇 [GOVERNANCE.md](GOVERNANCE.md)；目錄結構佇 [README.fs-TW.md](README.fs-TW.md)。

## 1. 這个系統是欲做啥物

程式碼會當看出系統做*啥物*。毋過伊看袂出*為啥物*欲按呢設計、試過啥物閣放棄、啥物歹去閣按怎修好，抑是猶有啥物賰咧。這个 repo 就是專門保存這寡，予你（抑是同事，抑是一个全新 ê Claude session）過幾若禮拜轉來，幾分鐘就會當接落去做，毋免閣重新調查一擺。

你真少需要家己動手改。三个 Claude skill 會寫大部分；你掌方向、做檢查。

## 2. 第一擺設定

1. 共 kit 抄去一个佇所有程式碼 repo **外口** ê 資料夾，比如 `<WORKSPACE>/<PROJECT>-Knowledge/`，閣行 `git init`。
2. 換掉佔位符：`grep -rn '<[A-Z_]*>' .` 會共in列出來。
3. 共三个 skill 連結去 Claude 揣會著 ê 所在，比如 `ln -s "$PWD/skills/knowledge-resume" <SKILL_LINK_DIR>/`。
4. 做第一个 commit，然後行 `git tag reviewed HEAD`。
5. 佇每一个程式碼工作區 ê `CLAUDE.md` 加一逝："Project knowledge lives in `<KNOWLEDGE_REPO>`; use the knowledge skills."

## 3. 日常使用

你照平常按呢佮 Claude 講話就好；情況拄好 ê 時，skill 會家己開始。下面 ê 講法是例，毋是固定 ê 指令。

### 開始抑是接落去做 → `knowledge-resume`

比如講：
- 「接落去做 login-timeout 彼件。」
- 「#123 這馬做到佗位矣？」
- 「重試策略，咱進前是按怎決定 ê？」

Claude 會讀 `WORK.md`、area 筆記、這个項目 ê `NOTES.md` 佮有連結 ê 決策，佇 <TRACKER> 佮 git 檢查每一个 PR／issue，然後予你一份**脈絡簡報**：目的、真正 ê 現狀、按怎運作、決策、限制、陷阱、下一步，閣有佗寡紀錄已經過時。每一逝攏有標 `[verified]` 抑是 `[from notes]`。

若是新 ê 工課，伊會建立 `work/<Key>/NOTES.md`，閣佇 `WORK.md` Active 加一逝。

**你 ê 部分：** 讀簡報；有毋著就改。

### 做工課 ê 時 → `knowledge-capture`

知識一出現，Claude 就共伊記落來：

| 發生這款代誌 ê 時 | 囥去佗位 |
|---|---|
| 一个以後可能有人會問「為啥物」ê 選擇 | `decisions/<date>-<slug>.md` |
| 一个原因揣足久才揣著 ê bug | `work/<Key>/NOTES.md` → Problems |
| 工具抑是環境 ê 陷阱 | `work/<Key>/NOTES.md` → Pitfalls |
| 以後欲做 ê 想法抑是後續 | `WORK.md` → Backlog |
| 交接：review 揣著 X、e2e 過矣、PR 開矣 | `work/<Key>/NOTES.md` → State |

你嘛會使直接講：「共這記起來」、「記咱為啥物揀 X」、「共這个加入 backlog」。

Claude 會家己 commit 每一擺 ê 改變（干焦伊家己 ê 檔案），閣用一句話共你講伊記了啥物、記佇佗位。

### PR merge 了後 → `knowledge-closeout`（Mode A）

講：「收尾 123-Login-Timeout」抑是「PR merge 矣，共收收咧」。

Claude 會：
1. 佇 <TRACKER> 確認所有 PR 攏 merge 矣（若 main 佮 release 攏愛入，兩爿攏查）。
2. 共久長有路用 ê 知識徙入去 `areas/<feature>.md`：地圖、決策、限制、解決過 ê 問題。
3. 共猶未做 ê 後續徙去 Backlog，閣替你起草 issue ê 內容；伊家己袂貼出去。
4. 列出這馬已經毋著 ê agent memory 抑是 skill，閣提出欲按怎改。
5. 共 `work/<Key>/` 歸檔，列出愛清 ê worktree、branch 佮 container（[CLEANUP.md](CLEANUP.md)）；刪任何物件進前攏會先問你。
6. 提議做一擺**恢復測試**：一个無任何脈絡 ê 新 agent，干焦靠紀錄試回答六个問題。這會用著額度，所以由你決定。

### 禮拜尾 → `knowledge-closeout`（Mode B）

講：「做這禮拜 ê 知識檢查。」

Claude 會行 `knowledge_check.py`（無 header、過時 ê 文件、斷去 ê 連結、猶開咧 ê PR 號碼、猶未檢查 ê commit），查 tracker，然後**提出**一份有標工課大細 ê 計畫。你揀這禮拜欲做啥；伊干焦做彼寡。

### 禮拜頭 → 你來檢查

Claude 會提醒你。然後：

```sh
git log --stat reviewed..HEAD     # 頂禮拜 session 記了啥物
git tag -f reviewed HEAD          # 你檢查了滿意了後
```

有毋著 ê 所在，用一般 ê commit 改。

## 4. 啥人會使做啥物

| Claude 會使直接做 | Claude 會先問你 | 絕對袂做 |
|---|---|---|
| 加佮改紀錄，閣 commit | 刪檔案（歸檔毋免問） | 寫秘密 |
| 照 tracker 改過時 ê 狀態 | 做恢復測試 | 共筆記抄入去產品 repo |
| 起草 issue 佮 PR ê 內容 | 每禮拜 ê 計畫 | 佇 <TRACKER> 開 issue 抑是留言 |
| | 改這个 repo 外口 ê memory 抑是 skill；刪 branch、worktree、container | Commit 別人 ê 檔案 |

## 5. 寫作規則（你家己寫 ê 時）

- 事實愛標 `[verified]`（佇程式碼、測試、git、tracker 看過）抑是 `[assumed]`。
- 用 PR／issue 號碼佮 function 名；毋通用行號抑是 commit hash。
- 寫角色（「負責人」、「reviewer」），毋通寫人名。
- 寫較短咧：一个問題 3–5 逝；長 ê 報告另外囥一个檔案，用連結。
- 毋通寫密碼、key 抑是 token；寫伊*按怎*設定（`from $APP_TEST_PASSWORD`）。
- 久長 ê 文件，開頭愛有 closeout skill 內底彼款 front matter。
- Commit：Conventional Commits，`type(scope): title`，用 <COMMIT_LANG>。

## 6. 一个普通 ê 禮拜

| 日 | 你講 | 會發生啥物 |
|---|---|---|
| 禮拜一 | 「開始做匯出功能，issue #200。」 | Resume 讀相關 ê area、予你簡報、建立 `work/200-Export/` |
| 禮拜二 | （咧 debug） | Capture 共根本原因記佇 Problems |
| 禮拜三 | 「為啥物毋改用 stream 傳檔案？」 | Capture 寫一份決策，包括予人放棄 ê 選項 |
| 禮拜四 | 「PR merge 矣，共收尾。」 | Closeout 更新 `areas/export.md`、歸檔、列出愛清 ê 物件 |
| 禮拜五 | 「這禮拜 ê 知識檢查。」 | 提出計畫；你揀兩項 |
| 後禮拜一 | — | Claude 提醒你；你檢查 `git log reviewed..HEAD`，閣徙 tag |

## 7. 常見問題

**筆記講一款，程式碼講另外一款？** 程式碼贏。Claude 會佇「Records out of date」報出來，閣共筆記改正。

**狀態囥佇佗位？** 佇 <TRACKER>。筆記干焦囥號碼。

**一逝 ê 小修正嘛愛用這个？** 毋免。干焦記以後 ê 人若無記就愛閣重新揣 ê 物件。

**Skill 無閣家己啟動矣。** 可能是 repo 徙位抑是改名。用 `--skill-links <SKILL_LINK_DIR>` 行檢查 script；伊會報 `BROKEN`，閣講佗一个連結愛修。

**這个 repo 會使有 remote 無？** 愛等負責人決定，閣干焦會使是私人 ê。了後，Claude 會共每一个知識 commit push 起去做備份。
