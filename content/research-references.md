# 実行環境・操作部品の参照付録

整理日：2026年12月20日。Fastbot Androidへの導線を2026年12月26日に補足。

[製品一覧](index.md)・[掲載範囲](competitor-inventory.md)

過去の調査で、QAの仕組みを実装する構成要素として参照した35件です。機能の現行確認や商用契約の比較を完了した一覧ではありません。競合の製品数には加算しません。Sauce Labsは過去の世界市場調査との照合により[本編の比較ページ](competitor-products/sauce-labs.md)へ移しました。

| 名称 | 調べた位置付け | 過去に参照した公開資料 |
| --- | --- | --- |
| E2B／E2B Desktop | サンドボックス・デスクトップ実行 | [公開資料1](https://e2b.dev/pricing) / [公開資料2](https://github.com/e2b-dev/desktop) |
| Daytona | サンドボックス | [公開資料1](https://www.daytona.io/pricing) / [公開資料2](https://github.com/daytonaio/daytona) |
| Vercel Sandbox | サンドボックス | [公開資料1](https://vercel.com/docs/sandbox/pricing) / [公開資料2](https://vercel.com/docs/sandbox/concepts/regions) |
| Cloudflare Containers／Sandbox | サンドボックス | [公開資料1](https://developers.cloudflare.com/containers/pricing/) / [公開資料2](https://developers.cloudflare.com/changelog/product/sandbox/) |
| Northflank | 実行環境 | 対応する一次資料の再確認が必要 |
| Modal | 実行環境 | 対応する一次資料の再確認が必要 |
| Runloop | 実行環境 | 対応する一次資料の再確認が必要 |
| Fly | 実行環境 | 対応する一次資料の再確認が必要 |
| Browserbase | ブラウザ実行環境 | [公開資料1](https://www.browserbase.com/pricing) / [公開資料2](https://docs.browserbase.com/features/session-live-view) |
| Steel Browser | ブラウザ実行環境 | [公開資料1](https://github.com/steel-dev/steel-browser) |
| Hyperbrowser | ブラウザ実行環境 | 対応する一次資料の再確認が必要 |
| Anchor | ブラウザ実行環境 | 対応する一次資料の再確認が必要 |
| Kernel | ブラウザ実行環境 | 対応する一次資料の再確認が必要 |
| AWS Device Farm | デバイスクラウド | [公開資料1](https://aws.amazon.com/device-farm/pricing/) |
| Firebase Test Lab | デバイスクラウド | [公開資料1](https://firebase.google.com/docs/test-lab/usage-quotas-pricing) |
| Genymotion | デバイス実行環境 | [公開資料1](https://www.genymotion.com/pricing/) |
| Claude Managed Agents | Agentの実行基盤 | [公開資料1](https://platform.claude.com/docs/en/managed-agents/overview) / [公開資料2](https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes) |
| Chrome DevTools MCP | ブラウザ操作部品 | [公開資料1](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| Mobile Next mobile-mcp／mobilecli | モバイル操作部品 | [公開資料1](https://github.com/mobile-next/mobile-mcp) / [公開資料2](https://github.com/mobile-next/mobilecli/blob/main/LICENSE) |
| AXe | iOS操作部品 | [公開資料1](https://github.com/cameroncooke/AXe) |
| idb | iOS操作部品 | [公開資料1](https://github.com/facebook/idb) |
| scrcpy | Android操作・画面部品 | [公開資料1](https://github.com/Genymobile/scrcpy/blob/master/doc/control.md) |
| mac-cua | macOS操作部品 | [公開資料1](https://github.com/hyprcat/mac-cua) |
| Peekaboo | macOS操作部品 | [公開資料1](https://github.com/steipete/Peekaboo) |
| Cua／Lume／Cua Driver | Computer Use・VM・操作基盤 | [公開資料1](https://github.com/trycua/cua) / [公開資料2](https://cua.ai/docs/lume) / [公開資料3](https://cua.ai/docs/cua-driver/concepts/how-cua-driver-works) |
| Tart | macOS仮想化 | [公開資料1](https://github.com/cirruslabs/tart/blob/main/LICENSE) |
| Anthropic Computer use | 操作用モデルAPI | [公開資料1](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| OpenAI Computer use | 操作用モデルAPI | [公開資料1](https://developers.openai.com/api/docs/guides/tools-computer-use) / [公開資料2](https://github.com/openai/openai-cua-sample-app) |
| Google Computer Use | 操作用モデルAPI | [公開資料1](https://aistudio.google.com/docs/computer-use) / [公開資料2](https://github.com/google-gemini/computer-use-preview) |
| Pact | 契約テストの部品 | [公開資料1](https://docs.pact.io/consumer/contract_tests_not_functional_tests) |
| Hypothesis | 性質・状態ベーステストの部品 | [公開資料1](https://hypothesis.readthedocs.io/en/latest/stateful.html) |
| k6 | 負荷テストの部品 | [公開資料1](https://grafana.com/docs/k6/latest/using-k6/thresholds/) |
| OpenTelemetry | 観測の部品 | [公開資料1](https://opentelemetry.io/docs/concepts/context-propagation/) |
| PIT | ミューテーションテストの参考 | [公開資料1](https://pitest.org/quickstart/basic_concepts/) |
| axe-core | アクセシビリティ検査の部品 | [公開資料1](https://github.com/dequelabs/axe-core) |

## 製品比較とは別に扱う調査

評価ベンチマーク、研究手法、UI・事業モデルの参照は、比較対象の製品数には含めていません。

評価ベンチマーク。競合製品に数えない。

WebArena、VisualWebArena、OSWorld、AndroidWorld、BrowserGym、AgentRewardBench、WebArena-Verified、OSWorld-Verified、WindowsAgentArena、BreakingWeb、macOSWorld

手法・論文・モデルの研究候補。製品比較とは別の研究資料に残す。

ReAct、Reflexion、QMSum、LLMDroid、LLM-Explorer、DroidAgent、AdaptiTest、[Fastbot2（Fastbot Androidの実装比較）](competitor-products/fastbot-android.md)、UI-TARS、UI-TARS-2、Agent S2、EVIDENT、SeekJudge

OSS事業モデル・UI設計・開発方法の参照。QAの競合製品として調べたものではない。

WordPress、GitLab、Grafana、n8n、VS Code、Linear、Geist、Vercel、LikeC4
