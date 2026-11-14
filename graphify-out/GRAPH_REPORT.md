# Graph Report - http-services  (2026-11-14)

## Corpus Check
- 82 files · ~199,204 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .lock 1)

## Summary
- 2066 nodes · 5638 edges · 99 communities (68 shown, 31 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 692 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9e0b5c00`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ProcessingScope
- catalog.py
- app.py
- ApplicationTests
- DocumentFilter
- Sink
- .from_text
- Entry
- Database (db.py, only SQLite/storage access)
- ProcessingStatus
- .settings_customise_sources
- test_providers.py
- DeleteCommandTests
- AppletRun
- TelegramSinkTests
- HTTPClient
- digest.py
- FileSinkTests
- CommandTests
- AppletResult
- datetime
- ProcessingScope
- cli.py
- DelivererTests
- parse_entry
- ollama.py
- invoke
- Story digests
- Services
- group
- processors.py
- AppletRun
- plugins
- .summary
- GoogleChatSinkTests
- Document
- app_from_context
- ADR 0007 Sinks and the delivery ledger
- PluginFailure
- options
- hooks
- Services object (services.llm(name))
- WebhookOptions
- config.example.yaml
- AppInstance
- Application
- TestFeedReader
- .feed
- .from_file
- check_result
- newstool
- Processor
- El Periódico Mediterráneo
- Config
- Document
- deliveries table (the ledger)
- errors.py
- Schedule
- Item
- SourceData
- chat_image_url
- CSJuntasGobiernoProvider
- DeliveryTests
- ProcessorOptions
- Example sources (prensaiberica_plain, castelloninformacion, plaza, theguardian)
- SourceItem
- Artifact
- Grouping notes: NLP clustering pipeline
- Deliverer
- 0019: Workflows as chains of global entities
- foundation internal library
- Database
- ProcessEntry
- workflows
- HTTPResponse
- TestSourceItemDataContent
- config.py
- LogLevelTests
- plugins/__init__.py
- LogFailureTests
- DocumentTests
- Delivery
- ExternalErrorTests
- .__init__
- PreflightProvider
- SourceItemData
- setup_logging
- pass_context
- 0017: Explicit run selection
- SelectionTests
- 0013: Plugin services at init
- ADR 0002 Processing state lifecycle
- DictCache
- status
- 0016: Routes on re-emission, manual queueing and pacing overrides

## God Nodes (most connected - your core abstractions)
1. `SourceItem` - 102 edges
2. `Services` - 96 edges
3. `Database` - 95 edges
4. `Application` - 91 edges
5. `PluginFailure` - 84 edges
6. `ApplicationTests` - 73 edges
7. `Document` - 72 edges
8. `SourceData` - 69 edges
9. `SourceItemData` - 55 edges
10. `ProcessingScope` - 53 edges

## Surprising Connections (you probably didn't know these)
- `Reading` --references--> `AppletReader`  [INFERRED]
  docs/decisions/0015-applets-documents-and-routes.md → newstool/applets.py
- `Gotchas` --references--> `LLM`  [INFERRED]
  docs/DIGESTS.md → newstool/llms.py
- `Runs and state` --references--> `AppletRun`  [INFERRED]
  docs/decisions/0015-applets-documents-and-routes.md → newstool/models.py
- `Rejected options` --references--> `Services`  [INFERRED]
  docs/decisions/0013-plugin-services-at-init.md → newstool/plugins/__init__.py
- `Routes` --references--> `accepts()`  [INFERRED]
  docs/decisions/0015-applets-documents-and-routes.md → newstool/sinks.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **markdownify -> summarize/tagger -> embed -> grouping data chain** — docs_architecture_markdownify_processor, docs_architecture_summarize_processor, docs_architecture_tagger_processor, docs_architecture_embed_processor, docs_architecture_grouping_remixers [EXTRACTED 1.00]
- **Plugin protocol types consumed by the core** — docs_specification_provider, docs_specification_processor, docs_specification_remixer, docs_specification_sink, docs_decisions_0006_llm_plugins_llm_protocol [EXTRACTED 1.00]
- **Delivery ledger mechanism** — docs_architecture_deliveries_table, docs_decisions_0007_sinks_and_delivery_ledger_delivery_states, docs_architecture_basesink_cycle, docs_decisions_0007_sinks_and_delivery_ledger_strict_fifo_per_source, docs_decisions_0007_sinks_and_delivery_ledger_lookback_window, docs_specification_write_lock [INFERRED 0.85]
- **Prensa Ibérica sample article fixtures (El Periódico Mediterráneo, July 2026)** — tests_samples_prensaiberica_item_132310503_article, tests_samples_prensaiberica_item_132340038_article, tests_samples_prensaiberica_item_132344288_article [INFERRED 0.95]

## Communities (99 total, 31 thin omitted)

### Community 0 - "ProcessingScope"
Cohesion: 0.05
Nodes (21): 0012: Delivery ids, changing their state and forced send, Consequences, Context, Decision, Rejected options, Base, DBItemAnnotation, DBSourceItem (+13 more)

### Community 1 - "catalog.py"
Cohesion: 0.06
Nodes (10): Catalog, check_section(), Kind, Profile, Run, warn_unused(), ConfigError, options_error() (+2 more)

### Community 2 - "app.py"
Cohesion: 0.10
Nodes (5): AppStatus, LockedError, write_lock(), ProcessingStatus, _sha256_column()

### Community 3 - "ApplicationTests"
Cohesion: 0.06
Nodes (10): MarkSummary, PreflightSourceItemData, ApplicationTests, retrieve(), retrieve_published(), retrieve(), same(), chain() (+2 more)

### Community 4 - "DocumentFilter"
Cohesion: 0.16
Nodes (5): check_all_rows(), document_options(), wrapper(), wrapper(), DocumentFilter

### Community 7 - "Entry"
Cohesion: 0.12
Nodes (4): AppEntry, Entry, LLMEntry, SinkEntry

### Community 8 - "Database (db.py, only SQLite/storage access)"
Cohesion: 0.17
Nodes (11): pre-commit config, ruff-check and ruff-format hooks, newsmerger CLAUDE.md agent guidelines, DTO/ORM from_dto/to_dto/update convention, Consumer-side Protocol decoupling convention, AUTOINCREMENT integer ids, Database (db.py, only SQLite/storage access), foundation.storage.DiskStorage content-addressed storage (+3 more)

### Community 9 - "ProcessingStatus"
Cohesion: 0.09
Nodes (7): Processor, ClassifyTests, EmbedTests, ProcessorTestCase, StubLLM, SummarizeTests, TaggerTests

### Community 11 - ".settings_customise_sources"
Cohesion: 0.09
Nodes (7): Database & ORM Conventions, DTO, Protocol & ORM Implementation Reference, EnvAliasSource, load_context(), LoadContext, LoadEnvSettingsSource, resolve_config_path()

### Community 12 - "test_providers.py"
Cohesion: 0.17
Nodes (7): is_home_page(), parse_article(), parse_preview(), Post, TelegramChannelProvider, ok(), TestTelegramChannel

### Community 15 - "TelegramSinkTests"
Cohesion: 0.21
Nodes (7): Schedule, api_response(), item_document(), ok_response(), options(), sink(), TelegramSinkTests

### Community 16 - "HTTPClient"
Cohesion: 0.13
Nodes (7): HTTPClient, HTTPStatusError, discover_feed_url(), fetch_article(), fetch_feed(), answer(), TestHTTPClient

### Community 17 - "digest.py"
Cohesion: 0.05
Nodes (30): Design decisions, Gotchas, as_vector(), average_between(), average_link_clusters(), Candidate, cosine_similarity(), DigestApplet (+22 more)

### Community 19 - "CommandTests"
Cohesion: 0.14
Nodes (3): AppReport, CommandTests, workflow_app()

### Community 20 - "AppletResult"
Cohesion: 0.24
Nodes (3): AppletResult, JSONColumnTests, CommitTests

### Community 21 - "datetime"
Cohesion: 0.08
Nodes (3): CustomJSON, next_annotation(), UTCDateTime

### Community 22 - "ProcessingScope"
Cohesion: 0.26
Nodes (4): workflow_scope(), wrapper(), ProcessingScope, GetItemsTests

### Community 23 - "cli.py"
Cohesion: 0.06
Nodes (19): describe_schedule(), failed_report(), format_seconds(), format_time(), format_value(), import_sources(), json_default(), lexer_for() (+11 more)

### Community 24 - "DelivererTests"
Cohesion: 0.18
Nodes (6): DelivererTests, run(), DeliveryOrderTests, emitted(), LedgerTestCase, RecordingSink

### Community 26 - "parse_entry"
Cohesion: 0.60
Nodes (3): entry_date(), find_image(), parse_entry()

### Community 27 - "ollama.py"
Cohesion: 0.17
Nodes (6): LLMType, __newstool_plugin__(), ollama_client(), OllamaLLM, Options, OllamaTests

### Community 28 - "invoke"
Cohesion: 0.12
Nodes (4): DeleteSummary, annotation(), InspectCommandTests, invoke()

### Community 29 - "Story digests"
Cohesion: 0.22
Nodes (8): Backlog (second version), Done: first version (phase 0), Goal, Next: test on real data (phase 1), Pipeline, Plan, Roadmap, Story digests

### Community 30 - "Services"
Cohesion: 0.06
Nodes (20): LLM, LLMUnavailableError, strip_code_fence(), classify_prompt(), ClassifyOptions, ClassifyProcessor, known_labels(), Services (+12 more)

### Community 31 - "group"
Cohesion: 0.29
Nodes (3): delete_group(), deliveries_group(), inspect_group()

### Community 32 - "processors.py"
Cohesion: 0.05
Nodes (13): __newstool_plugin__(), EmbedOptions, EmbedProcessor, __newstool_plugin__(), tags_text(), __newstool_plugin__(), __newstool_plugin__(), __newstool_plugin__() (+5 more)

### Community 33 - "AppletRun"
Cohesion: 0.24
Nodes (4): ItemFeedOptions, AppletTestCase, ItemFeedTests, ReaderTests

### Community 34 - "plugins"
Cohesion: 0.12
Nodes (17): lookback, title, url, api_base, chat_model, embed_model, plugins, digest (+9 more)

### Community 35 - ".summary"
Cohesion: 0.07
Nodes (20): 0009: Workflows and keyed entries, Consequences, Context, Decision, Rejected options, 0010: Plugin classes and the configuration catalog, Consequences, Context (+12 more)

### Community 36 - "GoogleChatSinkTests"
Cohesion: 0.33
Nodes (3): card_widgets(), GoogleChatSinkTests, webhook_response()

### Community 37 - "Document"
Cohesion: 0.18
Nodes (4): build_caption(), post(), TelegramSink, BuildCaptionTests

### Community 38 - "app_from_context"
Cohesion: 0.10
Nodes (26): annotation_options(), app_from_context(), check_found(), delete_annotations_cmd(), delete_apps_cmd(), delete_deliveries_cmd(), delete_documents_cmd(), delete_items_cmd() (+18 more)

### Community 39 - "ADR 0007 Sinks and the delivery ledger"
Cohesion: 0.21
Nodes (14): Architecture, cli.py Click commands, External pipelines (scripts/pipeline_url.py), ADR 0001 Item identity and change detection, ADR 0003 Plugin types and core scope, ADR 0004 Annotation and artifact contents on disk, ADR 0006 LLM plugins, ADR 0007 Sinks and the delivery ledger (+6 more)

### Community 40 - "PluginFailure"
Cohesion: 0.10
Nodes (10): import_failed(), describe(), log_failure(), PluginFailure, reason(), select_article(), get_section(), parse_datetime() (+2 more)

### Community 41 - "options"
Cohesion: 0.15
Nodes (14): options, artifacts, chat_id, interval, item_image, item_url_preview, item_url_text, markdown (+6 more)

### Community 42 - "hooks"
Cohesion: 0.15
Nodes (12): exclude, args, entry, files, id, language, name, pass_filenames (+4 more)

### Community 43 - "Services object (services.llm(name))"
Cohesion: 0.22
Nodes (12): digest remixer, embed processor, grouping remixers (singlelink, avglink, embeddings), markdownify processor, summarize processor, tagger processor, telegram bundle (telegram, telegram_artifacts sinks), LLM plugins must be listed before their consumers (+4 more)

### Community 44 - "WebhookOptions"
Cohesion: 0.16
Nodes (5): GoogleChatSink, __newstool_plugin__(), WebhookOptions, OptionsTests, webhook_options()

### Community 45 - "config.example.yaml"
Cohesion: 0.11
Nodes (15): cache, expiration, llms, input, processors, options, processor, remixers (+7 more)

### Community 46 - "AppInstance"
Cohesion: 0.12
Nodes (3): lookup(), AppInstance, workflow_name()

### Community 47 - "Application"
Cohesion: 0.07
Nodes (10): Application, deliver_each(), delivery_phase(), failed_summary(), print_deliver(), process_workflow(), report_delivery(), DeliveryStatus (+2 more)

### Community 50 - ".feed"
Cohesion: 0.31
Nodes (3): Options, FeedTests, get()

### Community 54 - "Processor"
Cohesion: 0.29
Nodes (6): UnavailableProcessor / UnavailableRemixer / UnavailableSink, Annotation, Delivery, Exponential backoff 60s*2^(n-1), capped 24h, max_retries, Processor, Sink

### Community 55 - "El Periódico Mediterráneo"
Cohesion: 0.43
Nodes (7): El Periódico Mediterráneo, Prensa Ibérica article HTML format (og:/article: meta tags), Telegram t.me/s channel preview HTML (tgme_widget_message, data-post), El eco perdido de las fiestas de julio nacidas del asedio carlista sobre Castellón (sample article), El Grau se vuelca en las fiestas de la Virgen del Carmen (sample article), Castellón apoya a la selección española desde la plaza Mayor (sample article), Telegram channel mediterraneoelperiodico (sample web preview)

### Community 56 - "Config"
Cohesion: 0.11
Nodes (6): 0011: Environment overrides, relative paths and one storage directory, Consequences, Context, Decision, Config, DirectoryTests

### Community 57 - "Document"
Cohesion: 0.17
Nodes (4): CommittedRun, DBDocument, Document, FileSink

### Community 58 - "deliveries table (the ledger)"
Cohesion: 0.33
Nodes (4): BaseSink deliver cycle (queue, select, send), deliveries table (the ledger), ADR 0005 Remixers with external side effects, Strict FIFO per source

### Community 59 - "errors.py"
Cohesion: 0.10
Nodes (16): _encode_value(), __newstool_plugin__(), __newstool_plugin__(), __newstool_plugin__(), Options, NoOptions, PluginOptions, __newstool_plugin__() (+8 more)

### Community 60 - "Schedule"
Cohesion: 0.07
Nodes (18): Applets, CLI, Configuration, Decision, Documents, Migration, Plugins, Reading (+10 more)

### Community 61 - "Item"
Cohesion: 0.40
Nodes (3): IndexSiteProvider / URLProvider, Item, Provider

### Community 62 - "SourceData"
Cohesion: 0.10
Nodes (8): DBSource, SourceData, SourceItemData, CastellonInformacionProvider, PlazaProvider, TheGuardianProvider, IndexSiteProvider, Provider

### Community 63 - "chat_image_url"
Cohesion: 0.25
Nodes (3): build_card(), chat_image_url(), ChatImageUrlTests

### Community 64 - "CSJuntasGobiernoProvider"
Cohesion: 0.29
Nodes (4): CSJuntasGobiernoProvider, get_date_from_text(), PreparseData, TestCSJuntasGobierno

### Community 66 - "ProcessorOptions"
Cohesion: 0.23
Nodes (5): MarkdownifyProcessor, SkipItem, ClassRegisterTests, make_pdf(), MarkdownifyPdfTests

### Community 68 - "SourceItem"
Cohesion: 0.11
Nodes (6): AppletReader, run_key(), EmittedDocument, SourceItem, FeedApplet, ItemFeedApplet

### Community 72 - "0019: Workflows as chains of global entities"
Cohesion: 0.22
Nodes (8): 0019: Workflows as chains of global entities, A workflow is the whole chain, CLI, Consequences, Context, Decision, Rejected options, The catalog defines, workflows run

### Community 73 - "foundation internal library"
Cohesion: 0.29
Nodes (7): foundation internal library, foundation.plugin.Register plugin loading, __newsmerger_plugin__(services, **options) entry point, PluginOptions (pydantic, unknown keys rejected), plugins configuration section, P1: plain logging and <APP>_LOG_LEVEL fix, P2: rich progress per stream (RICH_STDOUT_*/RICH_STDERR_*)

### Community 74 - "Database"
Cohesion: 0.05
Nodes (5): 0018: Annotations hold their run state; a content change deletes them, Consequences, Context, Decision, Database

### Community 75 - "ProcessEntry"
Cohesion: 0.20
Nodes (3): process_key(), Use, ProcessEntry

### Community 76 - "workflows"
Cohesion: 0.33
Nodes (6): sink, workflows, deliver, name, process, sources

### Community 79 - "config.py"
Cohesion: 0.09
Nodes (7): Alias, CacheConfig, expand_variables(), MissingVariableError, ollama_url(), parse_duration(), AliasTests

### Community 81 - "plugins/__init__.py"
Cohesion: 0.07
Nodes (16): Decision, Sinks, encode_entry(), __newstool_plugin__(), ClassRegister, merge_options(), __newstool_plugin__(), StdoutSink (+8 more)

### Community 88 - "SourceItemData"
Cohesion: 0.13
Nodes (5): _extract_href(), _get_modified_at(), PrensaIbericaProvider, read_sample(), TestPrensaIberica

### Community 89 - "setup_logging"
Cohesion: 0.50
Nodes (3): Additional Approved Packages, Framework Usage, newstool Python Specifics

### Community 90 - "pass_context"
Cohesion: 0.10
Nodes (12): apps_cmd(), deliver_cmd(), import_cmd(), keys_by_workflow(), narrow(), process_cmd(), progress_rows(), run_cmd() (+4 more)

### Community 91 - "0017: Explicit run selection"
Cohesion: 0.33
Nodes (5): 0017: Explicit run selection, Consequences, Context, Decision, Rejected options

### Community 93 - "0013: Plugin services at init"
Cohesion: 0.33
Nodes (5): 0013: Plugin services at init, Consequences, Context, Decision, Rejected options

### Community 106 - "0016: Routes on re-emission, manual queueing and pacing overrides"
Cohesion: 0.33
Nodes (5): 0016: Routes on re-emission, manual queueing and pacing overrides, Consequences, Context, Decision, Rejected options

## Knowledge Gaps
- **13 isolated node(s):** `newstool`, `External pipelines (scripts/pipeline_url.py)`, `Annotation`, `Telegram t.me/s channel preview HTML (tgme_widget_message, data-post)`, `IndexSiteProvider / URLProvider` (+8 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 639 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SourceItem` connect `SourceItem` to `ProcessingScope`, `processors.py`, `app.py`, `.summary`, `ProcessorOptions`, `ApplicationTests`, `AppletRun`, `ProcessingStatus`, `SourceItem`, `Database`, `DeleteCommandTests`, `Application`, `digest.py`, `datetime`, `cli.py`, `invoke`, `Services`, `.get_content`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `SourceItem` (e.g. with `Application` and `AppletReader`) actually correct?**
  _`SourceItem` has 28 INFERRED edges - model-reasoned connections that need verification._
- **What connects `newstool`, `External pipelines (scripts/pipeline_url.py)`, `Annotation` to the rest of the system?**
  _13 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ProcessingScope` be split into smaller, more focused modules?**
  _Cohesion score 0.051511758118701005 - nodes in this community are weakly interconnected._
- **Why does `Application` connect `Application` to `ProcessingScope`, `catalog.py`, `app.py`, `ApplicationTests`, `DocumentFilter`, `.from_text`, `ProcessingStatus`, `SourceItem`, `AppletRun`, `HTTPClient`, `datetime`, `ProcessingScope`, `cli.py`, `invoke`, `Services`, `app_from_context`, `AppInstance`, `.from_file`, `Config`, `Document`, `SourceData`, `SourceItem`, `Deliverer`, `Database`, `plugins/__init__.py`, `Delivery`, `PreflightProvider`, `pass_context`, `0013: Plugin services at init`, `.get_content`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 18 inferred relationships involving `Services` (e.g. with `Decision` and `Decision`) actually correct?**
  _`Services` has 18 INFERRED edges - model-reasoned connections that need verification._
- **Should `catalog.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06485671191553545 - nodes in this community are weakly interconnected._