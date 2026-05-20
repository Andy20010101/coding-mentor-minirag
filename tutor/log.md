# Log（训练记录）

> 目标：用最小压力推进可见进步（15–45 分钟/次），每次都能“可跑 + 可验收”。
> 规则：
> 1) 默认只追加 1 段「Log Chip（≤7 行）」——轻量、不断档。
> 2) 遇到报错/返工，额外追加「ERR Block」——只写关键：现象/根因/修复/证据/预防。

---

## 使用说明（超短）
- 每次 session 结束：复制粘贴 1 段 Log Chip 到最下方。
- 如果 session 中出现错误：在同一个 session 下方追加 1～N 个 ERR Block。
- 所有命令/输出只贴“关键行”，别贴整屏。

---

## Log Chip Template（≤7 行，必填）
- 日期：
- 时长：
- Phase（INTAKE/QUEST/COACH/REVIEW/REFLECT）：
- Quest：
- Checks（怎么证明做对了）：
- 结果（EVID：命令 + 关键输出）：
- 下一步（只写 1 个）：

---

## ERR Block Template（可选：出错才写）
### ERR-<序号>：<一句话标题>
- Symptom（现象/关键报错行）：
- Root Cause（根因一句话）：
- Fix（修复步骤 1-3 条）：
- Verification（验证命令 + 关键输出）：
- Prevention（下次如何避免/提前检查）：

---

## Sessions（从这里开始追加）

### Session 2026-02-28 — Mini-RAG（TF-IDF）+ Snippet — 30m
- 日期：2026-02-28
- 时长：30 分钟
- Phase（INTAKE/QUEST/COACH/REVIEW/REFLECT）：INTAKE
- Quest：今天产出一个可跑小功能（含验收），主题偏 Python/AI 实践
- Checks：明确测试框架 + 明确产物目录 + 产物可运行
- 结果（EVID：命令 + 关键输出）：python3 -V -> Python 3.12.3；选择 pytest；目录 /mnt/e/code/coding mentor proj
- 下一步（只写 1 个）：QUEST：搭建 tutor_minirag（CLI + 测试 + 样例语料）

- 日期：2026-02-28
- 时长：30 分钟
- Phase（INTAKE/QUEST/COACH/REVIEW/REFLECT）：QUEST
- Quest：实现 Mini-RAG：读 .txt → TF-IDF → cosine → TopK 输出（minirag.py + sample_corpus + test_minirag.py）
- Checks：pytest -q 全绿；两条 query Top1 命中预期文件
- 结果（EVID：命令 + 关键输出）：文件结构落地：tutor_minirag/{minirag.py,test_minirag.py,sample_corpus/*.txt}
- 下一步（只写 1 个）：COACH：安装 pytest 并跑验收

- 日期：2026-02-28
- 时长：30 分钟
- Phase（INTAKE/QUEST/COACH/REVIEW/REFLECT）：COACH
- Quest：安装 pytest 并运行验收
- Checks：pytest 可安装；python3 -m pytest -q 可运行
- 结果（EVID：命令 + 关键输出）：ERR: python3 -m pip install -U pytest -> externally-managed-environment（PEP 668）
- 下一步（只写 1 个）：尝试 venv 绕开 system pip 限制

### ERR-1：PEP 668 阻止 system pip
- Symptom（现象/关键报错行）：error: externally-managed-environment
- Root Cause（根因一句话）：Debian/Ubuntu 将系统 Python 标记为 externally managed，禁止全局 pip 安装
- Fix（修复步骤 1-3 条）：优先 venv；若 venv 不可用则用 apt 安装发行版 pytest
- Verification（验证命令 + 关键输出）：python3 -m pytest -q -> passed（后续完成）
- Prevention（下次如何避免/提前检查）：遇到该报错别硬上 --break-system-packages；先走 venv/apt

- 日期：2026-02-28
- 时长：30 分钟
- Phase（INTAKE/QUEST/COACH/REVIEW/REFLECT）：COACH
- Quest：创建 venv 并在 venv 内安装 pytest
- Checks：python3 -m venv .venv 成功；可 source 激活；可 pip install pytest
- 结果（EVID：命令 + 关键输出）：ERR: python3 -m venv .venv -> ensurepip is not available（提示 apt install python3.12-venv）；随后 .venv/bin/activate 不存在
- 下一步（只写 1 个）：改用 apt 安装 pytest（或补齐 venv 组件后重建）

### ERR-2：venv 创建失败（ensurepip 不可用）
- Symptom（现象/关键报错行）：The virtual environment was not created successfully because ensurepip is not available
- Root Cause（根因一句话）：系统缺 python3.12-venv（以及相关组件），导致 venv 无法生成 pip
- Fix（修复步骤 1-3 条）：sudo apt install python3.12-venv（或 python3-venv/python3-full）；或直接 sudo apt install python3-pytest
- Verification（验证命令 + 关键输出）：python3 -m venv .venv 成功 / 或 python3 -m pytest -q 可用（后续完成）
- Prevention（下次如何避免/提前检查）：首次在新机做 Python 项目先装 python3-venv + python3-full（或准备 apt 包方案）

- 日期：2026-02-28
- 时长：30 分钟
- Phase（INTAKE/QUEST/COACH/REVIEW/REFLECT）：COACH
- Quest：使用发行版方案装 pytest 并跑通验收闭环
- Checks：python3 -m pytest -q 全绿；两条 query Top1 命中
- 结果（EVID：命令 + 关键输出）：sudo apt install python3-pytest；pytest -> 3 passed；query "list comprehension" Top1 python.txt；query "calf pain walking" Top1 rehab.txt
- 下一步（只写 1 个）：QUEST：新增 --show-snippet（Top1 证据行）+ 新测试

- 日期：2026-02-28
- 时长：30 分钟
- Phase（INTAKE/QUEST/COACH/REVIEW/REFLECT）：QUEST
- Quest：实现 find_snippet()；CLI 增加 --show-snippet；pytest 增加 snippet 用例
- Checks：pytest 全绿；CLI 输出包含 `> ...` 证据行
- 结果（EVID：命令 + 关键输出）：首次运行 pytest 导入阶段失败（IndentationError，见 ERR-3）
- 下一步（只写 1 个）：COACH：修复缩进导致的 IndentationError

### ERR-3：IndentationError 导致 pytest collection 失败
- Symptom（现象/关键报错行）：IndentationError: expected an indented block after 'if'
- Root Cause（根因一句话）：main() 内 if 分支下方代码块缩进不正确，pytest import 时直接报错
- Fix（修复步骤 1-3 条）：把 for-loop 内 if 子块按 4 空格统一缩进；避免 tab/空格混用
- Verification（验证命令 + 关键输出）：python3 -m pytest -q -> 通过（后续 5 passed）
- Prevention（下次如何避免/提前检查）：改完先跑 `python3 -m py_compile minirag.py` 再跑 pytest

- 日期：2026-02-28
- 时长：30 分钟
- Phase（INTAKE/QUEST/COACH/REVIEW/REFLECT）：REVIEW
- Quest：Mini-RAG + --show-snippet + pytest 最终验收
- Checks：python3 -m pytest -q 全绿（5 passed）；snippet 输出正确
- 结果（EVID：命令 + 关键输出）：pytest -> 5 passed；CLI:
  1. python.txt 0.3150
     > Python list comprehension is a concise way to create lists.
- 下一步（只写 1 个）：REFLECT：沉淀环境策略 + 下一关选项（A 高亮 / B 缓存 / C JSON）

- 日期：2026-02-28
- 时长：30 分钟
- Phase（INTAKE/QUEST/COACH/REVIEW/REFLECT）：REFLECT
- Quest：复盘今天的交付与卡点，沉淀可复用流程
- Checks：能用 3-5 句话说清：做了什么/怎么验收/踩了什么坑/下次怎么避免
- 结果（EVID：命令 + 关键输出）：交付闭环=CLI+pytest；环境策略=PEP668→优先 venv/apt；预防=py_compile + pytest
- 下一步（只写 1 个）：C：增加 --json 输出（更利于被其他脚本/agent 调用）

日期：2026-02-28

时长：30 分钟

Phase：REFLECT

Quest：学会从输出反推函数返回值形状

Checks：能说清 search 返回的是 list 还是 dict，并能用 return 行验证

结果：纠正：search 返回 List[Tuple[str,float]]（文件名+分数），不是 dict

下一步：贴出 search() 的 return ... 行来确认数据结构

- 日期：2026-02-28
- 时长：30 分钟
- Phase：REFLECT
- Quest：理解 search() 中 scored 的构造方式（列表推导式）
- Checks：能解释 scored 的元素结构；能指出 qv 的来源
- 结果：确认 scored = [(doc_id, cosine_sim(qv, dv)) ...]；qv 来自 vectorize_query(query, idf)
- 下一步：解释为什么只保留 t in idf 的 query token

- 日期：2026-02-28
- 时长：30 分钟
- Phase：REFLECT
- Quest：弄清“只保留语料出现过的词”的代码落点
- Checks：能指出 vectorize_query 中决定性 if 行；能解释“不是 idf=None 而是 key 不存在”
- 结果：定位到 if t in idf；澄清 OOV 词被忽略是因为 idf dict 无该 key（无该维度）
- 下一步：理解 doc_vecs 的数据结构（doc_id -> 稀疏向量）

- 日期：2026-02-28
- 时长：30 分钟
- Phase：REFLECT
- Quest：读懂 build_tfidf 中 vec[t] 的含义（TF-IDF 权重）
- Checks：能解释 for t,c in tf.items() 的两行代码在做什么
- 结果：理解 vec 是 {term: weight}；weight=(1+log(tf))*idf；idf.get(...,0) 是防御写法
- 下一步：理解 cosine_sim 为什么要除以 na*nb（归一化）

- 日期：2026-02-28
- 时长：30 分钟
- Phase：REFLECT
- Quest：理解 cosine similarity 的直觉（角度相关）
- Checks：能说明 dot 表示重合程度；能解释 dot/(na*nb) 为何消除长度影响
- 结果：明确 cosine_sim 是“看方向不看长度”，避免长文档天然分更高
- 下一步：读懂 --show-snippet 的触发条件与 find_snippet 返回值

- 日期：2026-02-28
- 时长：30 分钟
- Phase：REFLECT
- Quest：梳理 snippet 输出逻辑（只给 Top1 证据）
- Checks：能说出打印条件；能判断 find_snippet 返回是一行还是多行
- 结果：条件为 args.show_snippet & rank==1；find_snippet 返回单行字符串（找不到返回空串）
- 下一步：从测试角度总结“5 passed”在锁定什么行为

- 日期：2026-02-28
- 时长：30 分钟
- Phase：REFLECT
- Quest：读懂测试在锁定的需求（不是验证数学而是防回退）
- Checks：能说出测试覆盖的两类行为
- 结果：归纳为 Top1 命中正确 + snippet/边界行为不回退
- 下一步：总结环境策略并决定下一关方向（Linux/WSL 环境）

- 日期：2026-02-28
- 时长：30 分钟
- Phase：REFLECT
- Quest：沉淀 Debian/Ubuntu（WSL）下 Python 装包策略
- Checks：看到 externally-managed-environment 时能选对路径
- 结果：确定策略：优先 venv；venv 不可用就 apt；避免 --break-system-packages
- 下一步：确定下一关参数：doctor.sh（WSL Ubuntu / 安装 A+C / 都要）

- 日期：2026-02-28
- 时长：30 分钟
- Phase：REFLECT
- Quest：收集下一关（doctor.sh）所需环境参数
- Checks：明确环境类型、需要安装的包、修复范围
- 结果：已确认：WSL Ubuntu；安装 A(venv) + C(pytest)；范围=都要（系统级+项目级）
- 下一步：明天实现 doctor.sh（Linux/apt/venv 环境自检与自动修复）