# 迁移最早的笔记仓库 ~/repos/notes 的总计划

Status: In progress — 下一步：在新 session 中做批次 7（Python 语言 b：cookbook）；每批一个 session。批次 5 的 29 张卡、批次 6 的 28 张卡未推送（Anki 未运行）

`~/repos/notes` 是最早的笔记仓库（856 个提交，最后提交 2026-09-23，曾发布为 GitHub Pages）。本文件是这次迁移的汇总文件；各批次需要单独任务文件时，在其 Status 写明由本文件统筹。

## 源仓库盘点（2026-12-12）

| 目录 | 内容 | 处理 |
|---|---|---|
| `org/` | 80 个 `.org` + 2 个 `.el` + 1 个 `.cc`，约 30,300 行；按主题分子目录 | 迁移主体 |
| `docs/` | `org/` 导出的 HTML/CSS/字体（86 个文件），以及 `docs/resources/` 228 张图片 | HTML 不迁；图片只迁被保留内容引用的 |
| `notebooks/` | `dataviz`、`machine_learning`、`quant_learning` 三个 notebook，`Trading/` 下 Udacity AI for Trading 的 zipline / 因子练习 | 不迁（用户决定） |
| `codes/` | `msgqueue`、`zeromq`、`perf_monitor`、`newsscraper` 小示例 | 不迁（用户决定） |
| `ankidecks/` | `statistics.org`、`examples.org` 两个小卡组 | 随统计批次对照 `ankinotes/statistics.org` 合并或丢弃 |
| `org/sitemap.org`、`org/index.org` | 旧站点导航 | 不迁 |

与上一轮 `roamnotes/` 迁移的不同：

- 源不是 org-roam：没有 `:ID:`，笔记间用 `[[file:...]]` 互链（179 处），图片链接指向 `../docs/resources/...` 或 `../resources/...`（约 20 个文件引用）。迁入后全部用新 UUID 和 ID 链接，没有需要保留的旧 ID。
- 以整本书 / 整门课的大文件为主（`python/basic.org` 2,621 行、`os/os.org` 1,965 行即 CS:APP、`cs/designPattern.org` 1,793 行、`python/cookbook.org` 1,951 行、`data/data_analysis.org` 1,471 行），API 和语法摘抄比例高。按「入库原则」大幅删减，预计保留量远小于源行数；一个大文件通常拆成若干篇主题笔记，或并入现有笔记。
- 与 `roamnotes-v2/` 已有大类重叠很多（Python、C++、Linux、Network、Trading、Algorithms、SystemDesign、Statistics、DataScience、Elisp、Personal）。多数工作是 *并入或补充现有笔记*，先读目标笔记，再只补新的模型、判断依据和卡点，不建平行重复笔记。
- 语言混杂：中文与英文笔记各半；迁入后统一用英语（用户决定）。

## 批次划分

每批约 1,000–3,500 源行，一批一次提交；每批流程同 `note-migration` skill：写归属与合并方案 → 写入 / 并入笔记、迁图片、接索引 → 用 `anki-cards` 为本批制卡 → `check_notes.py`、TOC、PlantUML 验证 → `org-roam-db-sync`。源仓库原样保留，不删除。

- [x] 0. 准备
  - [x] 用户回答「待决定」（2026-12-12，见「决定」）
  - [x] 扩展 `note-migration` skill 覆盖本源（无 ID、file 链接、`docs/resources` 图片、HTML 不迁）；改 skill 用 `cc-agent-instructions`
  - [x] 新领域档位不在此问：迁到该领域的批次开始时再问用户，答后写入 `.agents/learning-goals.md`
  - [x] 写盘点脚本：列每个源文件的一级 / 二级标题、图片引用、与 v2 现有笔记的标题重叠，作为每批归属方案的底稿。放在 `.agents/skills/note-migration/scripts/inventory.py`，不放 scratchpad（每批新 session，scratchpad 会被清）
- [x] 1. C++（约 1,370 行）：`cpp/cpp.org`、`cpp/cppconcurrency.org` → `C++/`（`cpp/examples/atm.cc` 不迁）
- [x] 2. 操作系统 / CS:APP（约 2,000 行）：`os/os.org`（CS:APP）、`os/apue.org`、`os/linux_programming.org` → `Linux/`；表示、优化、链接等语言 / 体系结构内容按主题分到 `C++/` 或新归属
- [x] 3. Linux 使用与性能（约 1,360 行）：`os/linux.org`、`os/shell_scripting.org`、`geekbang/Linux性能优化.org` → `Linux/`（`deployment/docker.org`、`git/git.org` 跳过）
- [x] 4. 网络（约 1,330 行）：`os/network.org`、`os/linux.org` 的 Network / DNS 一节（批次 3 留下）、`geekbang/网络协议.org`、`web/webserver.org`、`web/oauth.org` → `Network/`（OAuth 可能归 `Tools/` 或 `SystemDesign/`）
- [x] 5. 算法（约 1,470 行）：`cs/algorithms.org`、`geekbang/数据结构算法拾遗.org`、`cs/crypto.org` → `Algorithms/`
- [x] 6. Python 语言 a（约 3,170 行）：`python/basic.org`、`python/fluent.org` → `Python/`
- [ ] 7. Python 语言 b（约 1,950 行）：`python/cookbook.org` → `Python/`（预计大部分是可查询的配方，删减最多）
- [ ] 8. Python 生态（约 1,510 行）：`python/asyncio.org`、`python/high_performance_python.org`、`python/pytest.org` → `Python/`（`gui/pyqt.org`、`web/flask.org`、`data/web_scraping.org` 跳过）
- [ ] 9. 设计模式（约 1,790 行）：`cs/designPattern.org` → `Programming/`
- [ ] 10. 数据库（约 2,110 行）：`db/database.org`、`db/hpmysql.org`、`db/mongo.org`、`db/elasticsearch.org` → `SystemDesign/`
- [ ] 11. 架构与 DDIA（约 450 行）：`architecture/*`（Kafka、Redis in Action）、`Books/ddia.org` → `SystemDesign/`
- [ ] 12. 数学 a：概率统计（约 1,450 行）：`math/probability.org`、`math/statistics.org`、`math/distributions.org`、`MOOC/intro_to_statistics.org`、`MOOC/math_recaps/statistics.org`、`ankidecks/` → `Statistics/`（`ankidecks/` 两个小卡组对照 `ankinotes/statistics.org` 合并或丢弃）
- [ ] 13. 数学 b（约 1,700 行）：`math/calculus.org` → 新大类 `Calculus/`；`math/discreteMath.org` → 新大类 `Math/`；`math/linear_algebra.org` → `LinearAlgebra/`；`math/basic.org`、`math/程序员的数学.org` 按内容分到 `Math/` 或上述大类。新大类各建同名一级索引（目录名未在 Doom 配置或脚本中硬编码，无需同步配置）
- [ ] 14. 量化课程（约 2,000 行）：`MOOC/ai_for_trading*`（16 个文件）→ `Trading/`
- [ ] 15. 金融与交易（约 1,220 行）：`finance/*`（`finance.org`、`algotrading.org`、`商品期货.org`、`策略.org`、`turtle.org`、`microeconomics.org` 等）→ `Trading/`
- [ ] 16. 机器学习（约 130 行）：`data/machine_learning.org` → `MachineLearning/`（`data/data_analysis.org` numpy / pandas 跳过）
- [ ] 17. Emacs（约 1,240 行）：`emacs/emacs.org`、`emacs/org-mode.org`、`emacs/elisp.org` → `Elisp/` / `Tools/`
- [ ] 18. 读书笔记（约 140 行）：`Books/happier.org`、`how_to_read_a_book.org`、`parenting.org`、`rework.org` → `Personal/` 读书索引
- [ ] 19. 收尾：汇总各批不迁的内容与原因、旧路径到新节点的对应表；全库 `check_notes.py`；README 是否需要更新；由用户决定源仓库的归档

批次顺序按 `.agents/learning-goals.md` 里「能判断」目标多的领域优先（C++、Linux、网络、算法），用户可调整。

## 决定（2026-12-12，用户）

1. 迁入的新笔记统一用英语。并入现有笔记时，按原笔记的语言写（2026-12-12 批次 4 中用户更正，原先写的是「并入中文笔记也用英语」）；卡片语言跟随来源笔记。
2. 新领域（数据库、设计模式、微积分、离散数学、Emacs / Org、经济学与期货等）的档位不提前定，迁到该领域时再问。
3. 数据库 → `SystemDesign/`；设计模式 → `Programming/`；微积分 → 新大类 `Calculus/`；离散数学 → 新大类 `Math/`。
4. 直接跳过：`data/data_analysis.org`（numpy / pandas）、`data/web_scraping.org`、`gui/pyqt.org`、`web/flask.org`、`deployment/docker.org`、`git/git.org`。收尾时在不迁清单里登记。
5. `notebooks/`、`codes/` 全部不迁（含 `cpp/examples/atm.cc`、两个 `.el` 小游戏）。
6. 源内容按书籍 / 课程资料处理（过准入测试才留），不当作须保全信息的用户草稿；明显是用户自己的判断或经历的段落归 `My Take :mine:`，拿不准的记入本文件问用户。
7. 批次 1–3 按旧规则并入中文笔记的英文段落改成中文（用户 2026-12-12 同意，已完成，见进度记录）。

节奏（2026-12-12 用户决定，覆盖上一轮「连续做完各批」的约定）：*每一批（含批次 0）在一个新 session 中完成*。新 session 从本文件开始，做下一个未勾选的批次：做完笔记、索引、卡片、验证、`org-roam-db-sync` 和本地提交后，勾选该批、更新 Status 和进度记录，然后停下，不接着做下一批。途中的小取舍记入本文件；进入新领域时先问档位。

## 进度记录

- 2026-12-12：盘点源仓库，写出本计划。尚未改动任何笔记。
- 2026-12-12：用户回答待决定各项，计划按决定调整（跳过项从各批移除，批次 13 拆到 `Calculus/`、`Math/`）。
- 2026-12-12：用户要求每批开新 session；本 session 只做计划，批次 0 起在新 session 进行。
- 2026-12-12：批次 0 完成。`note-migration` skill 增加「来源：~/repos/notes」一节（无 ID、file 链接改 ID 链接或纯文本、`org/resources` → `docs/resources` 图片解析、丢弃导出头部、`#+BEGIN_VERSE` 改普通段落、统一英语、新领域开批时问档位）；新增盘点脚本 `scripts/inventory.py`（用法：`python3 .agents/skills/note-migration/scripts/inventory.py cpp/cpp.org cpp/cppconcurrency.org`）。全库 81 个源文件试跑通过，未发现缺失图片。重叠匹配是启发式：中文标题按二字词比对中文别名，会有「函数」「类型」这类泛词误报，归属仍需读目标笔记判断。
- 2026-12-12：补漏：`cc-note-writing` 的 description 原写「Not for legacy migration」，迁移批次可能不加载它。改为迁移写笔记时由 note-migration 调用；note-migration 本源一节写明每篇目标笔记加载 cc-note-writing（落点、模板、准入测试、核对 + `:VERIFIED_WITH:`），源内容按书籍 / 课程资料而非用户草稿处理，用户自己的判断归 `My Take :mine:`。
- 2026-12-12：批次 1（C++）完成。两份源文件（C++ Primer / Effective Modern C++ / C++ Concurrency in Action 摘抄）的绝大部分已被 2026-10-26 迁入的 `C++/` 笔记覆盖，未建新笔记；只把通过准入测试的差量并入 12 篇现有笔记，均在 GCC 16.2.1 上核对：C++17 求值顺序、`c_str()` 失效、构造函数 function-try-block、`endl` / `sync_with_stdio`（Language Basics）；聚合类定义的版本变化（Classes）；多重 / 虚继承布局与指针调整、`typeid` 静态 / 动态类型、位域布局（Polymorphism）；哈希容器 rehash / `reserve`、容器适配器与最小堆（Containers）；`list::sort`（Algorithms）；`shared_ptr<T[]>` 版本漂移（Smart Pointers）；`nothrow new`（Dynamic Memory）；`copy_exception` → `make_exception_ptr`（Threads）；CAS 失败序的推导（Atomics）；超时与时钟（Condition Variables）；`extern "C"` 与名字改编（Compilation and Linking）；`assert` 与 `NDEBUG`（Debugging Tools）。源中的过时说法（`shared_ptr` 数组需自定义删除器、`copy_exception`、聚合类不能有默认成员初始值和基类、CAS 失败序「同成功序」、vbptr 布局）按新标准改写。其余内容（类型推导、移动语义、模板、lambda、锁、future、原子操作等）已有更完整的笔记，删去；`std::random`、流迭代器、`find_first_of` 等可查询 API 不记。源中无用户自己的判断或经历，没有 `My Take`。`ankinotes/cpp.org` 新增 14 张卡；Anki 未运行，尚未推送。
- 2026-12-12：批次 2（CS:APP / APUE / Linux Programming）完成。源文件以 API 原型、指令表和硬件细节为主，按准入测试大量删减。新建 4 篇：`C++/cpp_integer_floating_point_arithmetic`（补码、溢出 UB、有无符号混用、除法与移位、IEEE 754、非规格化数变慢）接入 C++ Language Core；`C++/x86_64_assembly_reading`（取汇编、AT&T / Intel、System V 调用约定、编译器惯用法）接入 C++ Toolchain；`Linux/instruction_level_parallelism`（延迟 / 吞吐界、多累加器、优化障碍、条件传送）接入 Computer Hardware；`Linux/linux_signals`（不排队、handler 安全、EINTR、sigsuspend、进程组与 Ctrl-C，吸收 `linux_programming.org`）接入 Linux Processes。并入：`cpp_compilation_linking`（目标文件节、GCC 10 `-fno-common`、PIC / GOT / PLT、lazy binding、符号插入与 `LD_PRELOAD`；加 TOC）、`cpu_cache_hierarchy`（组相联、三类未命中、2 的幂步长冲突实测、写分配）、`cpp_condition_variables`（信号量对比与有界缓冲区）、`cpp_mutexes_locks_deadlock`（`shared_mutex` 写者饥饿实测）。均在 Intel Core Ultra 7 155H、GCC 16.2.1、glibc 2.44 上核对；发现 C++26 饱和运算在 libstdc++ 16 中名为 `std::saturating_add`（`add_sat` 不存在），已写入笔记。删去：整数 / 浮点公式推导、指令与寻址表、DRAM / 磁盘 / SSD / 总线、gprof、Unix I/O 与 socket API（文件描述符、I/O 多路复用已有笔记）、pthread API、`setjmp` / `longjmp`、生产者-消费者 / 读者-写者完整程序；`apue.org` 的预读已由 Page Cache 笔记覆盖。未迁图片（保留内容不需要）。源中无用户自己的判断，没有 `My Take`。新增 25 张卡（`ankinotes/cpp.org` 15、`ankinotes/linux.org` 10，英语）；Anki 未运行，尚未推送。
- 2026-12-12：批次 3 方案。`geekbang/Linux性能优化.org` 与 `os/linux.org` 的 Profiler、进程状态、信号、`/proc`、文件类型、硬链接、目录结构、cron、用户三个文件、启动流程均已被 2026-10-26 / 27 迁入的 `Linux/` 笔记完整覆盖，不迁。新建 2 篇：`Linux/systemd_units_services`（接入 System Administration and Shell，变为 8 个子节点）、`Linux/linux_logging_journald_syslog`（接入 Observability and Troubleshooting，变为 8 个）。并入：`shell_scripting_pitfalls`（读行与管道子 shell、`[ ]` 中的 `<` `>`、花括号展开与通配、`which` 与 `command -v`、`$[ ]`）、`linux_users_groups`（`useradd` 不建主目录、sudo 的环境重置与重定向）、`linux_boot_process`（改 GRUB 配置的正确位置）。`os/linux.org` 的 Network / DNS 一节（`resolv.conf`、`nsswitch.conf`、`dig +trace`，及图片 `os/DNSRecordType.png`、`os/DNSProcessing.png`）留给批次 4 与 `geekbang/网络协议.org` 的 DNS 内容一起处理。LDAP、命令选项表、Shell 基本语法、bc 用法删去（可查询）。
- 2026-12-12：批次 3 完成。新建 `Linux/systemd_units_services`（依赖与顺序分离、enable 与 start、文件分层与 drop-in、依赖选项对比、`Type=` 对比、stop / disable / mask；在 systemd 262 上用临时用户 unit 实测 `Requires=` 不带 `After=` 时并行启动、依赖失败仍启动，`Type=simple` 对不存在的程序也报成功而 `Type=exec` 报错）和 `Linux/linux_logging_journald_syslog`（日志管道 PlantUML 图、facility / severity、journald 与 rsyslog 对比、持久化、容量与限速、logrotate 与打开的 fd；发现 systemd 262 的 `Storage=` 编译默认已是 persistent，旧资料写 auto）。并入：`shell_scripting_pitfalls` 新增 Reading Lines and Comparing Values 一节（bash 5.3.20 实测）、`linux_users_groups` 新增 Account and sudo Pitfalls 一节、`linux_boot_process` 增一条 GRUB 配置。均用英语。源中无用户自己的判断，没有 `My Take`；未迁图片（syslog 表格图过准入测试后不需要）。`ankinotes/linux.org` 新增 10 张卡（英语）；Anki 未运行，尚未推送。
- 2026-12-12：批次 4（网络）完成。档位：HTTP 能判断、OAuth 知道，放 `Network/`（已写入 learning-goals）。新建 4 篇英语笔记：`Network/ip_addressing_forwarding_icmp`（CIDR 与广播地址、常见地址段、最长前缀匹配、头部字段、ICMP 与 traceroute 读法、分片为何被避免、IPv6 差异与过渡、距离向量 vs 链路状态与 BGP）接入 Fundamentals；`Network/dns_resolution`（递归 / 迭代、Linux 的 nsswitch → systemd-resolved 路径、记录类型、传输、TTL / ndots / dig 与 getent 不一致 / 端口 53 被劫持等坑；PlantUML 图）、`Network/http_semantics_caching_versions`（安全与幂等、易混状态码、重定向与 PRG（curl 8.24.0 实测 301/302/303 改 GET、307/308 保留 POST）、Cache-Control 与再验证、Cookie 属性、HTTP/1.1 / 2 / 3 对比、server push 已废弃）、`Network/oauth2_authorization`（角色、授权码 + PKCE 流程图、token 种类、OAuth 与 OIDC、坑）接入新建的中间索引 `Network/application_protocols`（Application Protocols），并把 TLS 笔记从 Fundamentals 移到这里（ID 不变）。并入（按原笔记语言用中文）：`network_layers_data_units` 新增「各层的检错」（CRC vs 校验和、汉明距离）、`nat_dhcp_home_networks` 加 PXE 一条、`linux_routing_policy_routing` 能力地图加 =UP= / =LOWER_UP= 一行；英语笔记 `Tools/keycloak` 加一句指向 OAuth 笔记。核对：Python 3.14 ~ipaddress~（IPv6 压缩、广播地址）、本机 sysctl 与上游默认一致（~ipfrag_time~ 30、~icmp_ratelimit~ 1000、~ip_default_ttl~ 64、~bc_forwarding~ 0；~default_qdisc~ 本机 fq_codel 来自 systemd 的 50-default.conf）、systemd-resolved 262 与 dig 9.20.31。删去：物理层（时延公式、调制、Nyquist / Shannon）、奇偶校验与 CRC / Hamming 计算步骤、停等与滑动窗口（TCP 笔记已有）、ALOHA / CSMA / MACA / 令牌环、交换机内部与 STP（档位「不需要」）、TCP 握手图（已有）、知名端口表、`ip` / `ifconfig` 配置命令、qdisc 细节、URL 结构、urllib、Heroku、负载均衡（SystemDesign 已有）、HTTPS 概述（TLS 笔记已有）、`os/linux.org` DNS 一节中的 BIND、nsswitch 无配置时的默认值。未迁图片（改用 PlantUML 或文字）。源中无用户自己的判断，没有 `My Take`。`ankinotes/network.org` 新增 21 张卡（20 张英语、1 张中文），已推送到 Anki。
- 2026-12-12：按决定 7 改写。C++ 笔记原本就是英语，不动；四篇中文 Linux 笔记中的英文段落改为中文：`cpu_cache_hierarchy`（缓存的组织与冲突未命中）、`linux_boot_process`（GRUB 一条）、`linux_users_groups`（账户与 sudo 的坑）、`shell_scripting_pitfalls`（读行与比较）；`ankinotes/linux.org` 中来源为这几篇的 5 张卡改为中文（均未推送过）。
- 2026-12-12：用户同意后推送 `ankinotes/cpp.org`、`ankinotes/linux.org`（批次 1–3 的 49 张新卡，连带两个牌组旧卡的 Source 字段），无失败项。
- 2026-12-12：批次 5（算法）完成。档位：面试刷题为主（常见模板能写，复杂度与选型能判断，冷门结构知道或不写），已写入 learning-goals。用户选定：图算法写 3 篇完整笔记；二分、复杂度分析、平衡树、排序补充都写。新建 6 篇英语笔记：`Algorithms/binary_search`（半开区间不变式、对答案二分、旋转数组、bisect 推导表；接入 Sorting and Searching）、`Algorithms/asymptotic_complexity_analysis`（O / Ω / Θ、主定理、比较排序下界、摊还、本机实测 C++ 约 4e8、CPython 约 3e7 次简单循环 / 秒得出的规模–复杂度表；接入新建的中间索引 `Algorithms/algorithm_analysis`，单子节点，预期扩展）、`Algorithms/balanced_search_trees`（BST 删除模板、AVL / 红黑 / B 树 / 跳表对比、sortedcontainers 2.4.0；接入 Data Structures）、`Algorithms/graph_traversal_topological_sort`（BFS / DFS、Kahn、三色判环、欧拉路径与 Hierholzer）、`Algorithms/shortest_path_algorithms`（Dijkstra 惰性删除、Bellman–Ford 与 k 条边限制、Floyd、0-1 BFS；负权反例实测）、`Algorithms/minimum_spanning_trees_union_find`（并查集、Kruskal、Prim、切分性质），后三篇与从 Sorting and Searching 移来的 A* Search（ID 不变，正文加一句指向最短路笔记）接入新建的中间索引 `Algorithms/graph_algorithms`。并入（中文）：`sorting_algorithms` 新增「逆序对」一节、自底向上归并一段、原地三路划分快排与归并统计逆序对模板。所有代码在 Python 3.14.10 上运行通过。删去：算法性质定义、Big-O 见证人推导细节、过时的「每次运算耗时」表与「计算时间」表、各简单排序伪代码、希尔排序增量细节、ADT API 列表、树的存储结构（父亲 / 孩子 / 孩子兄弟表示法）、二叉树性质推导、线索二叉树（Morris 已有）、树与二叉树互转、赫夫曼树（贪心笔记已列为例题）、十字链表与邻接多重表、哈密顿路径细节、停机问题、`cs/crypto.org` 全部（TLS 已有笔记，古典密码与对称加密定义可查询）。Java HashMap 树化阈值因本机只有 JRE 无法核对，未写。未迁图片。源中无用户自己的判断，没有 `My Take`。`ankinotes/algorithms.org` 新增 29 张卡（26 英语、3 中文）；Anki 未运行，尚未推送。
- 2026-12-12：批次 6（Python 语言 a）完成。Python 已在 learning-goals 中（只记了性能剖析），按语言模板默认档位「能判断」处理，未另问。`python/basic.org` 是 Python 2 时代的入门书摘抄（列表 / 字典 / 字符串方法、旧式类、`print` 语句、distutils、urllib2、pdb 命令表等），绝大部分可查询或已过时；`python/fluent.org` 是 Fluent Python 第一版摘抄。新建 6 篇英语笔记（CPython 3.14.10 核对）：`Python/python_names_scopes_closures`（名字绑定、call by sharing、编译期决定作用域、cell 与 `__closure__`、迟绑定、类体不是外层作用域、`except as` 变量被删除）、`Python/python_data_model_special_methods`（特殊方法按类型查找、`NotImplemented` 与反射运算符、`+=` 回退、`__getitem__` 迭代回退与 `Iterable` 检查不符、`__eq__` 使 `__hash__` 为 None、与 C++ 对比）、`Python/python_iterators_generators`（一次性迭代器、send / throw / close、`yield from`、PEP 479、for-else；生成器状态 PlantUML 图；版本漂移表）、`Python/python_context_managers`（`with` 展开、`@contextmanager` 在 yield 处重抛、无 finally 时清理被跳过、`__enter__` 失败不调 `__exit__`、ExitStack；源中「@contextmanager 默认吞掉异常」的说法已纠正）、`Python/python_attribute_lookup_descriptors`（数据 / 非数据描述符查找顺序 PlantUML 图、绑定方法、`__getattr__` 掩盖 property 中的 bug、名字改编、类属性共享）、`Python/python_threads_processes_gil`（GIL、实测 GIL 版与 3.14t 自由线程版的 CPU 并行对比、hashlib 释放 GIL、`map` 与 `as_completed` 对比、3.14 Linux 默认启动方式改为 forkserver 实测）。索引：Language Features 下新建中间索引 `Python/python_core_semantics`（前四篇 + 原 Exceptions，ID 不变）和 `Python/python_concurrency`（线程笔记 + 原 asyncio，ID 不变），Attribute Lookup 接入 OO；Language Features 仍为 8 个子节点。并入：`asyncio`（英语）新增 Calling Blocking Code、Version Drift（3.14 `get_event_loop` 无循环时报错、`create_task`、`asyncio.wait` 不收协程、TaskGroup）、Pitfalls（保留 task 引用）并加 TOC；`stdlib_toolbox` 加 `cmp_to_key` 一行（LeetCode Largest Number 实测）；`python_debugging_tools` 加事后调试一行（`python -m pdb`、`pdb.pm()`、IPython `%debug`）；`practical_advice`（中文）在 EAFP 一条下补 LBYL 的竞态原因。删去：内置类型方法、字符串格式化、`%` 格式化、旧式类与经典 MRO（源中「新式类广度优先」说法错误，C3 已有 MRO 笔记）、闭包的 Python 2 字节码逐行分析、柯里化、八皇后、标准库模块表（sys / os / time / random / re / shelve / ConfigParser / logging）、文件与 socket / urllib、pdb 命令表、doctest / unittest 旧 API、PyLint、distutils / py2exe、IPython magic 表、Python 2 提示、fluent 中的特殊方法清单与 itertools 清单（工具箱已有）、`yield from` 伪代码、DES / Vaurien 等名词。未迁图片（改用 PlantUML）。源中无用户自己的判断，没有 `My Take`。`ankinotes/python.org` 新增 28 张卡（27 英语、1 中文）；Anki 未运行，尚未推送。发现 `note-migration` skill 本源一节仍写「并入现有中文笔记时，新增部分也用英语」，与决定 1（按原笔记语言）矛盾，本批按决定 1 执行，skill 待用户同意后改。
