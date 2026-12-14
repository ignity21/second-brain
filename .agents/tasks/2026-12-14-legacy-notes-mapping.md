# ~/repos/notes 迁移：旧路径对应表与不迁清单

Status: Complete — 由 `2026-12-12-legacy-notes-repo-migration.md` 统筹（批次 19 产出，供对照源仓库）

源仓库 `~/repos/notes` 最后提交 `aee4596`（2026-09-23），迁移期间未改动。路径相对 `~/repos/notes/org/` 与 `roamnotes-v2/`。「新建」是从该源文件写出的新笔记，「并入」是补进已有笔记的差量；每条的具体内容、核对版本和删减细节见汇总文件的进度记录（按批次号查）。

## 迁移的源文件

| 源文件 | 批次 | 新建 | 并入 | 未迁内容（摘要） |
|---|---|---|---|---|
| `cpp/cpp.org`、`cpp/cppconcurrency.org` | 1 | — | `C++/cpp_language_basics-20261026`、`cpp_classes_special_members-20261026`、`cpp_polymorphism_object_layout-20261026`、`cpp_stl_containers_iterators-20261026`、`cpp_stl_algorithms_ranges-20261026`、`cpp_raii_smart_pointers-20261026`、`cpp_dynamic_memory_allocation-20261026`、`cpp_threads_async_tasks-20261026`、`cpp_memory_model_atomics-20261026`、`cpp_condition_variables-20261026`、`cpp_compilation_linking-20261026`、`cpp_debugging_tools-20261026` | 已被 `C++/` 更完整覆盖的主题；可查询 API |
| `os/os.org`（CS:APP） | 2 | `C++/cpp_integer_floating_point_arithmetic-20261212`、`C++/x86_64_assembly_reading-20261212`、`Linux/instruction_level_parallelism-20261212` | `C++/cpp_compilation_linking-20261026`、`Linux/cpu_cache_hierarchy-20261027`、`C++/cpp_condition_variables-20261026`、`C++/cpp_mutexes_locks_deadlock-20261026` | 公式推导、指令表、存储硬件、gprof、Unix I/O 与 socket / pthread API、完整示例程序 |
| `os/apue.org`、`os/linux_programming.org` | 2 | `Linux/linux_signals-20261212` | — | 预读（Page Cache 笔记已有） |
| `os/linux.org`、`os/shell_scripting.org` | 3（DNS 一节在 4） | `Linux/systemd_units_services-20261212`、`Linux/linux_logging_journald_syslog-20261212` | `Linux/shell_scripting_pitfalls-20261027`、`Linux/linux_users_groups-20261027`、`Linux/linux_boot_process-20261027` | 已被 `Linux/` 覆盖的进程 / 文件 / 启动等；LDAP、命令选项表、Shell 基本语法、bc |
| `geekbang/Linux性能优化.org` | 3 | — | — | 全部已被 `Linux/` 性能笔记覆盖 |
| `os/network.org`、`geekbang/网络协议.org`、`web/webserver.org`、`os/linux.org` DNS 一节 | 4 | `Network/ip_addressing_forwarding_icmp-20261212`、`Network/dns_resolution-20261212`、`Network/http_semantics_caching_versions-20261212`；索引 `Network/application_protocols` | `Network/network_layers_data_units-20261017`、`Network/nat_dhcp_home_networks-20261027`、`Network/linux_routing_policy_routing-20261027` | 物理层、链路层计算与 MAC 协议、交换机与 STP、端口表、配置命令、URL / urllib、Heroku、负载均衡与 HTTPS 概述（已有） |
| `web/oauth.org` | 4 | `Network/oauth2_authorization-20261212` | `Tools/keycloak-20261027`（一句链接） | — |
| `cs/algorithms.org`、`geekbang/数据结构算法拾遗.org` | 5 | `Algorithms/binary_search-20261212`、`asymptotic_complexity_analysis-20261212`、`balanced_search_trees-20261212`、`graph_traversal_topological_sort-20261212`、`shortest_path_algorithms-20261212`、`minimum_spanning_trees_union_find-20261212`；索引 `algorithm_analysis`、`graph_algorithms` | `Algorithms/sorting_algorithms-20261027` | 定义与推导、过时耗时表、简单排序伪代码、树的存储与转换、线索树、赫夫曼树、十字链表、停机问题；Java HashMap 树化阈值（无法核对） |
| `cs/crypto.org` | 5 | — | — | 全部（TLS 已有笔记，其余可查询） |
| `python/basic.org`、`python/fluent.org` | 6 | `Python/python_names_scopes_closures-20261212`、`python_data_model_special_methods-20261212`、`python_iterators_generators-20261212`、`python_context_managers-20261212`、`python_attribute_lookup_descriptors-20261212`、`python_threads_processes_gil-20261212`；索引 `python_core_semantics-20261212`、`python_concurrency-20261212` | `Python/asyncio-20250704`、`stdlib_toolbox-20261027`、`python_debugging_tools-20261027`、`practical_advice-20250424` | 内置方法与格式化、旧式类与经典 MRO、Python 2 内容、标准库模块表、pdb / IPython 命令表、旧测试与打包工具 |
| `python/cookbook.org` | 7 | `Python/python_numeric_semantics-20261212`、`python_io_text_binary-20261212`、`python_datetime_timezones-20261212`；索引 `python_standard_library-20261212` | `Python/stdlib_toolbox-20261027`、`python_attribute_lookup_descriptors-20261212`、`import_system-20261027`、`python_names_scopes_closures-20261212`、`python_threads_processes_gil-20261212`、`python_profiling-20261027`、`decorator-20250512`、`metaclass-20250513`、`abstract_class-20250513`、`mro-20250513` | 字符串 / 正则 / 文件格式配方、网络与系统配方、自制工具类、已有笔记覆盖的配方 |
| `python/asyncio.org`、`python/high_performance_python.org`、`python/pytest.org` | 8 | `Python/python_performance_acceleration-20261212` | `Python/asyncio-20250704`、`Python/testing-20260129` | 旧 asyncio 写法、硬件与剖析章节、已停更库、pytest 旧 fixture 与选项清单 |
| `cs/designPattern.org` | 9 | `Programming/solid_design_principles-20261212`、`creational_design_patterns-20261212`、`structural_design_patterns-20261212`、`behavioral_design_patterns-20261212`；索引 `design_patterns` | — | 22 张 UML 图、角色清单与优缺点套话、迭代器实现细节、`auto_ptr`、Java RMI |
| `db/database.org`、`db/hpmysql.org`、`db/mongo.org`、`db/elasticsearch.org` | 10 | `SystemDesign/sql_query_semantics-20261212`、`relational_schema_design-20261212`、`sql_indexing-20261212`、`mysql_query_diagnosis-20261212`、`mongodb-20261212`、`inverted_index_full_text_search-20261212`；索引 `relational_databases`、`document_search_stores` | `SystemDesign/database_transactions-20261027`、`Python/sqlalchemy-20261027` | 关系代数、FD / MVD 形式推理、SQL 语法与管理命令、基准脚本、Mongo / ES 命令与 CRUD、SQLAlchemy API 清单 |
| `architecture/kafka.org`、`architecture/redisInAction.org` | 11 | `SystemDesign/kafka-20261214`、`SystemDesign/redis-20261214` | — | 版本史、JVM 参数、安装命令、配置与命令表 |
| `architecture/architecture.org`、`Books/ddia.org` | 11 | — | — | 已被 OAuth 与 DDIA 系列笔记覆盖 |
| `math/probability.org`、`math/statistics.org`、`math/distributions.org`、`MOOC/intro_to_statistics.org`、`MOOC/math_recaps/statistics.org` | 12 | `Statistics/probability_distribution_relationships` | `Statistics/probability-20241111`（改写）、`sampling_distribution-20241217`、`central_limit_theorem-20241117`、`confidence_intervals-20241215`、`hypothesis_testing-20241116`、`t_test-20230809`、`anova-20241223`、`correlation-20241118`、`descriptive_statistics-20241110`、`data_sampling-20241208` | 定义、公理、计数、分布公式与推导、APA 格式、图表选择 |
| `math/calculus.org`、`math/discreteMath.org`、`math/basic.org`、`math/程序员的数学.org`、`math/linear_algebra.org` | 13 | `Math/math`（大类）及 `derivatives_local_linear_approximation-20261214`、`newtons_method_root_finding-20261214`、`integrals_fundamental_theorem_calculus-20261214`、`propositional_predicate_logic-20261214`、`sets_functions_cardinality-20261214`；`Algorithms/number_theory_algorithms-20261214` | `Algorithms/asymptotic_complexity_analysis-20261212`、`LinearAlgebra/eigenvectors-20230812` | 公式与恒等式表、谜题、等价式全表、计数史、MapReduce（已有）；线性代数其余部分已被 `LinearAlgebra/` 覆盖 |
| `MOOC/ai_for_trading/time_series.org`、`volatility.org`、`pairs_trading.org` | 14 | `Trading/financial_time_series_models-20261214`、`volatility_estimation_forecasting-20261214`、`cointegration_pairs_trading-20261214`；索引 `quant_time_series` | — | Kalman / 粒子滤波 / RNN（只留一句） |
| `MOOC/ai_for_trading/factors.org`、`risk_factors.org`、`alpha_factors.org`、`portfolio.org` | 14 | `Trading/factor_risk_models-20261214`、`alpha_factor_research-20261214`、`portfolio_performance_risk_metrics-20261214`、`mean_variance_portfolio_optimization-20261214`；索引 `quant_factors_portfolios` | — | 论文检索细节、PCA 推导（已有） |
| `MOOC/ai_for_trading/financial_data.org`、`data_processing.org`、`strategies.org`、`backtesting.org`、`regression.org` | 14 | — | `Trading/quantitative_trading-20261026`、`trading_strategy_types-20261026`、`securities_exchange_mechanics-20261026`、`Statistics/normal_distribution-20241117` | 指数与基金名单、造假数据代码、sklearn 回归示例与 R² / F 检验（ML 笔记已有） |
| `MOOC/ai_for_trading/log_return.org`、`insights.org`、`zipline.org`、`terminologies.org`、`MOOC/ai_for_trading.org` | 14 | — | — | 已被 Log Returns、Quantitative Trading 覆盖；zipline 已停更；术语与目录页 |
| `finance/finance.org`、`algotrading.org`、`商品期货.org`、`策略.org`、`strategy.org`、`turtle.org` | 15 | `Trading/execution_algorithms-20261214`、`bond_pricing_yields-20261214`、`futures_cost_of_carry_hedging-20261214`、`behavioral_finance_biases-20261214` | `Trading/quantitative_trading-20261026`、`trading_strategy_types-20261026`、`portfolio_performance_risk_metrics-20261214`、`technical_analysis-20261026`、`fundamental_analysis-20261026`、`macroeconomic_drivers-20261026` | 利率与机构清单、抵押贷款、监管、支付、保险、金银储量、已有笔记覆盖的 VaR / CAPM / AR(1) |
| `finance/microeconomics.org`、`finance/cryptocurrencies.org` | 15 | — | — | 供需入门；哈希 / 签名可查询 |
| `data/machine_learning.org` | 16 | — | `MachineLearning/linear_regression-20230817`、`polynomial_regression-20230819`、`normal_equation-20230817` | 其余已被 `MachineLearning/` 覆盖 |
| `emacs/emacs.org` | 17 | `Elisp/emacs_regexp_syntax` | `Elisp/emacs_tips-20250226`（改写为 Emacs Editing Command Map）、`Elisp/dired-20250309` | 按键表大部分、窗口 / 书签 / 拼写设置、shell 对比、Windows 注册表 |
| `emacs/elisp.org` | 17 | `Elisp/elisp_equality_predicates`、`Elisp/elisp_vs_common_lisp` | `Elisp/list_functions-20250227`、`symbols-20250202`、`macros-20250227`、`evaluation-20250205`、`recursion-20250228`、`variables_and_autoloading-20250228` | 字符表示、print / read、FP 优缺点、memoization、`loop` 与数据结构示例、函数清单 |
| `emacs/org-mode.org` | 17 | 索引 `Elisp/org_mode` 及 `org_mode_markup_structure`、`org_mode_tasks_agenda`、`org_mode_export_babel` | — | HTML 属性与导出选项全表、Agenda「每日流程」（非用户本人）、ditaa / graphviz 示例 |
| `Books/happier.org`、`how_to_read_a_book.org`、`parenting.org`、`rework.org` | 18 | `Personal/happier_book_notes`、`how_to_read_a_book_notes`、`parenting_communication_book_notes`、`rework_book_notes` | — | 「为何阅读」、重复描述、泛泛建议 |
| `../ankidecks/statistics.org`、`../ankidecks/examples.org` | 12、17 | — | — | 4 张旧卡均不迁：被新卡取代或与已有卡重复 |

## 整体不迁的部分（用户决定 4、5）

| 源 | 原因 |
|---|---|
| `data/data_analysis.org`（numpy / pandas） | `DataScience/` 已有，且为可查询 API |
| `data/web_scraping.org`、`gui/pyqt.org`、`web/flask.org`、`deployment/docker.org`、`git/git.org` | 用户决定跳过：工具用法可查询 |
| `cpp/examples/atm.cc`、`emacs/adventure_game.el`、`emacs/dice_game.el` | 示例代码，不迁 |
| `notebooks/`、`codes/` | 用户决定不迁 |
| `docs/`（HTML 导出）、`sitemap.org`、`index.org` | 旧站点产物与导航 |
| `docs/resources/` 图片 | 所有批次都改用 PlantUML、表格或文字，或已有图片；没有迁任何图片 |

## 源中的用户内容

18 个批次都未发现用户自己的判断或经历（批次 17 的「每日流程」、批次 18 的读书笔记经用户确认不是本人内容），因此没有新增 `My Take :mine:`。
